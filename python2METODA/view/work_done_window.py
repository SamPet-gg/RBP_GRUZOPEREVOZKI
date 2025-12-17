
import tkinter as tk
from tkinter import ttk, messagebox
from .new_work_window import NewWorkWindow

class WorkDoneWindow(tk.Toplevel):
    def __init__(self, parent, work_vm, route_vm, driver_vm):
        super().__init__(parent)
        self.vm = work_vm
        self.route_vm = route_vm
        self.driver_vm = driver_vm
        
        self.title("Журнал перевозок (MVVM)")
        self.geometry("850x450")
        
        self.vm.set_on_data_changed(self.refresh_table)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Добавить запись", command=self.add_work).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_work).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_work).pack(side="left", padx=5)

        columns = ("Маршрут", "Водитель", "Отправка", "Возврат", "Премия")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.refresh_table()

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Словари для отображения имен
        r_map = {r.id: r.name for r in self.route_vm.routes}
        d_map = {d.id: f"{d.last_name} {d.first_name}" for d in self.driver_vm.drivers}

        for i, work in enumerate(self.vm.works):
            self.tree.insert("", "end", iid=str(i), values=(
                r_map.get(work.route_id, "???"),
                d_map.get(work.driver_id, "???"),
                work.date_start.strftime("%d.%m.%Y"),
                work.date_end.strftime("%d.%m.%Y"),
                work.bonus
            ))

    def add_work(self):
        # Передаем списки из ViewModels в диалог
        dialog = NewWorkWindow(self, self.route_vm.routes, self.driver_vm.drivers)
        self.wait_window(dialog)
        
        if dialog.result:
            try:
                self.vm.add_work(
                    dialog.result["route_id"],
                    dialog.result["driver_id"],
                    dialog.result["date_start"],
                    dialog.result["date_end"],
                    dialog.result["bonus"]
                )
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))

    def edit_work(self):
        sel = self.tree.selection()
        if not sel:
            return
        index = int(sel[0])
        work = self.vm.works[index]
        
        dialog = NewWorkWindow(
            self, self.route_vm.routes, self.driver_vm.drivers,
            route_id=work.route_id,
            driver_id=work.driver_id,
            date_start=work.date_start,
            date_end=work.date_end,
            bonus=work.bonus
        )
        self.wait_window(dialog)
        
        if dialog.result:
            try:
                self.vm.update_work(
                    index,
                    dialog.result["route_id"],
                    dialog.result["driver_id"],
                    dialog.result["date_start"],
                    dialog.result["date_end"],
                    dialog.result["bonus"]
                )
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))

    def delete_work(self):
        sel = self.tree.selection()
        if not sel:
            return
        index = int(sel[0])
        if messagebox.askyesno("Подтверждение", "Удалить запись?"):
            self.vm.delete_work(index)