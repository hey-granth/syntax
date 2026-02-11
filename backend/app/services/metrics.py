import ast
from typing import List
from statistics import variance
from dataclasses import dataclass


@dataclass
class ComputedMetrics:
    """Metrics computed from raw telemetry."""

    completed: bool
    time_to_first_valid_ms: int
    edit_churn_ratio: float
    backspace_density: float
    cursor_travel_distance: int
    keystroke_latency_variance: float
    invalid_syntax_time_ms: int
    total_time_ms: int
    test_pass_ratio: float


class MetricsComputer:
    """
    Computes execution metrics from raw telemetry events.
    All metrics are derived deterministically from raw data.
    """

    def compute(
        self, events: List[dict], completed: bool, test_pass_ratio: float
    ) -> ComputedMetrics:
        if not events:
            return ComputedMetrics(
                completed=completed,
                time_to_first_valid_ms=0,
                edit_churn_ratio=0.0,
                backspace_density=0.0,
                cursor_travel_distance=0,
                keystroke_latency_variance=0.0,
                invalid_syntax_time_ms=0,
                total_time_ms=0,
                test_pass_ratio=test_pass_ratio,
            )

        # Sort events by timestamp
        sorted_events = sorted(events, key=lambda e: e.get("timestamp_ms", 0))

        # Calculate total time
        total_time_ms = sorted_events[-1].get("timestamp_ms", 0) if sorted_events else 0

        # Calculate time to first valid syntax
        time_to_first_valid_ms = self._time_to_first_valid(sorted_events)

        # Calculate edit churn
        edit_churn_ratio = self._calculate_edit_churn(sorted_events)

        # Calculate backspace density
        backspace_density = self._calculate_backspace_density(sorted_events)

        # Calculate cursor travel
        cursor_travel_distance = self._calculate_cursor_travel(sorted_events)

        # Calculate keystroke latency variance
        keystroke_latency_variance = self._calculate_keystroke_variance(sorted_events)

        # Calculate invalid syntax time
        invalid_syntax_time_ms = self._calculate_invalid_syntax_time(sorted_events)

        return ComputedMetrics(
            completed=completed,
            time_to_first_valid_ms=time_to_first_valid_ms,
            edit_churn_ratio=edit_churn_ratio,
            backspace_density=backspace_density,
            cursor_travel_distance=cursor_travel_distance,
            keystroke_latency_variance=keystroke_latency_variance,
            invalid_syntax_time_ms=invalid_syntax_time_ms,
            total_time_ms=total_time_ms,
            test_pass_ratio=test_pass_ratio,
        )

    def _time_to_first_valid(self, events: List[dict]) -> int:
        """Time until first syntactically valid code state."""
        for event in events:
            if event.get("event_type") == "syntax_check":
                if event.get("payload", {}).get("valid", False):
                    return event.get("timestamp_ms", 0)
        return 0

    def _calculate_edit_churn(self, events: List[dict]) -> float:
        """
        Ratio of deleted content to total content added.
        Higher values indicate more rewriting.
        """
        total_added = 0
        total_removed = 0

        for event in events:
            if event.get("event_type") == "edit":
                payload = event.get("payload", {})
                added = len(payload.get("text", ""))
                removed = payload.get("removed_length", 0)
                total_added += added
                total_removed += removed

        if total_added == 0:
            return 0.0
        return min(total_removed / total_added, 5.0)  # Cap at 5x to avoid outliers

    def _calculate_backspace_density(self, events: List[dict]) -> float:
        """
        Ratio of backspace keystrokes to total keystrokes.
        """
        total_keystrokes = 0
        backspace_count = 0

        for event in events:
            if event.get("event_type") == "keystroke":
                total_keystrokes += 1
                key = event.get("payload", {}).get("key", "")
                if key in ("Backspace", "Delete"):
                    backspace_count += 1

        if total_keystrokes == 0:
            return 0.0
        return backspace_count / total_keystrokes

    def _calculate_cursor_travel(self, events: List[dict]) -> int:
        """
        Total cursor movement in character positions.
        """
        total_travel = 0
        last_position = None

        for event in events:
            if event.get("event_type") == "cursor_move":
                payload = event.get("payload", {})
                line = payload.get("line", 0)
                column = payload.get("column", 0)
                position = (line, column)

                if last_position is not None:
                    # Manhattan distance approximation
                    travel = abs(line - last_position[0]) * 80 + abs(
                        column - last_position[1]
                    )
                    total_travel += travel

                last_position = position

        return total_travel

    def _calculate_keystroke_variance(self, events: List[dict]) -> float:
        """
        Variance in inter-keystroke intervals.
        High variance indicates cognitive interruptions.
        """
        keystroke_times = [
            e.get("timestamp_ms", 0)
            for e in events
            if e.get("event_type") == "keystroke"
        ]

        if len(keystroke_times) < 3:
            return 0.0

        intervals = [
            keystroke_times[i] - keystroke_times[i - 1]
            for i in range(1, len(keystroke_times))
        ]

        # Filter out very long pauses (>5s) as they're likely intentional
        intervals = [i for i in intervals if i < 5000]

        if len(intervals) < 2:
            return 0.0

        return variance(intervals)

    def _calculate_invalid_syntax_time(self, events: List[dict]) -> int:
        """
        Total time spent in syntactically invalid state.
        """
        invalid_time = 0
        last_syntax_event = None
        is_valid = True

        for event in events:
            if event.get("event_type") == "syntax_check":
                payload = event.get("payload", {})
                new_valid = payload.get("valid", True)

                if last_syntax_event is not None and not is_valid:
                    invalid_time += event.get(
                        "timestamp_ms", 0
                    ) - last_syntax_event.get("timestamp_ms", 0)

                is_valid = new_valid
                last_syntax_event = event

        return invalid_time
