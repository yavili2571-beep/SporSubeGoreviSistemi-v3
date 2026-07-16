"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Stat Card Component
=========================================================
"""

import ttkbootstrap as ttk


class StatCard(ttk.Frame):
    """
    Dashboard istatistik kartı.
    """

    def __init__(
        self,
        parent,
        title,
        value="0",
        icon="",
        bootstyle="primary"
    ):

        super().__init__(parent)

        self.title = title
        self.value = value
        self.icon = icon
        self.bootstyle = bootstyle

        self.build()

    # -----------------------------------------------------

    def build(self):

        self.configure(
            padding=15,
            bootstyle=self.bootstyle
        )

        self.columnconfigure(1, weight=1)

        # -----------------------------
        # İkon
        # -----------------------------

        self.icon_label = ttk.Label(
            self,
            text=self.icon,
            font=("Segoe UI Emoji", 26)
        )

        self.icon_label.grid(
            row=0,
            column=0,
            rowspan=2,
            padx=(5, 15),
            pady=5,
            sticky="n"
        )

        # -----------------------------
        # Başlık
        # -----------------------------

        self.title_label = ttk.Label(
            self,
            text=self.title,
            font=("Segoe UI", 11, "bold")
        )

        self.title_label.grid(
            row=0,
            column=1,
            sticky="w"
        )

        # -----------------------------
        # Değer
        # -----------------------------

        self.value_label = ttk.Label(
            self,
            text=self.value,
            font=("Segoe UI", 24, "bold")
        )

        self.value_label.grid(
            row=1,
            column=1,
            sticky="w"
        )

    # -----------------------------------------------------

    def set_value(self, value):
        """
        Kart üzerindeki değeri günceller.
        """

        self.value = str(value)

        self.value_label.configure(
            text=self.value
        )