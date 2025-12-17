
import customtkinter as ctk
from tkinter import ttk, messagebox
from view.style_helper import apply_treeview_style
from view.new_route_window import NewRouteWindow
from view.new_work_window import NewWorkWindow
from view.new_driver_window import NewDriverWindow

class BasePage(ctk.CTkFrame):
    """Базовый класс для страниц с таблицей"""
    def __init__(self, parent, title):
        super().__init__(parent, fg_color="transparent")
        
        # Заголовок и Панель инструментов
        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        ctk.CTkLabel(top_frame, text=title, font=("Roboto Medium", 24)).pack(side="left")
        
        # Кнопки справа
        self.btn_del = ctk.CTkButton(top_frame, text="Удалить", width=80, fg_color="#FF3B30", hover_color="#C42B20", command=self.on_delete)
        self.btn_del.pack(side="right", padx=(10, 0))
        
        self.btn_edit = ctk.CTkButton(top_frame, text="Изменить", width=80, fg_color="transparent", border_width=2,text_color=("black", "white"),      
                                      border_color=("black", "white"),    
                                      hover_color=("gray85", "gray25"),   command=self.on_edit)
        self.btn_edit.pack(side="right", padx=(10, 0))
        
        self.btn_add = ctk.CTkButton(top_frame, text="+ Добавить", width=100, command=self.on_add)
        self.btn_add.pack(side="right")

        # Таблица
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Скроллбар
        self.scrollbar = ttk.Scrollbar(self.tree_frame)
        self.scrollbar.pack(side="right", fill="y")
        
        # Treeview (создается в наследниках)
        self.tree = None 

    def setup_tree(self, columns):
        apply_treeview_style() # Применяем цвета
        self.tree = ttk.Treeview(self.tree_frame, columns=columns, show="headings", yscrollcommand=self.scrollbar.set)
        self.scrollbar.config(command=self.tree.yview)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
            
        self.tree.pack(side="left", fill="both", expand=True)

    # Заглушки методов
    def on_add(self): pass
    def on_edit(self): pass
    def on_delete(self): pass


class RoutesPage(BasePage):
    def __init__(self, parent, vm):
        super().__init__(parent, "Маршруты")
        self.vm = vm
        self.setup_tree(("ID", "Название", "Км", "Дней", "Оплата"))
        self.tree.column("ID", width=40)
        self.tree.column("Название", width=250)
        
        self.vm.set_on_data_changed(self.refresh)
        self.refresh()

    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for r in self.vm.routes:
            self.tree.insert("", "end", values=(r.id, r.name, r.distance, r.days_count, r.payment))

    def on_add(self):
        dialog = NewRouteWindow(self)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.vm.add_route(dialog.result["name"], dialog.result["distance"], dialog.result["days_count"], dialog.result["payment"])
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))

    def on_edit(self):
        sel = self.tree.selection()
        if not sel: return
        r_id = int(self.tree.item(sel[0])["values"][0])
        r = self.vm.get_route_by_id(r_id)
        
        dialog = NewRouteWindow(self, r.id, r.name, r.distance, r.days_count, r.payment)
        self.wait_window(dialog)
        if dialog.result:
            self.vm.update_route(r_id, dialog.result["name"], dialog.result["distance"], dialog.result["days_count"], dialog.result["payment"])

    def on_delete(self):
        sel = self.tree.selection()
        if not sel: return
        r_id = int(self.tree.item(sel[0])["values"][0])
        if messagebox.askyesno("Удаление", "Удалить маршрут?"):
            try:
                self.vm.delete_route(r_id)
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))


class WorkDonePage(BasePage):
    def __init__(self, parent, vm, route_vm, driver_vm):
        super().__init__(parent, "Журнал перевозок")
        self.vm = vm
        self.route_vm = route_vm
        self.driver_vm = driver_vm
        
        self.setup_tree(("Маршрут", "Водитель", "Отправка", "Возврат", "Премия"))
        self.tree.column("Маршрут", width=200)
        
        self.vm.set_on_data_changed(self.refresh)
        self.refresh()

    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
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

    def on_add(self):
        dialog = NewWorkWindow(self, self.route_vm.routes, self.driver_vm.drivers)
        self.wait_window(dialog)
        if dialog.result:
            self.vm.add_work(**dialog.result)

    def on_edit(self):
        sel = self.tree.selection()
        if not sel: return
        idx = int(sel[0])
        w = self.vm.works[idx]
        dialog = NewWorkWindow(self, self.route_vm.routes, self.driver_vm.drivers, w.route_id, w.driver_id, w.date_start, w.date_end, w.bonus)
        self.wait_window(dialog)
        if dialog.result:
            self.vm.update_work(idx, **dialog.result)

    def on_delete(self):
        sel = self.tree.selection()
        if not sel: return
        if messagebox.askyesno("Удаление", "Удалить запись?"):
            self.vm.delete_work(int(sel[0]))


