
"""
Пакет workout_tracker для учета тренировок по сплиту Низ/Верх и отслеживания прогресса.
"""

from workout_tracker.exercise import (
    Exercise,
    LowerBodyExercise,
    UpperBodyExercise,
)
from workout_tracker.workout import Workout
from workout_tracker.log import WorkoutLog

__version__ = "0.1.0"

__all__ = [
    "Exercise",
    "LowerBodyExercise",
    "UpperBodyExercise",
    "Workout",
    "WorkoutLog",
]
