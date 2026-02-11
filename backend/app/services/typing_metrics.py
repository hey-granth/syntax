"""
Typing Metrics Computer: Analyzes telemetry events to compute comprehensive typing performance metrics.
"""

from typing import List, Dict, Any
from collections import defaultdict
import statistics
from app.models.telemetry import TelemetryEvent
from app.models.typing_metrics import TypingMetrics


class TypingMetricsComputer:
    """Computes detailed typing metrics from telemetry events."""

    # Symbol categorization
    SYMBOL_CATEGORIES = {
        "brackets": ["(", ")", "[", "]", "{", "}"],
        "operators": [
            "+",
            "-",
            "*",
            "/",
            "%",
            "=",
            "==",
            "!=",
            "<",
            ">",
            "<=",
            ">=",
            "&&",
            "||",
            "!",
        ],
        "delimiters": [",", ".", ";", ":"],
        "quotes": ['"', "'", "`"],
        "special": ["@", "#", "$", "&", "|", "^", "~", "\\"],
    }

    def __init__(self, events: List[TelemetryEvent], session_duration_sec: int):
        self.events = sorted(events, key=lambda e: e.timestamp_ms)
        self.session_duration_sec = session_duration_sec
        self.duration_minutes = session_duration_sec / 60.0

    def compute_all_metrics(self) -> Dict[str, Any]:
        """Compute all typing metrics from telemetry events."""

        # Core counts
        total_chars = sum(
            1 for e in self.events if e.event_type == "keystroke" and not e.is_backspace
        )
        correct_chars = sum(
            1
            for e in self.events
            if e.event_type == "keystroke" and e.is_correct and not e.is_backspace
        )
        error_chars = total_chars - correct_chars
        backspace_count = sum(1 for e in self.events if e.is_backspace)

        # Speed metrics
        cpm = total_chars / self.duration_minutes if self.duration_minutes > 0 else 0
        wpm = cpm / 5.0  # Standard: 5 characters = 1 word

        # Accuracy metrics
        raw_accuracy = (correct_chars / total_chars * 100) if total_chars > 0 else 0
        # Adjusted accuracy penalizes backspaces
        adjusted_accuracy = (
            (correct_chars / (total_chars + backspace_count) * 100)
            if (total_chars + backspace_count) > 0
            else 0
        )

        # Error analysis by symbol
        error_by_symbol = self._compute_error_by_symbol()

        # Pause analysis
        pause_stats = self._compute_pause_statistics()

        # Symbol hesitation
        hesitation_index = self._compute_symbol_hesitation()

        # Recovery efficiency
        recovery_eff = self._compute_recovery_efficiency()

        # Symbol accuracy map
        symbol_accuracy = self._compute_symbol_accuracy()

        # Time series data
        wpm_over_time = self._compute_wpm_over_time()
        accuracy_over_time = self._compute_accuracy_over_time()

        return {
            "characters_per_minute": round(cpm, 2),
            "words_per_minute": round(wpm, 2),
            "total_characters_typed": total_chars,
            "correct_characters": correct_chars,
            "error_characters": error_chars,
            "backspace_count": backspace_count,
            "raw_accuracy_percent": round(raw_accuracy, 2),
            "adjusted_accuracy_percent": round(adjusted_accuracy, 2),
            "error_rate_by_symbol": error_by_symbol,
            "backspace_density": round(backspace_count / total_chars, 3)
            if total_chars > 0
            else 0,
            "total_pause_count": pause_stats["count"],
            "average_pause_duration_ms": pause_stats["avg"],
            "max_pause_duration_ms": pause_stats["max"],
            "symbol_hesitation_index": hesitation_index,
            "recovery_efficiency": recovery_eff,
            "symbol_accuracy_map": symbol_accuracy,
            "wpm_over_time": wpm_over_time,
            "accuracy_over_time": accuracy_over_time,
        }

    def _compute_error_by_symbol(self) -> Dict[str, float]:
        """Compute error rate by symbol category."""
        category_totals = defaultdict(int)
        category_errors = defaultdict(int)

        for event in self.events:
            if event.event_type != "keystroke" or event.is_backspace:
                continue

            char = event.character_typed
            if not char:
                continue

            category = self._categorize_symbol(char)
            category_totals[category] += 1
            if not event.is_correct:
                category_errors[category] += 1

        error_rates = {}
        for category, total in category_totals.items():
            error_rates[category] = (
                round(category_errors[category] / total, 3) if total > 0 else 0
            )

        return error_rates

    def _categorize_symbol(self, char: str) -> str:
        """Categorize a character into symbol type."""
        for category, symbols in self.SYMBOL_CATEGORIES.items():
            if char in symbols:
                return category

        if char.isalpha():
            return "alpha"
        if char.isdigit():
            return "digit"
        if char.isspace():
            return "whitespace"

        return "other"

    def _compute_pause_statistics(self) -> Dict[str, Any]:
        """Compute pause duration statistics."""
        pauses = [
            e.pause_duration_ms
            for e in self.events
            if e.pause_duration_ms and e.pause_duration_ms > 100
        ]

        if not pauses:
            return {"count": 0, "avg": 0, "max": 0}

        return {
            "count": len(pauses),
            "avg": round(statistics.mean(pauses), 2),
            "max": max(pauses),
        }

    def _compute_symbol_hesitation(self) -> Dict[str, float]:
        """Compute average pause before each symbol type."""
        symbol_pauses = defaultdict(list)

        for event in self.events:
            if (
                event.event_type == "keystroke"
                and event.character_typed
                and event.pause_duration_ms
            ):
                category = self._categorize_symbol(event.character_typed)
                symbol_pauses[category].append(event.pause_duration_ms)

        hesitation = {}
        for category, pauses in symbol_pauses.items():
            if pauses:
                hesitation[category] = round(statistics.mean(pauses), 2)

        return hesitation

    def _compute_recovery_efficiency(self) -> float:
        """
        Measure how efficiently user recovers from errors.
        Lower is better. Ratio of backspaces to errors.
        Ideal is 1.0 (one backspace per error).
        """
        error_count = sum(
            1
            for e in self.events
            if e.event_type == "keystroke" and not e.is_correct and not e.is_backspace
        )
        backspace_count = sum(1 for e in self.events if e.is_backspace)

        if error_count == 0:
            return 1.0

        return round(backspace_count / error_count, 2)

    def _compute_symbol_accuracy(self) -> Dict[str, float]:
        """Compute accuracy for each symbol category."""
        category_totals = defaultdict(int)
        category_correct = defaultdict(int)

        for event in self.events:
            if event.event_type != "keystroke" or event.is_backspace:
                continue

            char = event.character_typed
            if not char:
                continue

            category = self._categorize_symbol(char)
            category_totals[category] += 1
            if event.is_correct:
                category_correct[category] += 1

        accuracy_map = {}
        for category, total in category_totals.items():
            accuracy_map[category] = (
                round(category_correct[category] / total * 100, 2) if total > 0 else 0
            )

        return accuracy_map

    def _compute_wpm_over_time(self) -> List[Dict[str, float]]:
        """Compute WPM at 30-second intervals."""
        if not self.events:
            return []

        interval_ms = 30000  # 30 seconds
        time_series = []

        for i in range(0, self.session_duration_sec * 1000, interval_ms):
            interval_end = i + interval_ms
            chars_in_interval = sum(
                1
                for e in self.events
                if e.event_type == "keystroke"
                and not e.is_backspace
                and i <= e.timestamp_ms < interval_end
            )

            interval_minutes = (interval_ms / 1000) / 60
            wpm = (
                (chars_in_interval / 5.0) / interval_minutes
                if interval_minutes > 0
                else 0
            )

            time_series.append(
                {"timestamp": round((interval_end / 1000), 1), "wpm": round(wpm, 2)}
            )

        return time_series

    def _compute_accuracy_over_time(self) -> List[Dict[str, float]]:
        """Compute accuracy at 30-second intervals."""
        if not self.events:
            return []

        interval_ms = 30000
        time_series = []

        for i in range(0, self.session_duration_sec * 1000, interval_ms):
            interval_end = i + interval_ms
            interval_events = [
                e
                for e in self.events
                if e.event_type == "keystroke"
                and not e.is_backspace
                and i <= e.timestamp_ms < interval_end
            ]

            if not interval_events:
                continue

            correct = sum(1 for e in interval_events if e.is_correct)
            total = len(interval_events)
            accuracy = (correct / total * 100) if total > 0 else 0

            time_series.append(
                {
                    "timestamp": round((interval_end / 1000), 1),
                    "accuracy": round(accuracy, 2),
                }
            )

        return time_series
