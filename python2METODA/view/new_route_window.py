
import customtkinter as ctk
from tkinter import messagebox

class NewRouteWindow(ctk.CTkToplevel):
    def __init__(self, parent, route_id=None, name="", distance=0, days_count=0, payment=0):
        super().__init__(parent)
        self.title("Маршрут")
        self.geometry("400x450")
        self.resizable(False, False)
        
        # Делаем окно модальным и поверх остальных
        self.transient(parent)
        self.grab_set()
        self.result = None

        # Заголовок
        title_text = "Новый маршрут" if route_id is None else "Редактирование"
        ctk.CTkLabel(self, text=title_text, font=("Roboto Medium", 20)).pack(pady=20)

        # Контейнер для полей
        self.frame = ctk.CTkFrame(self, fg_color="transparent")
        self.frame.pack(padx=20, fill="both", expand=True)

        # Поля ввода
        self.entry_name = self._create_field("Название:", name)
        self.entry_dist = self._create_field("Дальность (км):", str(distance))
        self.entry_days = self._create_field("Дней в пути:", str(days_count))
        self.entry_pay = self._create_field("Оплата (руб):", str(payment))

        # Кнопки
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(btn_frame, text="Сохранить", command=self.save, width=100).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Отмена", command=self.destroy, width=100, fg_color="transparent", border_width=2).pack(side="left", padx=10)

        # Сохраняем ID отдельно
        self.route_id = route_id

    def _create_field(self, label_text, value):
        ctk.CTkLabel(self.frame, text=label_text, anchor="w").pack(fill="x", pady=(10, 0))
        entry = ctk.CTkEntry(self.frame)
        entry.insert(0, value)
        entry.pack(fill="x", pady=(5, 0))
        return entry

    def save(self):
        name = self.entry_name.get().strip()
        if not name:
            return
        
        try:
            dist = float(self.entry_dist.get())
            days = int(self.entry_days.get())
            pay = float(self.entry_pay.get())
        except ValueError:
            return

        self.result = {
            "id": self.route_id,
            "name": name,
            "distance": dist,
            "days_count": days,
            "payment": pay
        }
        self.destroy()