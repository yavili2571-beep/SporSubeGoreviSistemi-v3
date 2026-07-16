"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Information Card Component
=========================================================
"""

import ttkbootstrap as ttk


class InfoCard(ttk.Labelframe):
    """
    Dashboard bilgi kartı.

    Kullanım Alanları

    - Son Maçlar
    - Yaklaşan Maçlar
    - Son Görevler
    - Duyurular
    - Son Eklenen Personeller
    """

    def __init__(
        self,
        parent,
        title,
        bootstyle="secondary"
    ):

        super().__init__(
            parent,
            text=f"  {title}  ",
            bootstyle=bootstyle,
            padding=15
        )

        self.title = title

        self.build()

    # ---------------------------------------------------------

    def build(self):

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.content = ttk.Frame(self)

        self.content.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

    # ---------------------------------------------------------

    def add_widget(self, widget):

        """
        Hazır oluşturulmuş widget ekler.
        """

        widget.pack(
            fill="x",
            pady=2
        )

    # ---------------------------------------------------------

    def add_text(
        self,
        text,
        font=("Segoe UI", 10)
    ):

        """
        Kart içerisine yazı ekler.
        """

        label = ttk.Label(
            self.content,
            text=text,
            font=font,
            anchor="w"
        )

        label.pack(
            fill="x",
            pady=2
        )

        return label

    # ---------------------------------------------------------

    def clear(self):

        """
        Kart içeriğini temizler.
        """

        for widget in self.content.winfo_children():
            widget.destroy()