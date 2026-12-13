"""
Модуль workout.py

Содержит класс Workout для управления одной тренировочной сессией:
хранение даты, добавление упражнений, подсчет общей длительности и объема.
"""

from datetime import date, datetime
from .exercise import Exercise

class Workout:
    """Класс тренировки: дата проведения и набор выполненных упражнений."""

    def __init__(self, workout_date: str = None, exercises: list = None):
        if workout_date is None:
            self._date = date.today().isoformat()
        else:
            if not isinstance(workout_date, str):
                raise ValueError("Дата тренировки должна быть строкой в формате 'ГГГГ-ММ-ДД'")
            try:
                datetime.strptime(workout_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Неверный формат даты. Используйте 'ГГГГ-ММ-ДД' (например, 2026-12-07)")
            self._date = workout_date

        self._exercises = []
        if exercises is not None:
            if not isinstance(exercises, list):
                raise ValueError("Упражнения должны передаваться в виде списка")
            for ex in exercises:
                self.add_exercise(ex)

    @property
    def workout_date(self):
        """возвращает дату тренировки"""
        return self._date

    @property
    def exercises(self):
        """возвращает копию списка упражнений (защита от случайного изменения)"""
        return list(self._exercises)

    def add_exercise(self, exercise: Exercise):
        """
        добавляет упражнение в текущую тренировку
        :param exercise: объект класса Exercise или его наследников
        """
        if not isinstance(exercise, Exercise):
            raise TypeError("В тренировку можно добавить только объект класса Exercise")
        self._exercises.append(exercise)

    def get_total_duration(self):
        """подсчитывает общую длительность тренировки в минутах"""
        return sum(ex.duration for ex in self._exercises)

    def get_workout_focus(self):
        """определяет основной тип тренировки -низ, верх, фб"""
        if not self._exercises:
            return "Пустая тренировка"
        types = {ex.exercise_type for ex in self._exercises}
        if len(types) == 1:
            return types.pop()
        return "Общая"

    def to_dict(self):
        """преобразует тренировку и все ее упражнения в словарь для сохранения"""
        return {
            "date": self._date,
            "exercises": [ex.to_dict() for ex in self._exercises],
        }

    @classmethod
    def from_dict(cls, data):
        exercises = []
        raw_exercises = data.get("exercises", [])

        for ex_data in raw_exercises:
            exercise_obj = Exercise.from_dict(ex_data)
            exercises.append(exercise_obj)

        return cls(workout_date=data["date"], exercises=exercises)

    def __str__(self):
        """возвращает красиво оформленный отчет по одной тренировке"""
        header = f"Тренировка от {self._date} [{self.get_workout_focus()}] — {self.get_total_duration()} мин"
        if not self._exercises:
            return f"{header}\n  (упражнения пока не добавлены)"

        lines = [header]
        for idx, ex in enumerate(self._exercises, start=1):
            lines.append(f"  {idx}. {ex}")
        return "\n".join(lines)


if __name__ == "__main__":
    pass


