
import customtkinter as ctk
from datetime import datetime

class NewWorkWindow(ctk.CTkToplevel):
    def __init__(self, parent, routes, drivers, route_id=None, driver_id=None, date_start=None, date_end=None, bonus=0):
        super().__init__(parent)
        self.title("Перевозка")
        self.geometry("400x500")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.result = None
        
        self.routes = routes
        self.drivers = drivers

        ctk.CTkLabel(self, text="Данные о перевозке", font=("Roboto Medium", 20)).pack(pady=20)
        self.frame = ctk.CTkFrame(self, fg_color="transparent")
        self.frame.pack(padx=20, fill="both", expand=True)

        # Combobox Маршруты
        ctk.CTkLabel(self.frame, text="Маршрут:", anchor="w").pack(fill="x", pady=(10,0))
        route_names = [r.name for r in self.routes]
        self.cb_route = ctk.CTkComboBox(self.frame, values=route_names)
        self.cb_route.pack(fill="x", pady=(5,0))
        if route_id:
            cur_name = next((r.name for r in routes if r.id == route_id), "")
            self.cb_route.set(cur_name)

        # Combobox Водители
        ctk.CTkLabel(self.frame, text="Водитель:", anchor="w").pack(fill="x", pady=(10,0))
        driver_names = [f"{d.last_name} {d.first_name}" for d in self.drivers]
        self.cb_driver = ctk.CTkComboBox(self.frame, values=driver_names)
        self.cb_driver.pack(fill="x", pady=(5,0))
        if driver_id:
            cur_d = next((d for d in drivers if d.id == driver_id), None)
            if cur_d:
                self.cb_driver.set(f"{cur_d.last_name} {cur_d.first_name}")

        # Даты и бонус
        s_str = date_start.strftime("%d.%m.%Y") if date_start else ""
        e_str = date_end.strftime("%d.%m.%Y") if date_end else ""
        
        self.entry_start = self._create_field("Дата старта (ДД.ММ.ГГГГ):", s_str)
        self.entry_end = self._create_field("Дата возврата (ДД.ММ.ГГГГ):", e_str)
        self.entry_bonus = self._create_field("Премия:", str(bonus))

        # Кнопки
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=20)
        ctk.CTkButton(btn_frame, text="Сохранить", command=self.save, width=100).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Отмена", command=self.destroy, width=100, fg_color="transparent", border_width=2).pack(side="left", padx=10)

    def _create_field(self, label, value):
        ctk.CTkLabel(self.frame, text=label, anchor="w").pack(fill="x", pady=(10,0))
        e = ctk.CTkEntry(self.frame)
        e.insert(0, value)
        e.pack(fill="x", pady=(5,0))
        return e

    def save(self):
        try:
            r_name = self.cb_route.get()
            d_name = self.cb_driver.get()
            r_obj = next(r for r in self.routes if r.name == r_name)
            d_obj = next(d for d in self.drivers if f"{d.last_name} {d.first_name}" == d_name)
            
            d_start = datetime.strptime(self.entry_start.get(), "%d.%m.%Y").date()
            d_end = datetime.strptime(self.entry_end.get(), "%d.%m.%Y").date()
            bonus = float(self.entry_bonus.get())

            self.result = {
                "route_id": r_obj.id,
                "driver_id": d_obj.id,
                "date_start": d_start,
                "date_end": d_end,
                "bonus": bonus
            }
            self.destroy()
        except Exception as e:
            print(e)