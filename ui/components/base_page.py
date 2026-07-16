"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Base Page
---------------------------------------------------------
 Bu sınıf uygulamadaki tüm sayfaların temelidir.
=========================================================
"""

import ttkbootstrap as ttk


class BasePage(ttk.Frame):
    """
    Tüm sayfaların ortak temel sınıfı.
    """

    PAGE_TITLE = ""

    def __init__(self, parent):

        super().__init__(parent)

        self.build()

    # ---------------------------------------------------------

    def build(self):

        self.pack(fill="both", expand=True)

        self.create_header()

        self.create_body()

    # ---------------------------------------------------------

    def create_header(self):

        self.header_frame = ttk.Frame(
            self,
            padding=(20, 15)
        )

        self.header_frame.pack(
            fill="x"
        )

        self.title_label = ttk.Label(
            self.header_frame,
            text=self.PAGE_TITLE,
            font=("Segoe UI", 22, "bold")
        )

        self.title_label.pack(
            side="left"
        )

        self.separator = ttk.Separator(
            self,
            orient="horizontal"
        )

        self.separator.pack(
            fill="x",
            padx=15
        )

    # ---------------------------------------------------------

    def create_body(self):

        self.body = ttk.Frame(
            self,
            padding=20
        )

        self.body.pack(
            fill="both",
            expand=True
        )