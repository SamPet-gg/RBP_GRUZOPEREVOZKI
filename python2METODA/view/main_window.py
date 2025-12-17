
import customtkinter as ctk
from view.pages import RoutesPage, WorkDonePage, DriversPage, DashboardPage
import os

# Темы
ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue")

class MainWindow(ctk.CTk):
    def __init__(self, route_vm, driver_vm, work_done_vm):
        super().__init__()
        self.title("Грузовые перевозки")
        self.geometry("1100x700")

        self.route_vm = route_vm
        self.driver_vm = driver_vm
        self.work_done_vm = work_done_vm

        # Сетка
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # === Sidebar ===
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(5, weight=1)

        # Логотип
        # self.logo_label = ctk.CTkLabel(self.sidebar, text="", font=ctk.CTkFont(size=18, weight="bold"))
        # self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 20))

        # Кнопки меню
        # Используем text_color=("gray10", "gray90") -> Черный в светлой теме, Белый в темной
        self.btn_dash = self.create_menu_btn("📊  Главная", 1, self.show_dashboard)
        self.btn_routes = self.create_menu_btn("🚚  Маршруты", 2, self.show_routes)
        self.btn_drivers = self.create_menu_btn("👤  Водители", 3, self.show_drivers)
        self.btn_journal = self.create_menu_btn("📦  Журнал", 4, self.show_journal)
        
        # Переключатель темы
        self.theme_switch = ctk.CTkSwitch(self.sidebar, text="Темная тема", command=self.change_theme)
        self.theme_switch.grid(row=6, column=0, padx=20, pady=20, sticky="s")
        self.theme_switch.select() # По умолчанию темная (если system dark)

        # Старт
        self.current_frame = None
        self.show_dashboard() # По умолчанию открываем дашборд

    def create_menu_btn(self, text, row, cmd):
        # text_color=("цвет_светлая_тема", "цвет_темная_тема")
        btn = ctk.CTkButton(self.sidebar, text=text, command=cmd, 
                            fg_color="transparent", 
                            text_color=("gray10", "gray90"), 
                            hover_color=("gray70", "gray30"), 
                            anchor="w", height=40, font=("Roboto Medium", 14))
        btn.grid(row=row, column=0, padx=10, pady=5, sticky="ew")
        return btn

    def select_btn(self, btn):
        # Сброс цветов
        for b in [self.btn_dash, self.btn_routes, self.btn_drivers, self.btn_journal]:
            b.configure(fg_color="transparent")
        # Подсветка активной
        btn.configure(fg_color=("gray75", "gray25"))

    # --- Методы переключения страниц ---

    def show_dashboard(self):
        self.select_btn(self.btn_dash)
        self.set_page(DashboardPage(self, self.route_vm, self.driver_vm, self.work_done_vm))

    def show_routes(self):
        self.select_btn(self.btn_routes)
        self.set_page(RoutesPage(self, self.route_vm))

    def show_drivers(self):
        self.select_btn(self.btn_drivers)
        self.set_page(DriversPage(self, self.driver_vm))

    def show_journal(self):
        self.select_btn(self.btn_journal)
        self.set_page(WorkDonePage(self, self.work_done_vm, self.route_vm, self.driver_vm))

    def set_page(self, page):
        if self.current_frame: 
            self.current_frame.destroy()
        self.current_frame = page
        self.current_frame.grid(row=0, column=1, sticky="nsew")

    def change_theme(self):
        if self.theme_switch.get():
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")
        # Принудительно обновляем стили таблицы
        from view.style_helper import apply_treeview_style
        apply_treeview_style()
        
        # Если текущая страница имеет таблицу, её нужно перерисовать (костыль для Treeview)
        # Проще всего - перезагрузить страницу
        if isinstance(self.current_frame, RoutesPage): self.show_routes()
        elif isinstance(self.current_frame, WorkDonePage): self.show_journal()
        elif isinstance(self.current_frame, DriversPage): self.show_drivers()