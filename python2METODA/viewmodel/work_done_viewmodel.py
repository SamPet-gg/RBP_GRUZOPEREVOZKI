
from typing import List, Callable
from datetime import date
from model.work_done import WorkDone
from service.json_service import JSONService

class WorkDoneViewModel:
    def __init__(self, route_vm, driver_vm, json_service: JSONService):
        self.route_vm = route_vm
        self.driver_vm = driver_vm
        self.json_service = json_service
        
        # ЗАГРУЗКА
        self._works: List[WorkDone] = self.json_service.load_data("works.json", WorkDone)
        self._observers: List[Callable[[], None]] = []

    @property
    def works(self) -> List[WorkDone]:
        return self._works

    def set_on_data_changed(self, callback: Callable[[], None]):
        self._observers.append(callback)

    def _notify(self):
        for callback in self._observers:
            try:
                callback()
            except Exception:
                pass
    
    def _save(self):
        """Сохранение"""
        self.json_service.save_data("works.json", self._works)

    def add_work(self, route_id: int, driver_id: int, date_start: date, date_end: date, bonus: float):
        if not self.route_vm.get_route_by_id(route_id):
            raise ValueError("Маршрут не найден.")
        if not self.driver_vm.get_driver_by_id(driver_id):
            raise ValueError("Водитель не найден.")
        
        # Тут тоже используем новые имена переменных
        if date_end < date_start:
             raise ValueError("Дата возвращения не может быть раньше даты отправки.")

        new_work = WorkDone(route_id, driver_id, date_start, date_end, bonus)
        self._works.append(new_work)
        self._save()
        self._notify()

    def update_work(self, index: int, route_id: int, driver_id: int, date_start: date, date_end: date, bonus: float):
        if index < 0 or index >= len(self._works):
            raise ValueError("Запись не найдена.")
            
        if date_end < date_start:
             raise ValueError("Дата возвращения не может быть раньше даты отправки.")

        work = self._works[index]
        work.route_id = route_id
        work.driver_id = driver_id
        
        # Обновляем поля
        work.date_start = date_start
        work.date_end = date_end
        work.bonus = bonus
        
        self._save()
        self._notify()


    def delete_work(self, index: int):
        if index < 0 or index >= len(self._works):
            raise ValueError("Запись не найдена.")
        self._works.pop(index)
        self._save() # СОХРАНЯЕМ
        self._notify()