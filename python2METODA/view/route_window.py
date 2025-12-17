
import tkinter as tk
from tkinter import ttk, messagebox
from .new_route_window import NewRouteWindow

class RouteWindow(tk.Toplevel):
    def __init__(self, parent, view_model):
        super().__init__(parent)
        self.vm = view_model
        self.title("Маршруты (MVVM)")
        self.geometry("650x450")
        
        # Подписываемся на обновления
        self.vm.set_on_data_changed(self.refresh_table)

        # Панель кнопок
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Добавить", command=self.add_route).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Редактировать", command=self.edit_route).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Удалить", command=self.delete_route).pack(side="left", padx=5)

        # Таблица
        columns = ("ID", "Название", "Дальность", "Дней", "Оплата")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Название", text="Название маршрута")
        self.tree.heading("Дальность", text="Км")
        self.tree.heading("Дней", text="Дней")
        self.tree.heading("Оплата", text="Руб")
        
        self.tree.column("ID", width=30)
        self.tree.column("Название", width=200)
        
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.refresh_table()

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # БЕРЕМ ДАННЫЕ ИЗ VIEWMODEL
        for route in self.vm.routes:
            self.tree.insert("", "end", values=(
                route.id, route.name, route.distance, route.days_count, route.payment
            ))

    def get_selected_id(self):
        selection = self.tree.selection()
        if not selection:
            return None
        return int(self.tree.item(selection[0])["values"][0])

    def add_route(self):
       
        dialog = NewRouteWindow(self) 
        self.wait_window(dialog)
        
        if dialog.result:
            try:
                # ВЫЗЫВАЕМ МЕТОД VIEWMODEL
                self.vm.add_route(
                    dialog.result["name"],
                    dialog.result["distance"],
                    dialog.result["days_count"],
                    dialog.result["payment"]
                )
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))

    def edit_route(self):
        r_id = self.get_selected_id()
        if not r_id:
            messagebox.showwarning("Внимание", "Выберите маршрут.")
            return
            
        try:
            route = self.vm.get_route_by_id(r_id)
            dialog = NewRouteWindow(self, r_id, route.name, route.distance, route.days_count, route.payment)
            self.wait_window(dialog)
            
            if dialog.result:
                self.vm.update_route(
                    r_id,
                    dialog.result["name"],
                    dialog.result["distance"],
                    dialog.result["days_count"],
                    dialog.result["payment"]
                )
        except ValueError as e:
            messagebox.showerror("Ошибка", str(e))

    def delete_route(self):
        r_id = self.get_selected_id()
        if not r_id:
            messagebox.showwarning("Внимание", "Выберите маршрут.")
            return
            
        if messagebox.askyesno("Подтверждение", "Удалить маршрут?"):
            try:
                self.vm.delete_route(r_id)
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))