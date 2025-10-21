from LoginScreen import Login_via_ID, Login_via_Email
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QGraphicsBlurEffect,
    QStackedWidget
)
from PyQt6.QtGui import QFont, QPixmap, QColor, QPalette
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect
import sys

class VoteX_About(QWidget):
    def __init__ (self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 930)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.blur_overlay = None
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 930)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        header = QLabel("About This System", center_panel)
        header.setGeometry(120, 40, 1720, 50)
        header.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 32px;
                font-weight: bold;
                font-family: Arial;
            }
        """)
        header.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        upper_line = QFrame(center_panel)
        upper_line.setGeometry(100, 100, 1720, 3)
        upper_line.setFrameShape(QFrame.Shape.HLine)
        upper_line.setFrameShadow(QFrame.Shadow.Sunken)
        upper_line.setStyleSheet("background-color: #00DEE5; border: none;")

        title = QLabel("VoteX - Student Voting System | Version 1.0.0 (Released: October 2025)", center_panel)
        title.setGeometry(150, 120, 1720, 50)
        title.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        overview = QLabel(center_panel)
        overview.setGeometry(150, 190, 1720, 100)
        overview.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        overview.setWordWrap(True)
        overview.setText(
            "<b>Overview:</b><br>"
            "This system offers a secure, transparent, and convenient solution for student elections. "
            "It aims to modernize the voting experience by providing an accessible and efficient platform."
        )

        mission = QLabel(center_panel)
        mission.setGeometry(150, 310, 1720, 100)
        mission.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        mission.setWordWrap(True)
        mission.setText(
            "<b>Mission:</b><br>"
            "To provide a user-friendly, reliable, and efficient voting system that enhances the integrity and convenience of student elections through digital innovation."
        )

        dev = QLabel(center_panel)
        dev.setGeometry(150, 430, 1720, 100)
        dev.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        dev.setWordWrap(True)
        dev.setText(
            "<b>Developed By:</b><br>"
            "Maysie Pajarillaga | ITechUniversal<br>"
            "Website: www.itech.universal.com"
        )

        contact = QLabel(center_panel)
        contact.setGeometry(150, 550, 1720, 100)
        contact.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        contact.setWordWrap(True)
        contact.setText(
            "<b>Contact:</b><br>"
            "mitsyramos@gmail.com<br>"
            "+63 970 063 7257"
        )


        legal = QLabel(center_panel)
        legal.setGeometry(150, 650, 1720, 100)
        legal.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        legal.setWordWrap(True)
        legal.setText(
            "<b>Legal:</b><br>"
            "© 2025 VoteX - Student Voting System. All rights reserved."
        )

        credits = QLabel(center_panel)
        credits.setGeometry(150, 750, 1720, 80)
        credits.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 26px;
                font-family: Arial;
            }
        """)
        credits.setWordWrap(True)
        credits.setText(
            "<b>Credits:</b><br>"
            "Special thanks to our mentor and all community partners who supported the development of this system."
        )

