
class Route:
    def __init__(self, id: int, name: str, distance: float, days_count: int, payment: float):
        self.id = id
        self.name = name
        self.distance = distance
        self.days_count = days_count
        self.payment = payment

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "distance": self.distance,
            "days_count": self.days_count,
            "payment": self.payment
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            name=data["name"],
            distance=data["distance"],
            days_count=data["days_count"],
            payment=data["payment"]
        )