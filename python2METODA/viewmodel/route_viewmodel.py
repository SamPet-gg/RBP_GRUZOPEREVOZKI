
from typing import List, Callable
from model.route import Route
from service.json_service import JSONService

class RouteViewModel:
    def __init__(self, json_service: JSONService):
        self.json_service = json_service
        # ЗАГРУЗКА ДАННЫХ ИЗ ФАЙЛА
        self._routes: List[Route] = self.json_service.load_data("routes.json", Route)
        self._observers: List[Callable[[], None]] = []

    @property
    def routes(self) -> List[Route]:
        return self._routes

    def set_on_data_changed(self, callback: Callable[[], None]):
        self._observers.append(callback)

    def _notify(self):
        for callback in self._observers:
            try:
                callback()
            except Exception:
                pass

    def _save(self):
        """Вспомогательный метод для сохранения"""
        self.json_service.save_data("routes.json", self._routes)

    def get_route_by_id(self, r_id: int) -> Route:
        for r in self._routes:
            if r.id == r_id:
                return r
        raise ValueError("Маршрут не найден")

    def add_route(self, name: str, distance: float, days: int, payment: float):
        if not name.strip():
            raise ValueError("Название маршрута не может быть пустым.")
        
        new_id = max((r.id for r in self._routes), default=0) + 1
        new_route = Route(new_id, name.strip(), distance, days, payment)
        
        self._routes.append(new_route)
        self._save()  # СОХРАНЯЕМ
        self._notify()

    def update_route(self, r_id: int, name: str, distance: float, days: int, payment: float):
        if not name.strip():
            raise ValueError("Название не может быть пустым.")
            
        route = self.get_route_by_id(r_id)
        route.name = name.strip()
        route.distance = distance
        route.days_count = days
        route.payment = payment
        
        self._save()  # СОХРАНЯЕМ
        self._notify()

    def delete_route(self, r_id: int):
        import builtins
        if hasattr(builtins, 'work_done_vm'):
            is_used = any(w.route_id == r_id for w in builtins.work_done_vm.works)
            if is_used:
                raise ValueError("Нельзя удалить маршрут, по которому есть записи в журнале перевозок!")

        self._routes = [r for r in self._routes if r.id != r_id]
        self._save()  # СОХРАНЯЕМ
        self._notify()