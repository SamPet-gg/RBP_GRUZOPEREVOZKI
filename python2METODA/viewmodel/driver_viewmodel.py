
from typing import List, Callable
from model.driver import Driver
from service.json_service import JSONService

class DriverViewModel:
    def __init__(self, json_service: JSONService):
        self.json_service = json_service
        self._drivers: List[Driver] = self.json_service.load_data("drivers.json", Driver)
        self._observers: List[Callable[[], None]] = []

        # Создадим дефолтных, если файл пустой
        if not self._drivers:
            self._drivers = [
                Driver(1, "Иванов", "Иван", "Иванович", 10),
                Driver(2, "Петров", "Сергей", "Алексеевич", 5)
            ]
            self._save()

    @property
    def drivers(self) -> List[Driver]:
        return self._drivers

    def set_on_data_changed(self, callback: Callable[[], None]):
        self._observers.append(callback)

    def _notify(self):
        for callback in self._observers:
            try:
                callback()
            except Exception:
                pass

    def _save(self):
        self.json_service.save_data("drivers.json", self._drivers)
        
    def get_driver_by_id(self, d_id: int) -> Driver:
        for d in self._drivers:
            if d.id == d_id:
                return d
        return None

    # === CRUD Операции ===

    def add_driver(self, last_name: str, first_name: str, patronymic: str, experience: int):
        if not last_name.strip() or not first_name.strip():
            raise ValueError("Фамилия и Имя обязательны.")
        
        new_id = max((d.id for d in self._drivers), default=0) + 1
        new_driver = Driver(new_id, last_name.strip(), first_name.strip(), patronymic.strip(), experience)
        
        self._drivers.append(new_driver)
        self._save()
        self._notify()

    def update_driver(self, d_id: int, last_name: str, first_name: str, patronymic: str, experience: int):
        driver = self.get_driver_by_id(d_id)
        if not driver:
            raise ValueError("Водитель не найден")
            
        driver.last_name = last_name.strip()
        driver.first_name = first_name.strip()
        driver.patronymic = patronymic.strip()
        driver.experience = experience
        
        self._save()
        self._notify()

    def delete_driver(self, d_id: int):
        # Проверка связей
        import builtins
        if hasattr(builtins, 'work_done_vm'):
            is_used = any(w.driver_id == d_id for w in builtins.work_done_vm.works)
            if is_used:
                raise ValueError("Нельзя удалить водителя, у которого есть записи в журнале!")

        self._drivers = [d for d in self._drivers if d.id != d_id]
        self._save()
        self._notify()