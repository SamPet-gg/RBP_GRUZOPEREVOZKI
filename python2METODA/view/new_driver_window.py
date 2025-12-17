
import customtkinter as ctk

class NewDriverWindow(ctk.CTkToplevel):
    def __init__(self, parent, d_id=None, last="", first="", patr="", exp=0):
        super().__init__(parent)
        title = "Новый водитель" if d_id is None else "Редактирование"
        self.title(title)
        self.geometry("400x450")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.result = None

        ctk.CTkLabel(self, text=title, font=("Roboto Medium", 20)).pack(pady=20)

        self.frame = ctk.CTkFrame(self, fg_color="transparent")
        self.frame.pack(padx=20, fill="both", expand=True)

        self.entry_last = self._create_field("Фамилия:", last)
        self.entry_first = self._create_field("Имя:", first)
        self.entry_patr = self._create_field("Отчество:", patr)
        self.entry_exp = self._create_field("Стаж (лет):", str(exp))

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
            exp = int(self.entry_exp.get())
            self.result = {
                "last_name": self.entry_last.get(),
                "first_name": self.entry_first.get(),
                "patronymic": self.entry_patr.get(),
                "experience": exp
            }
            self.destroy()
        except ValueError:
            pass