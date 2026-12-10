"""
Meeting Rooms

Given an array of meeting time intervals consisting of start and end times
[[s1, e1], [s2, e2], ...] (si < ei), determine if a person could attend
all meetings (i.e. no two meetings overlap).

Reference: https://leetcode.com/problems/meeting-rooms/

Complexity:
    Time:  O(n) best / O(n log n) average / O(n log n) worst
    Space: O(n)
"""

from __future__ import annotations


def can_attend_meetings(intervals: list) -> bool:
    """Determine whether all meetings can be attended without overlap.

    Args:
        intervals: List of interval objects with start and end attributes,
            where start < end.

    Returns:
        True if all meetings can be attended, False otherwise.
        Empty lists and single intervals return True.

    The original input list and its interval objects are not modified.

    Examples:
        >>> # With intervals [[0,30],[5,10],[15,20]] the answer is False.
        >>> # With intervals [[7,10],[2,4]] the answer is True.
        >>> # [[3,4],[1,2],[2,3]] returns True because meetings
        >>> # ending exactly when another begins do not overlap.
    """
    intervals = sorted(intervals, key=lambda x: x.start)
    for i in range(1, len(intervals)):
        if intervals[i].start < intervals[i - 1].end:
            return False
    return True
