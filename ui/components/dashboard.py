"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Dashboard (İçerik Alanı)
=========================================================
"""

import ttkbootstrap as ttk


class Dashboard(ttk.Frame):
    """
    Uygulamanın sağ içerik alanını yönetir.
    """

    def __init__(self, parent):
        super().__init__(parent)

        self.current_page = None

        self.build()

    # ---------------------------------------------------------

    def build(self):

        self.configure(
            padding=15
        )

        # Sayfaların gösterileceği ana alan
        self.page_container = ttk.Frame(self)

        self.page_container.pack(
            fill="both",
            expand=True
        )

    # ---------------------------------------------------------

    def clear(self):
        """
        Açık olan sayfayı temizler.
        """

        for widget in self.page_container.winfo_children():
            widget.destroy()

    # ---------------------------------------------------------

    def show_page(self, page_class):
        """
        İstenen sayfayı gösterir.
        """

        self.clear()

        self.current_page = page_class(self.page_container)

        self.current_page.pack(
            fill="both",
            expand=True
        )