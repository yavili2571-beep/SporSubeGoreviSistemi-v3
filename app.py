"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Ana Uygulama
=========================================================
"""

import ttkbootstrap as ttk

from ui.components.header import Header
from ui.components.sidebar import Sidebar
from ui.components.dashboard import Dashboard
from ui.pages.home_page import HomePage


class SporSubeGorevApp:

    def __init__(self):

        # Ana pencere
        self.window = ttk.Window(themename="flatly")

        self.configure_window()

        self.build_ui()

    # ---------------------------------------------------------

    def configure_window(self):

        self.window.title(
            "SporSubeGorevSistemi v3 Professional"
        )

        width = 1500
        height = 900

        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        self.window.geometry(f"{width}x{height}+{x}+{y}")

        self.window.minsize(1200, 700)

    # ---------------------------------------------------------

    def build_ui(self):

        # ==========================
        # HEADER
        # ==========================

        self.header = Header(self.window)
        self.header.pack(fill="x")

        # ==========================
        # GÖVDE
        # ==========================

        self.body = ttk.Frame(self.window)
        self.body.pack(fill="both", expand=True)

        # ==========================
        # SIDEBAR
        # ==========================

        self.sidebar = Sidebar(self.body)
        self.sidebar.pack(side="left", fill="y")

        # ==========================
        # DASHBOARD
        # ==========================

        self.dashboard = Dashboard(self.body)
        self.dashboard.pack(
            side="left",
            fill="both",
            expand=True
        )
        
        self.dashboard.show_page(HomePage)

    # ---------------------------------------------------------

    def run(self):

        self.window.mainloop()