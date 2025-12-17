
from datetime import datetime, date

class WorkDone:
    def __init__(self, route_id: int, driver_id: int, date_start: date, date_end: date, bonus: float):
        self.route_id = route_id
        self.driver_id = driver_id
        self.date_start = date_start
        self.date_end = date_end
        self.bonus = bonus

    def to_dict(self):
        return {
            "route_id": self.route_id,
            "driver_id": self.driver_id,
            # Преобразуем дату в строку (2025-10-16)
            "date_start": self.date_start.strftime("%Y-%m-%d"),
            "date_end": self.date_end.strftime("%Y-%m-%d"),
            "bonus": self.bonus
        }

    @classmethod
    def from_dict(cls, data: dict):
        # Преобразуем строку обратно в дату
        d_start = datetime.strptime(data["date_start"], "%Y-%m-%d").date()
        d_end = datetime.strptime(data["date_end"], "%Y-%m-%d").date()
        
        return cls(
            route_id=data["route_id"],
            driver_id=data["driver_id"],
            date_start=d_start,
            date_end=d_end,
            bonus=data["bonus"]
        )