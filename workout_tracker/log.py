"""
Модуль log.py

Содержит класс WorkoutLog для хранения истории тренировок в файле,
вывода статистики за месяц и отслеживания прогресса по конкретным упражнениям
"""

import json
import os
from datetime import date
from .workout import Workout

DEFAULT_LOG_PATH = os.path.expanduser("~/.workout_tracker.json")

class WorkoutLog:
    """Журнал тренировок: сохранение на диск, статистика за месяц и прогресс весов"""

    def __init__(self, filepath = DEFAULT_LOG_PATH):
        """
        Создает или загружает журнал тренировок:
        :param filepath: путь к JSON-файлу для хранения данных
        """
        if not isinstance(filepath, str) or not filepath.strip():
            raise ValueError("Путь к файлу должен быть непустой строкой")
        self._filepath = filepath
        self._workouts = []
        self.load()

    @property
    def filepath(self):
        """возвращает путь к файлу журнала"""
        return self._filepath

    @property
    def workouts(self):
        """возвращает копию списка всех тренировок"""
        return list(self._workouts)

    def add_workout(self, workout: Workout):
        """
        Добавляет одну новую тренировку в список в памяти и сразу сохраняет всё в
        :param workout: объект класса Workout
        """
        if not isinstance(workout, Workout):
            raise TypeError("В журнал можно добавить только объект класса Workout")
        self._workouts.append(workout)
        self.save()

    def save(self):
        """Берет все тренировки из памяти, превращает в словари и записывает в файл"""
        data_to_save = []
        for workout in self._workouts:
            workout_dict = workout.to_dict()
            data_to_save.append(workout_dict)

        file = open(self._filepath, "w", encoding="utf-8")
        json.dump(data_to_save, file, ensure_ascii=False, indent=4)
        file.close()

    def load(self):
        """Читает словари из файла, превращает обратно в объекты Workout и кладет в память"""
        if not os.path.exists(self._filepath):
            self._workouts = []
            return

        file = open(self._filepath, "r", encoding="utf-8")
        raw_data = json.load(file)
        file.close()

        self._workouts = []
        for workout_dict in raw_data:
            workout_obj = Workout.from_dict(workout_dict)
            self._workouts.append(workout_obj)

    def get_statistics(self, month = None):
        """
        Формирует статистику тренировок за месяц и баланс сплита
        :param month: месяц в формате 'ГГГГ-ММ' (по умолчанию — текущий месяц)
        """
        if not self._workouts:
            return "Журнал тренировок пока пуст. Добавьте первую тренировку!"

        #тренировки за месяц
        if month is None:
            month = date.today().strftime("%Y-%m")

        #тренировки, которые прошли в выбранном месяце
        monthly_workouts = []
        for workout in self._workouts:
            if workout.workout_date.startswith(month):
                monthly_workouts.append(workout)

        if not monthly_workouts:
            return f"За месяц {month} тренировок пока не найдено."

        #Считаем среднюю длительность тренировок за этот месяц
        total_duration = 0
        for workout in monthly_workouts:
            total_duration += workout.get_total_duration()
        avg_duration = round(total_duration / len(monthly_workouts), 1)

        #счетчик сплита за месяц
        split_counts = {
            "Низ": 0,
            "Верх": 0,
            "Общее": 0,
        }
        for workout in monthly_workouts:
            focus = workout.get_workout_focus()
            if focus in split_counts:
                split_counts[focus] += 1

        report = [
            f"=== Статистика тренировок за месяц: {month} ===",
            f"Всего тренировок: {len(monthly_workouts)}",
            f"Средняя длительность тренировки: {avg_duration} мин",
            "Баланс сплита:",
            f"  - Низ: {split_counts['Низ']}",
            f"  - Верх: {split_counts['Верх']}",
            f"  - Общее: {split_counts['Общее']}",
        ]
        return "\n".join(report)

    def get_exercise_progress(self, exercise_name: str) -> str:
        """
        Показывает историю по конкретному упражнению:
        :param exercise_name: название упражнения
        """
        target = exercise_name.strip().lower()
        history = []

        # Проходим по всем тренировкам и сохраняем простые данные о нужном упражнении
        for workout in self._workouts:
            for ex in workout.exercises:
                if ex.name.lower() == target:
                    record = (workout.workout_date, ex.name, ex.sets, ex.reps, ex.weight)
                    history.append(record)

        if not history:
            return f"Записей по упражнению «{exercise_name}» пока не найдено."

        #сортировка записей по дате (от старых к новым)
        history.sort()

        real_name = history[0][1]
        lines = [f"=== Прогресс по упражнению: {real_name} ==="]
        prev_weight = None

        for w_date, name, sets, reps, weight in history:
            diff_str = ""
            if prev_weight is not None and weight > 0:
                diff = round(weight - prev_weight, 2)
                if diff > 0:
                    diff_str = f" (+{diff} кг)"
                elif diff < 0:
                    diff_str = f" ({diff} кг)"

            lines.append(f"  {w_date}: {sets}x{reps} — {weight} кг{diff_str}")
            prev_weight = weight

        return "\n".join(lines)


if __name__ == "__main__":
    pass



