"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Sidebar (Sol Menü)
=========================================================
"""

import ttkbootstrap as ttk


class Sidebar(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bootstyle="dark")

        self.buttons = {}

        self.build()

    # ---------------------------------------------------------

    def build(self):

        self.configure(width=260)

        title = ttk.Label(
            self,
            text="MENÜ",
            font=("Segoe UI", 16, "bold"),
            anchor="center"
        )

        title.pack(fill="x", pady=(20, 25))

        menus = [

            ("🏠  Ana Sayfa", "home"),

            ("📅  Sezonlar", "seasons"),

            ("🗓  Fikstür", "fixture"),

            ("⚽  Maçlar", "matches"),

            ("👮  Personeller", "personnel"),

            ("📋  Görev Atamaları", "assignments"),

            ("🚨  Ek Görevler", "extra_tasks"),

            ("📊  İstatistikler", "statistics"),

            ("📄  Raporlar", "reports"),

            ("⚙  Ayarlar", "settings"),
        ]

        for text, key in menus:

            button = ttk.Button(
                self,
                text=text,
                bootstyle="secondary",
                width=24
            )

            button.pack(
                fill="x",
                padx=12,
                pady=4,
                ipady=8
            )

            self.buttons[key] = button