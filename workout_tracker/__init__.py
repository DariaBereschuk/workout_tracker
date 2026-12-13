
"""
Пакет workout_tracker для учета тренировок по сплиту Низ/Верх и отслеживания прогресса.
"""

from .exercise import (
    Exercise,
    LowerBodyExercise,
    UpperBodyExercise,
)
from .workout import Workout
from .log import WorkoutLog

__version__ = "0.1.0"

__all__ = [
    "Exercise",
    "LowerBodyExercise",
    "UpperBodyExercise",
    "Workout",
    "WorkoutLog",
]