class VoteX_Home(QWidget):
    def __init__ (self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 930)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.blur_overlay = None
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 930)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        welcome_text = QLabel("Welcome to VoteX", center_panel)
        welcome_text.setStyleSheet("""
            QLabel {
                font-size: 100px;
                font-weight: bold;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)
        welcome_text.setGeometry(530, 70, 900, 140)

        SC_election = QLabel("Student Council Election", center_panel)
        SC_election.setStyleSheet("""
            QLabel {
                font-size: 70px;
                font-weight: 500;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        SC_election.setGeometry(600, 170, 900, 140)

        login_text = QLabel("Login", center_panel)
        login_text.setStyleSheet("""
            QLabel {
                font-size: 50px;
                font-weight: 600;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        login_text.setGeometry(900, 320, 300, 140)

        login_line = QFrame(center_panel)
        login_line.setGeometry(520, 450, 900, 2)
        login_line.setFrameShape(QFrame.Shape.HLine)
        login_line.setFrameShadow(QFrame.Shadow.Sunken)
        login_line.setStyleSheet("background-color: #00DEE5; border: none;")

        id_button = QPushButton("via ID Number", center_panel)
        id_button.setStyleSheet("""
            QPushButton {
                background-color: #200F23;
                color: white;
                font-weight: bold;
                font-size: 16px;
                border: none;
                border-radius: 10px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }
        """)
        id_button.setGeometry(610, 500, 280, 60)
        id_button.clicked.connect(self.open_id_login)

        line = QFrame(center_panel)
        line.setGeometry(960, 470, 2, 120)
        line.setFrameShape(QFrame.Shape.VLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        line.setStyleSheet("background-color: #00DEE5; border: none;")

        email_button = QPushButton("via School Email", center_panel)
        email_button.setStyleSheet("""
            QPushButton {
                background-color: #200F23;
                color: white;
                font-weight: bold;
                font-size: 16px;
                border: none;
                border-radius: 10px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }   
        """)
        email_button.setGeometry(1030, 500, 280, 60)
        email_button.clicked.connect(self.open_email_login)

        image_box = QLabel(center_panel)
        image_box.setGeometry(210, 650, 1500, 250)
        pixmap_pic = QPixmap("icons/votex_banner.png")
        image_box.setPixmap(pixmap_pic.scaled(1500, 250, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        image_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_box.setStyleSheet("""
            QFrame { 
                background-color: #00DEE5;
                border-radius: 10px; 
            } 
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor("#00DEE5"))
        shadow.setOffset(0, 0)
        image_box.setGraphicsEffect(shadow)

        effects = [welcome_text, SC_election, login_text]
        for e in effects:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#00DEE5"))
            shadow.setOffset(0, 0)
            e.setGraphicsEffect(shadow)

    def show_blur_overlay(self):
         if not self.blur_overlay:
            self.blur_overlay = QWidget(self)
            self.blur_overlay.setGeometry(self.rect())
            self.blur_overlay.setStyleSheet("background-color: rgba(0, 0, 0, 100);")
            blur_effect = QGraphicsBlurEffect()
            blur_effect.setBlurRadius(100)
            self.blur_overlay.setGraphicsEffect(blur_effect)
            self.blur_overlay.show()

    # disappearing of the blur effect
    def hide_blur_overlay(self):
        if self.blur_overlay:
            self.blur_overlay.deleteLater()
            self.blur_overlay = None

    # id modal
    def open_id_login(self):
        self.show_blur_overlay()

        self.login_modal = Login_via_ID()
        self.login_modal.show()

        self.login_modal.switch_to_email.connect(self.switch_to_email_login)
        self.login_modal.finished.connect(self.hide_blur_overlay)

    # email modal
    def open_email_login(self):
        self.show_blur_overlay()

        self.login_modal = Login_via_Email()
        self.login_modal.show()
        self.login_modal.switch_to_id.connect(self.switch_to_id_login)
        self.login_modal.finished.connect(self.hide_blur_overlay)

    # modal switching
    def switch_to_email_login(self):
        self.login_modal.close()
        self.open_email_login()

    def switch_to_id_login(self):
        self.login_modal.close()
        self.open_id_login()

class VoteX_Welcome(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 1080)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.blur_overlay = None
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)
        self.setCentralWidget(main)

        panel = QFrame(main)
        panel.setStyleSheet(""" 
            QFrame {
                background-color: #150029;
            }
        """)
        panel.setGeometry(0, 0, 1920, 150)

        VoteX_Icon = QLabel(panel)
        VoteX_Icon.setStyleSheet("border: none;")
        pixmap = QPixmap("icons/cyan_logo.png")
        VoteX_Icon.setPixmap(
            pixmap.scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        VoteX_Icon.setGeometry(10, 10, 120, 120)

        votex = QLabel("VoteX", panel)
        votex.setStyleSheet("QLabel { color: #00DEE5; border: none; }")
        votex.setGeometry(150, 26, 200, 80)
        font = QFont("Infer")
        font.setPointSize(40)
        font.setWeight(QFont.Weight.Black)
        votex.setFont(font)

        self.home_button = QPushButton("Home", panel)
        self.home_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
        """)

        self.home_button.setGeometry(1200, 40, 180, 60)

        self.about_button = QPushButton("About", panel)
        self.about_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
        """)
        self.about_button.setGeometry(1400, 40, 180, 60)

        exit_button = QPushButton("Exit", panel)
        exit_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
        """)
        exit_button.setGeometry(1700, 40, 180, 60)
        exit_button.clicked.connect(self.close)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 150, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        buttons = [self.home_button, self.about_button, exit_button]
        for button in buttons:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#54C0C4"))
            shadow.setOffset(0, 0)
            button.setGraphicsEffect(shadow)

        self.home_line = QFrame(panel)
        self.home_line.setGeometry(1200, 100, 180, 2)
        self.home_line.setStyleSheet("""
            QFrame {
                background-color: #00DEE5;
                border: none;
                }
            """)

        self.stack = QStackedWidget(main)
        self.stack.setGeometry(0, 150, 1920, 930)

        self.home_screen = VoteX_Home()
        self.about_screen = VoteX_About()

        self.stack.addWidget(self.home_screen)
        self.stack.addWidget(self.about_screen)

        self.stack.setCurrentWidget(self.home_screen)

        self.home_button.clicked.connect(lambda: self.switch_screen(self.home_button, self.home_screen, 1200))
        self.about_button.clicked.connect(lambda: self.switch_screen(self.about_button, self.about_screen, 1402))

    def switch_screen(self, button, widget, x_position):
        self.stack.setCurrentWidget(widget)
        self.animate_line_to(x_position)

    def animate_line_to(self, target_x):
        animation = QPropertyAnimation(self.home_line, b"geometry")
        animation.setDuration(100)
        animation.setStartValue(self.home_line.geometry())
        animation.setEndValue(QRect(target_x, 100, 180, 2))
        animation.start()
        self.animation = animation

if __name__ == "__main__":
    app = QApplication(sys.argv)
    welcome = VoteX_Welcome()
    welcome.show()
    sys.exit(app.exec())