class DriversPage(BasePage):
    def __init__(self, parent, vm):
        super().__init__(parent, "Водители")
        self.vm = vm
        self.setup_tree(("ID", "Фамилия", "Имя", "Отчество", "Стаж"))
        
        self.tree.column("ID", width=40)
        self.tree.column("Фамилия", width=150)
        self.tree.column("Имя", width=150)
        self.tree.column("Отчество", width=150)
        self.tree.column("Стаж", width=80)
        
        self.vm.set_on_data_changed(self.refresh)
        self.refresh()

    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for d in self.vm.drivers:
            self.tree.insert("", "end", values=(d.id, d.last_name, d.first_name, d.patronymic, d.experience))

    def on_add(self):
        dialog = NewDriverWindow(self)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.vm.add_driver(**dialog.result)
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))

    def on_edit(self):
        sel = self.tree.selection()
        if not sel: return
        d_id = int(self.tree.item(sel[0])["values"][0])
        d = self.vm.get_driver_by_id(d_id)
        
        dialog = NewDriverWindow(self, d.id, d.last_name, d.first_name, d.patronymic, d.experience)
        self.wait_window(dialog)
        if dialog.result:
            self.vm.update_driver(d_id, **dialog.result)

    def on_delete(self):
        sel = self.tree.selection()
        if not sel: return
        d_id = int(self.tree.item(sel[0])["values"][0])
        if messagebox.askyesno("Удаление", "Удалить водителя?"):
            try:
                self.vm.delete_driver(d_id)
            except ValueError as e:
                messagebox.showerror("Ошибка", str(e))


class DashboardPage(ctk.CTkFrame):
    def __init__(self, parent, route_vm, driver_vm, work_done_vm):
        super().__init__(parent, fg_color="transparent")
        self.route_vm = route_vm
        self.driver_vm = driver_vm
        self.work_done_vm = work_done_vm

        # Заголовок
        ctk.CTkLabel(self, text="Обзор системы", font=("Roboto Medium", 28)).pack(pady=30, padx=40, anchor="w")

        # Контейнер для карточек (Grid)
        self.cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.cards_frame.pack(fill="x", padx=30)
        self.cards_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Карточки (сохраняем ссылки на лейблы, чтобы обновлять)
        self.lbl_routes = self.create_card("Маршруты", "🚚", 0, "#3B8ED0") # Синий
        self.lbl_drivers = self.create_card("Водители", "👤", 1, "#E09F3E") # Оранжевый
        self.lbl_works = self.create_card("Перевозки", "📦", 2, "#2CC985")  # Зеленый

        # Подписки на обновления
        self.route_vm.set_on_data_changed(self.update_stats)
        self.driver_vm.set_on_data_changed(self.update_stats)
        self.work_done_vm.set_on_data_changed(self.update_stats)
        
        self.update_stats()

    def create_card(self, title, icon, col, color):
        # Фрейм карточки
        card = ctk.CTkFrame(self.cards_frame, corner_radius=15)
        card.grid(row=0, column=col, padx=10, sticky="ew")
        
        # Цветная полоска сверху
        bar = ctk.CTkFrame(card, height=10, fg_color=color, corner_radius=5)
        bar.pack(fill="x", padx=2, pady=2)

        # Иконка и Заголовок
        ctk.CTkLabel(card, text=f"{icon}  {title}", font=("Roboto", 14), text_color="gray60").pack(pady=(15, 5))
        
        # Значение (Цифра)
        value_lbl = ctk.CTkLabel(card, text="0", font=("Roboto Medium", 40))
        value_lbl.pack(pady=(0, 20))
        
        return value_lbl

    def update_stats(self):
        # Обновляем цифры
        self.lbl_routes.configure(text=str(len(self.route_vm.routes)))
        self.lbl_drivers.configure(text=str(len(self.driver_vm.drivers)))
        self.lbl_works.configure(text=str(len(self.work_done_vm.works)))