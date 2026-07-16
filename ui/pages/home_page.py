"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Home Page
=========================================================
"""

from datetime import datetime

import ttkbootstrap as ttk

from ui.components.base_page import BasePage
from ui.components.stat_card import StatCard
from ui.components.info_card import InfoCard


class HomePage(BasePage):

    PAGE_TITLE = "🏠 Ana Sayfa"

    def __init__(self, parent):

        super().__init__(parent)

        self.create_dashboard()

    # -----------------------------------------------------

    def create_dashboard(self):

        self.create_welcome()

        self.create_statistics()

        self.create_bottom()

    # -----------------------------------------------------

    def create_welcome(self):

        frame = ttk.Labelframe(
            self.body,
            text=" Hoş Geldiniz ",
            padding=20
        )

        frame.pack(fill="x", pady=(0, 15))

        ttk.Label(
            frame,
            text="Spor Güvenliği Şube Müdürlüğü Görev Yönetim Sistemi",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")

        ttk.Label(
            frame,
            text="Çaykur Didi Stadyumu görev planlama ve personel yönetimi",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(5, 0))

        ttk.Separator(frame).pack(fill="x", pady=12)

        today = datetime.now().strftime("%d.%m.%Y")

        ttk.Label(
            frame,
            text=f"Tarih : {today}",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

    # -----------------------------------------------------

    def create_statistics(self):

        row = ttk.Frame(self.body)
        row.pack(fill="x", pady=(0, 15))

        cards = [

            ("👮", "Personeller", "0", "primary"),

            ("⚽", "Maçlar", "0", "success"),

            ("📋", "Görevler", "0", "warning"),

            ("🚨", "Ek Görevler", "0", "danger"),
        ]

        for icon, title, value, style in cards:

            card = StatCard(
                row,
                title=title,
                value=value,
                icon=icon,
                bootstyle=style
            )

            card.pack(
                side="left",
                expand=True,
                fill="x",
                padx=6
            )

    # -----------------------------------------------------

    def create_bottom(self):

        bottom = ttk.Frame(self.body)

        bottom.pack(
            fill="both",
            expand=True
        )

        left = InfoCard(
            bottom,
            "Son Maçlar",
            bootstyle="info"
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        left.add_text("Henüz maç bulunmuyor.")

        center = InfoCard(
            bottom,
            "Yaklaşan Görevler",
            bootstyle="warning"
        )

        center.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        center.add_text("Henüz görev bulunmuyor.")

        right = InfoCard(
            bottom,
            "Duyurular",
            bootstyle="success"
        )

        right.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        right.add_text("Sistem hazır.")