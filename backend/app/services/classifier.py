from dataclasses import dataclass
from typing import Dict
from app.services.metrics import ComputedMetrics


@dataclass
class Classification:
    """Failure classification result."""

    category: str  # execution_friction, cognitive_deadend, mixed, none
    signal_breakdown: Dict[str, float]
    confidence: float


class FailureClassifier:
    """
    Classifies failures using multi-signal correlation.
    Does NOT infer cognition from pauses alone.

    Classification Rules:
    - execution_friction: High backspace density, edit churn, invalid syntax time
    - cognitive_deadend: Low progress + high cursor travel + high latency variance
    - mixed: Signals from both categories present
    - none: Completed successfully
    """

    # Thresholds derived from research on coding behavior patterns
    # These should be calibrated against actual user data
    THRESHOLDS = {
        "backspace_density_high": 0.15,  # 15% of keystrokes are corrections
        "edit_churn_high": 0.5,  # 50% rewrite ratio
        "invalid_syntax_ratio_high": 0.2,  # 20% of time in invalid state
        "cursor_travel_per_minute_high": 500,  # Excessive navigation
        "keystroke_variance_high": 10000,  # High variance in ms^2
    }

    def classify(self, metrics: ComputedMetrics) -> Classification:
        """Classify failure mode based on metrics."""

        if metrics.completed and metrics.test_pass_ratio == 1.0:
            return Classification(
                category="none", signal_breakdown={"success": 1.0}, confidence=1.0
            )

        signals = self._compute_signals(metrics)

        # Count friction signals
        friction_signals = [
            signals["backspace_density_signal"],
            signals["edit_churn_signal"],
            signals["invalid_syntax_signal"],
        ]
        friction_score = sum(friction_signals) / len(friction_signals)

        # Count cognitive signals
        cognitive_signals = [
            signals["cursor_travel_signal"],
            signals["keystroke_variance_signal"],
        ]
        cognitive_score = sum(cognitive_signals) / len(cognitive_signals)

        # Determine category based on dominant signals
        if friction_score > 0.5 and cognitive_score > 0.5:
            category = "mixed"
            confidence = min(friction_score, cognitive_score)
        elif friction_score > 0.5:
            category = "execution_friction"
            confidence = friction_score
        elif cognitive_score > 0.5:
            category = "cognitive_deadend"
            confidence = cognitive_score
        else:
            # Low signal strength - default to execution friction if not completed
            category = "execution_friction" if not metrics.completed else "none"
            confidence = max(friction_score, cognitive_score, 0.3)

        return Classification(
            category=category,
            signal_breakdown={
                "backspace_density": signals["backspace_density_signal"],
                "edit_churn": signals["edit_churn_signal"],
                "invalid_syntax": signals["invalid_syntax_signal"],
                "cursor_travel": signals["cursor_travel_signal"],
                "keystroke_variance": signals["keystroke_variance_signal"],
                "friction_score": friction_score,
                "cognitive_score": cognitive_score,
            },
            confidence=confidence,
        )

    def _compute_signals(self, metrics: ComputedMetrics) -> Dict[str, float]:
        """Compute normalized signal strengths (0-1)."""

        # Backspace density signal
        backspace_signal = min(
            metrics.backspace_density / self.THRESHOLDS["backspace_density_high"], 1.0
        )

        # Edit churn signal
        churn_signal = min(
            metrics.edit_churn_ratio / self.THRESHOLDS["edit_churn_high"], 1.0
        )

        # Invalid syntax time signal (as ratio of total time)
        if metrics.total_time_ms > 0:
            invalid_ratio = metrics.invalid_syntax_time_ms / metrics.total_time_ms
            invalid_signal = min(
                invalid_ratio / self.THRESHOLDS["invalid_syntax_ratio_high"], 1.0
            )
        else:
            invalid_signal = 0.0

        # Cursor travel signal (per minute)
        if metrics.total_time_ms > 0:
            travel_per_minute = (
                metrics.cursor_travel_distance / metrics.total_time_ms
            ) * 60000
            cursor_signal = min(
                travel_per_minute / self.THRESHOLDS["cursor_travel_per_minute_high"],
                1.0,
            )
        else:
            cursor_signal = 0.0

        # Keystroke variance signal
        variance_signal = min(
            metrics.keystroke_latency_variance
            / self.THRESHOLDS["keystroke_variance_high"],
            1.0,
        )

        return {
            "backspace_density_signal": backspace_signal,
            "edit_churn_signal": churn_signal,
            "invalid_syntax_signal": invalid_signal,
            "cursor_travel_signal": cursor_signal,
            "keystroke_variance_signal": variance_signal,
        }
