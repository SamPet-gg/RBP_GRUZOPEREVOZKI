
class Driver:
    def __init__(self, id: int, last_name: str, first_name: str, patronymic: str, experience: int):
        self.id = id
        self.last_name = last_name
        self.first_name = first_name
        self.patronymic = patronymic
        self.experience = experience

    def to_dict(self):
        return {
            "id": self.id,
            "last_name": self.last_name,
            "first_name": self.first_name,
            "patronymic": self.patronymic,
            "experience": self.experience
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            last_name=data["last_name"],
            first_name=data["first_name"],
            patronymic=data["patronymic"],
            experience=data["experience"]
        )