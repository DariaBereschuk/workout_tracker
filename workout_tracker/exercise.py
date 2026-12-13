"""
Модуль exercise.py
Содержит базовый класс Exercise и классы-наследники для учета силовых тренировок по сплиту низ/верх
"""

TYPE_LOWER = "Низ"
TYPE_UPPER = "Верх"
TYPE_GENERAL = "Общее"
ALLOWED_TYPES = (TYPE_LOWER, TYPE_UPPER, TYPE_GENERAL)


class Exercise:
    def __init__(self, name, duration, exercise_type, sets, reps, weight):
        """
        Создает упражнение с параметрами:
        :param name: название упражнения
        :param duration: длительность в минутах (>0)
        :param exercise_type: тип тренировки ('Низ', 'Верх')
        :param sets: количество подходов (> 0)
        :param reps: количество повторений в подходе (> 0)
        :param weight: рабочий вес в кг (>= 0)

        """
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название упражнения должно быть непустой строкой")
        if not isinstance(duration, int) or duration <= 0:
            raise ValueError("Длительность должна быть положительным целым числом")
        if exercise_type not in ALLOWED_TYPES:
            raise ValueError(f"Тип тренировки должен быть одним из: {ALLOWED_TYPES}")
        if not isinstance(sets, int) or sets <= 0:
            raise ValueError("Количество подходов должно быть положительным целым числом")
        if not isinstance(reps, int) or reps <= 0:
            raise ValueError("Количество повторений должно быть положительным целым числом")
        if not isinstance(weight, (int, float)) or weight < 0:
            raise ValueError("Рабочий вес не может быть отрицательным")

        self._name = name.strip()
        self._duration = duration
        self._exercise_type = exercise_type
        self._sets = sets
        self._reps = reps
        self._weight = float(weight)

    @property
    def name(self):
        """возвращает имя"""
        return self._name

    @property
    def duration(self):
        """возвращает длительности"""
        return self._duration

    @property
    def exercise_type(self):
        """возвращает тип тренировки"""
        return self._exercise_type

    @property
    def sets(self):
        """возвращает количество подходов"""
        return self._sets

    @property
    def reps(self):
        """возвращает количество повторений"""
        return self._reps

    @property
    def weight(self):
        """возвращает вес"""
        return self._weight


    def to_dict(self) -> dict:
        """преобразует объект упражнения в словарь для сохранения в файл"""
        return {
            "class": "Exercise",
            "name": self._name,
            "exercise_type": self._exercise_type,
            "duration": self._duration,
            "sets": self._sets,
            "reps": self._reps,
            "weight": self._weight,
        }

    @classmethod
    def from_dict(cls, data: dict):
        """восстанавливает объект упражнения из словаря при чтении файла"""
        ex_class = data.get("class", "Exercise")
        if ex_class == "LowerBodyExercise":
            return LowerBodyExercise(
                name=data["name"],
                duration=data["duration"],
                sets=data.get("sets", 3),
                reps=data.get("reps", 12),
                weight=data.get("weight", 0.0),
                target_muscle=data.get("target_muscle", "Ягодицы/Ноги"),
            )
        elif ex_class == "UpperBodyExercise":
            return UpperBodyExercise(
                name=data["name"],
                duration=data["duration"],
                sets=data.get("sets", 3),
                reps=data.get("reps", 12),
                weight=data.get("weight", 0.0),
                target_muscle=data.get("target_muscle", "Спина/Руки/Плечи"),
            )
        return cls(
            name=data["name"],
            duration=data["duration"],
            exercise_type=data.get("exercise_type", TYPE_GENERAL),
            sets=data.get("sets", 1),
            reps=data.get("reps", 1),
            weight=data.get("weight", 0.0),
        )

    def __str__(self):
        weight_info = f", вес: {self._weight} кг" if self._weight > 0 else ""
        return f"{self._name} [{self._exercise_type}] — {self._duration} мин, {self._sets}x{self._reps}{weight_info}"

class LowerBodyExercise(Exercise):
    """Упражнение на низ тела"""

    def __init__(self, name, duration, sets, reps, weight, target_muscle):
        """
        создает упражнение на низ тела
        :param name: название
        :param duration: длительность
        :param sets: подходы
        :param reps: повторения
        :param weight: вес
        :param target_muscle: целевая мышечная группа
        """

        super().__init__(name, duration, TYPE_LOWER, sets, reps, weight)
        if not isinstance(target_muscle, str) or not target_muscle.strip():
            raise ValueError("Целевая мышца должна быть непустой строкой")
        self._target_muscle = target_muscle.strip()

    @property
    def target_muscle(self):
        """возвращает целевую мышцу"""
        return self._target_muscle

    def to_dict(self):
        data = super().to_dict()
        data["class"] = "LowerBodyExercise"
        data["target_muscle"] = self._target_muscle
        return data

    def __str__(self) -> str:
        return f"{super().__str__()} , мышца: {self._target_muscle}"

class UpperBodyExercise(Exercise):
    """Упражнение на верх тела"""

    def __init__(self, name, duration, sets, reps, weight, target_muscle):
        """
        создает упражнение нв верх тела
        :param name: название
        :param duration: длительность
        :param sets: подходы
        :param reps: повторения
        :param weight: вес
        :param target_muscle: группа мышц
        """
        super().__init__(name, duration, TYPE_UPPER, sets, reps, weight)
        if not isinstance(target_muscle, str) or not target_muscle.strip():
            raise ValueError("Целевая мышца должна быть непустой строкой")
        self._target_muscle = target_muscle.strip()

    @property
    def target_muscle(self):
        """возвращает целевую мышцу"""
        return self._target_muscle

    def to_dict(self):
        data = super().to_dict()
        data["class"] = "UpperBodyExercise"
        data["target_muscle"] = self._target_muscle
        return data

    def __str__(self):
        return f"{super().__str__()} , мышца: {self._target_muscle}"


if __name__ == "__main__":
    pass






