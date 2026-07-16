"""
=========================================================
 SporSubeGorevSistemi v3 Professional
---------------------------------------------------------
 Professional Header Component
=========================================================
"""

from datetime import datetime
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from ui.styles.colors import Colors
from ui.styles.fonts import Fonts


class Header(ttk.Frame):
    """
    Uygulamanın üst başlık alanı.

    İçerik

    ----------------------------------------------------
    Sol
        Logo
        Kurum adı

    Orta
        Sayfa Başlığı

    Sağ
        Tarih
        Saat
        Kullanıcı
    ----------------------------------------------------
    """

    HEIGHT = 90

    # --------------------------------------------------

    def __init__(
        self,
        master,
        page_title="Ana Sayfa",
        username="Yönetici"
    ):

        super().__init__(
            master,
            bootstyle="light"
        )

        self.page_title = page_title
        self.username = username

        self.configure(height=self.HEIGHT)

        self.pack_propagate(False)

        self.build()

        self.update_clock()

    # --------------------------------------------------

    def build(self):

        self.configure(
            style="Header.TFrame"
        )

        # -----------------------------------------------
        # Sol
        # -----------------------------------------------

        self.left_frame = ttk.Frame(
            self,
            style="Header.TFrame"
        )

        self.left_frame.pack(
            side=LEFT,
            fill=Y,
            padx=(25, 0)
        )

        # Logo

        self.logo = ttk.Label(
            self.left_frame,
            text="🛡",
            font=("Segoe UI Emoji", 30),
            background=Colors.HEADER_BG,
            foreground=Colors.PRIMARY
        )

        self.logo.pack(
            side=LEFT,
            padx=(0, 15)
        )

        # Kurum

        self.title_frame = ttk.Frame(
            self.left_frame,
            style="Header.TFrame"
        )

        self.title_frame.pack(
            side=LEFT,
            pady=10
        )

        self.title1 = ttk.Label(
            self.title_frame,
            text="T.C. RİZE İL EMNİYET MÜDÜRLÜĞÜ",
            font=Fonts.HEADER_TITLE,
            background=Colors.HEADER_BG,
            foreground=Colors.TEXT_DARK
        )

        self.title1.pack(
            anchor=W
        )

        self.title2 = ttk.Label(
            self.title_frame,
            text="Spor Güvenliği Şube Müdürlüğü",
            font=Fonts.NORMAL_BOLD,
            background=Colors.HEADER_BG,
            foreground=Colors.PRIMARY
        )

        self.title2.pack(
            anchor=W
        )

        # -----------------------------------------------
        # Orta
        # -----------------------------------------------

        self.center_frame = ttk.Frame(
            self,
            style="Header.TFrame"
        )

        self.center_frame.pack(
            side=LEFT,
            expand=True
        )

        self.page_label = ttk.Label(
            self.center_frame,
            text=self.page_title,
            font=Fonts.PAGE_TITLE,
            background=Colors.HEADER_BG,
            foreground=Colors.TEXT_DARK
        )

        self.page_label.pack(
            expand=True
        )

        # -----------------------------------------------
        # Sağ
        # -----------------------------------------------

        self.right_frame = ttk.Frame(
            self,
            style="Header.TFrame"
        )

        self.right_frame.pack(
            side=RIGHT,
            padx=25,
            pady=10
        )

        self.date_label = ttk.Label(
            self.right_frame,
            text="",
            font=Fonts.SMALL,
            background=Colors.HEADER_BG,
            foreground=Colors.TEXT_MUTED
        )

        self.date_label.pack(
            anchor=E
        )

        self.time_label = ttk.Label(
            self.right_frame,
            text="",
            font=Fonts.NORMAL_BOLD,
            background=Colors.HEADER_BG,
            foreground=Colors.PRIMARY
        )

        self.time_label.pack(
            anchor=E
        )

        ttk.Separator(
            self.right_frame,
            orient=HORIZONTAL
        ).pack(
            fill=X,
            pady=6
        )

        self.user_label = ttk.Label(
            self.right_frame,
            text=f"👤 {self.username}",
            font=Fonts.NORMAL,
            background=Colors.HEADER_BG,
            foreground=Colors.TEXT_DARK
        )

        self.user_label.pack(
            anchor=E
        )

    # --------------------------------------------------

    def update_clock(self):

        now = datetime.now()

        self.date_label.configure(
            text=now.strftime("%d.%m.%Y")
        )

        self.time_label.configure(
            text=now.strftime("%H:%M:%S")
        )

        self.after(
            1000,
            self.update_clock
        )

    # --------------------------------------------------

    def set_page_title(self, title: str):

        """
        Sayfa başlığını değiştir.
        """

        self.page_title = title

        self.page_label.configure(
            text=title
        )

    # --------------------------------------------------

    def set_username(self, username: str):

        """
        Aktif kullanıcı adını değiştir.
        """

        self.username = username

        self.user_label.configure(
            text=f"👤 {username}"
        )