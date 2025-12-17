
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk

def apply_treeview_style():
    """Настраивает цвета таблицы (Treeview) под тему CustomTkinter"""
    mode = ctk.get_appearance_mode()
    
    if mode == "Dark":
        bg_color = "#2b2b2b"       # Цвет фона карточек в темной теме
        fg_color = "#ffffff"       # Белый текст
        selected_bg = "#1f538d"    # Синий при выделении
        header_bg = "#3a3a3a"      # Чуть светлее фона
        header_fg = "#ffffff"
    else:
        bg_color = "#ffffff"       # Белый фон в светлой теме
        fg_color = "#000000"       # Черный текст
        selected_bg = "#3a7ebf"    # Синий при выделении
        header_bg = "#f0f0f0"      # Светло-серый заголовок
        header_fg = "#000000"

    style = ttk.Style()
    style.theme_use("default")

    # Настройка строк
    style.configure("Treeview",
                    background=bg_color,
                    foreground=fg_color,
                    fieldbackground=bg_color,
                    borderwidth=0,
                    rowheight=30,
                    font=("Roboto", 11))
    
    # Настройка заголовков
    style.configure("Treeview.Heading",
                    background=header_bg,
                    foreground=header_fg,
                    relief="flat",
                    font=("Roboto", 11, "bold"))
    
    # Цвет выделения
    style.map("Treeview",
              background=[("selected", selected_bg)],
              foreground=[("selected", "white")])