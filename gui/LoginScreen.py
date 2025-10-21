from database.queries import get_student_by_id, get_student_by_email, get_admin_by_email, get_staff_by_email
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel, QMessageBox,
    QWidget, QFrame, QGraphicsDropShadowEffect, QLineEdit, QCheckBox
)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt, pyqtSignal
import sys

class Login_via_ID(QMainWindow):
    # signals for switching and closing
    switch_to_email = pyqtSignal()
    finished = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.setGeometry(680, 240, 570, 600)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.Content()

    def Content(self):
        self.shadow_frame = QLabel(self)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        self.shadow_frame.setPixmap(pixmap_bg.scaled(570, 600, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        self.shadow_frame.setGeometry(0, 0, 570, 600)
        self.shadow_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor(128, 0, 128, 180))
        self.shadow_frame.setGraphicsEffect(shadow)

        main = QWidget(self.shadow_frame)
        main.setGeometry(0, 0, 570, 600)
        self.setCentralWidget(main)

        panel = QFrame(main)
        panel.setStyleSheet("background-color: #150029;")
        panel.setGeometry(0, 0, 570, 100)

        VoteX_Icon = QLabel(panel)
        VoteX_Icon.setStyleSheet("border: none;")
        pixmap = QPixmap("icons/cyan_logo.png")
        VoteX_Icon.setPixmap(
            pixmap.scaled(80, 80, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        VoteX_Icon.setGeometry(10, 10, 80, 80)

        votex = QLabel("VoteX", panel)
        votex.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                border: none;
            }
        """)
        votex.setGeometry(100, 10, 200, 80)
        font = QFont("Infer")
        font.setPointSize(30)
        font.setWeight(QFont.Weight.Black)
        votex.setFont(font)

        innerbox = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(440, 440, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setGeometry(66, 130, 440, 440)
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #7EC0DD;")

        ID_login = QLabel("Student ID", innerbox)
        ID_login.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 24px;
                font-weight: 600;
                color: #E9DCEE;
                background-color: transparent;
                border: none;
            }
        """)
        ID_login.setGeometry(50, 40, 200, 30)

        self.ID_text = QLineEdit(innerbox)
        self.ID_text.setStyleSheet("""
            QLineEdit {
                background-color: #F6CEFC;
                border: 2px solid #715F7F;
                color: #301934;
                font-size: 18px;
            }
        """)
        self.ID_text.setGeometry(50, 80, 340, 40)

        password = QLabel("Password", innerbox)
        password.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 24px;
                font-weight: 609;
                color: #E9DCEE;
                background-color: transparent;
                border: none;
            }
        """)
        password.setGeometry(50, 140, 200, 30)

        self.password_text = QLineEdit(innerbox)
        self.password_text.setStyleSheet("""
            QLineEdit {
                background-color: #F6CEFC;
                border: 2px solid #715F7F;
                color: #301934;
                font-size: 18px;
            }
        """)
        self.password_text.setGeometry(50, 180, 340, 40)
        self.password_text.setEchoMode(QLineEdit.EchoMode.Password)

        self.show_password = QCheckBox(innerbox)
        self.show_password.setGeometry(400, 190, 20, 20)
        self.show_password.setStyleSheet("""
            QCheckBox {
                background-color: #200031;
                outline: none;
            }
        """)
        self.show_password.stateChanged.connect(self.toggle_password)

        login_button = QPushButton("Login", innerbox)
        login_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: #E9DCEE;
                font-weight: bold;
                font-size: 18px;
                border-radius: 6px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }
        """)
        login_button.setGeometry(50, 240, 160, 36)
        login_button.clicked.connect(self.login_student)

        cancel_button = QPushButton("Cancel", innerbox)
        cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: #E9DCEE;
                font-weight: bold;
                font-size: 18px;
                border-radius: 6px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }
        """)
        cancel_button.setGeometry(230, 240, 160, 36)
        cancel_button.clicked.connect(self.close)

        contanct_support = QPushButton("Contact Support", innerbox)
        contanct_support.setStyleSheet("""
            QPushButton {
                font: Infer;
                font-size: 16px;
                font-weight: 400;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)
        contanct_support.setGeometry(160, 300, 120, 20)
        contanct_support.clicked.connect(self.open_contact_support)

        login_via_email = QPushButton("Login via Student Email", innerbox)
        login_via_email.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: #F6CEFC;
                font-weight: bold;
                font-size: 18px;
                border-radius: 6px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }
        """)
        login_via_email.setGeometry(50, 370, 340, 36)
        login_via_email.clicked.connect(self.switch_to_email.emit)

        boxes = [innerbox, login_button, cancel_button, login_via_email]
        for box in boxes:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#715F7F"))
            shadow.setOffset(0, 0)
            box.setGraphicsEffect(shadow)

    def toggle_password(self, state):
        if self.show_password.isChecked():
            self.password_text.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_text.setEchoMode(QLineEdit.EchoMode.Password)

    def login_student(self):
        try:
            student_id = self.ID_text.text().strip()
            password = self.password_text.text().strip()

            if not student_id or not password:
                QMessageBox.warning(self, "Error", "Please enter both Student ID and password.")
                return

            # debug: show input
            print(f"DEBUG: Attempt login with ID='{student_id}' and password='{password}'")

            # query database safely
            try:
                student = get_student_by_id(student_id)
            except Exception as db_err:
                QMessageBox.critical(self, "Database Error", f"Query failed: {db_err}")
                print("DEBUG: Database error:", db_err)
                return

            print("DEBUG: student from DB =", student)

            # check result
            if not student or len(student) < 6:
                QMessageBox.warning(self, "Error", "Invalid credentials. Try again.")
                return

            if student[5] != password:
                QMessageBox.warning(self, "Error", "Invalid credentials. Try again.")
                return

            # build student data dict
            student_data = {
                "name": student[1],
                "course": student[2],
                "year": student[3],
                "email": student[4],
                "id_number": student[0]
            }

            from database import queries
            queries.insert_login_record(student[0], "Student ID", str(student_id))
            try:
                from StudentScreen import Main
                self.student_screen = Main(student_data)
                self.student_screen.show()
                self.hide()
            except Exception as import_err:
                QMessageBox.critical(self, "Import Error", f"Cannot open student screen: {import_err}")
                print("DEBUG: Import error:", import_err)

        except Exception as e:
            QMessageBox.critical(self, "Crash Error", str(e))
            print("DEBUG: Login crash:", e)

        # contact support modal
    def open_contact_support(self):
        try:
            from Modals import Contact_Support
            self.support_window = Contact_Support()
            self.support_window.show()

            self.setEnabled(False)
            self.support_window.show()
            self.support_window.finished.connect(lambda: self.setEnabled(True))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open Contact Support: {e}")
            print("DEBUG: Contact Support open error:", e)

    def closeEvent(self, event):
        self.finished.emit()
        super().closeEvent(event)

class Login_via_Email(QMainWindow):
    switch_to_id = pyqtSignal()
    finished = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.setGeometry(680, 240, 570, 600)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.Content()

    def Content(self):
        self.shadow_frame = QLabel(self)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        self.shadow_frame.setPixmap(pixmap_bg.scaled(570, 600, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        self.shadow_frame.setGeometry(0, 0, 570, 600)
        self.shadow_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor(128, 0, 128, 180))
        self.shadow_frame.setGraphicsEffect(shadow)

        main = QWidget(self.shadow_frame)
        main.setGeometry(0, 0, 570, 600)
        self.setCentralWidget(main)

        panel = QFrame(main)
        panel.setStyleSheet("""
            QFrame {
                background-color: #150029;
            }
        """)
        panel.setGeometry(0, 0, 570, 100)

        VoteX_Icon = QLabel(panel)
        VoteX_Icon.setStyleSheet("border: none;")
        pixmap = QPixmap("icons/cyan_logo.png")
        VoteX_Icon.setPixmap(
            pixmap.scaled(80, 80, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        VoteX_Icon.setGeometry(10, 10, 80, 80)

        votex = QLabel("VoteX", panel)
        votex.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                border: none;
            }
        """)
        votex.setGeometry(100, 10, 200, 80)
        font = QFont("Infer")
        font.setPointSize(30)
        font.setWeight(QFont.Weight.Black)
        votex.setFont(font)

        innerbox = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(440, 440, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setGeometry(66, 130, 440, 440)
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #7EC0DD;")

        email = QLabel("Email", innerbox)
        email.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 24px;
                font-weight: 600;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)
        email.setGeometry(50, 40, 200, 30)

        self.email_text = QLineEdit(innerbox)
        self.email_text.setStyleSheet("""
            QLineEdit {
                background-color: #F6CEFC;
                border: 2px solid #715F7F;
                color: #301934;
                font-size: 18px;
            }
        """)
        self.email_text.setGeometry(50, 80, 340, 40)

        password = QLabel("Password", innerbox)
        password.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 24px;
                font-weight: 609;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)
        password.setGeometry(50, 140, 200, 30)

        self.password_text = QLineEdit(innerbox)
        self.password_text.setStyleSheet("""
            QLineEdit {
                background-color: #F6CEFC;
                border: 2px solid #715F7F;
                color: #301934;
                font-size: 18px;
            }
        """)
        self.password_text.setGeometry(50, 180, 340, 40)
        self.password_text.setEchoMode(QLineEdit.EchoMode.Password)

        self.show_password = QCheckBox(innerbox)
        self.show_password.setGeometry(400, 190, 20, 20)
        self.show_password.setStyleSheet("""
            QCheckBox {
                background-color: #200031;
                outline: none;
            }
        """)
        self.show_password.stateChanged.connect(self.toggle_password)

        login_button = QPushButton("Login", innerbox)
        login_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: #E9DCEE;
                font-weight: bold;
                font-size: 18px;
                border-radius: 6px;
                outline: none;
                }
            QPushButton:hover {
                background-color: #2B0043;
                }
            QPushButton:pressed {
                background-color: #417485;
                }
            """)
        login_button.setGeometry(50, 240, 160, 36)
        login_button.clicked.connect(self.login_student)

        cancel_button = QPushButton("Cancel", innerbox)
        cancel_button.setStyleSheet("""
                    QPushButton {
                        background-color: #150029;
                        border: 2px solid #715F7F;
                        color: #E9DCEE;
                        font-weight: bold;
                        font-size: 18px;
                        border-radius: 6px;
                        outline: none;
                    }
                    QPushButton:hover {
                        background-color: #1B0035;
                    }
                    QPushButton:pressed {
                        background-color: #417485;
                    }
                """)
        cancel_button.setGeometry(230, 240, 160, 36)
        cancel_button.clicked.connect(self.close)

        contanct_support = QPushButton("Contact Support", innerbox)
        contanct_support.setStyleSheet("""
            QPushButton {
                font: Infer;
                font-size: 16px;
                font-weight: 400;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)
        contanct_support.setGeometry(160, 300, 120, 20)
        contanct_support.clicked.connect(self.open_contact_support)

        login_via_student_ID = QPushButton("Login via Student ID", innerbox)
        login_via_student_ID.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: #F6CEFC;
                font-weight: bold;
                font-size: 18px;
                border-radius: 6px;
                outline: none;
            }
            QPushButton:hover {
                background-color: #1B0035;
            }
            QPushButton:pressed {
                background-color: #417485;
            }
        """)
        login_via_student_ID.setGeometry(50, 370, 340, 36)
        login_via_student_ID.clicked.connect(self.switch_to_id.emit)

        boxes = [innerbox, login_button, cancel_button, login_via_student_ID]
        for box in boxes:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#715F7F"))
            shadow.setOffset(0, 0)
            box.setGraphicsEffect(shadow)

    def toggle_password(self, state):
        if self.show_password.isChecked():
            self.password_text.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_text.setEchoMode(QLineEdit.EchoMode.Password)

    def login_student(self):
        try:
            email = self.email_text.text().strip()
            password = self.password_text.text().strip()

            if not email or not password:
                QMessageBox.warning(self, "Error", "Please enter both email and password.")
                return

            print(f"DEBUG: Attempt login with Email='{email}' and password='{password}'")

            # --- Try Student ---
            try:
                student = get_student_by_email(email)
            except Exception as db_err:
                QMessageBox.critical(self, "Database Error", f"Query failed: {db_err}")
                print("DEBUG: Database error:", db_err)
                return

            if student and len(student) >= 6 and student[5] == password:
                student_data = {
                    "name": student[1],
                    "course": student[2],
                    "year": student[3],
                    "email": student[4],
                    "id_number": str(student[0])
                }
                from database import queries
                queries.insert_login_record(student[0], "Student Email", email)
                try:
                    from StudentScreen import Main
                    self.student_screen = Main(student_data)
                    self.student_screen.show()
                    self.hide()
                    return
                except Exception as import_err:
                    QMessageBox.critical(self, "Import Error", f"Cannot open student screen: {import_err}")
                    print("DEBUG: Import error:", import_err)
                    return

            # --- Try Admin ---
            try:
                admin = get_admin_by_email(email)
                print("DEBUG: admin from DB =", admin)
            except Exception as db_err:
                QMessageBox.critical(self, "Database Error", f"Admin query failed: {db_err}")
                print("DEBUG: Admin database error:", db_err)
                return

            if admin and len(admin) >= 4 and admin[3] == password:
                print("DEBUG: Admin login successful")
                adminID = admin[0]
                fullName = admin[1]
                try:
                    from AdminScreen import VoteX_Admin
                    self.admin_screen = VoteX_Admin(adminID=adminID, fullName=fullName)
                    self.admin_screen.show()
                    self.hide()
                    return
                except Exception as import_err:
                    QMessageBox.critical(self, "Import Error", f"Cannot open admin screen: {import_err}")
                    print("DEBUG: Import error:", import_err)
                    return

            # --- Try Staff ---
            try:
                staff = get_staff_by_email(email)
                print("DEBUG: staff from DB =", staff)
            except Exception as db_err:
                QMessageBox.critical(self, "Database Error", f"Staff query failed: {db_err}")
                print("DEBUG: Staff database error:", db_err)
                return

            if staff and len(staff) >= 4 and staff[3] == password:
                print("DEBUG: Staff login successful")
                staffID = staff[0]
                fullName = staff[1]
                try:
                    from StaffScreen import VoteX_Staff
                    self.staff_screen = VoteX_Staff(staffID=staffID, fullName=fullName)
                    self.staff_screen.show()
                    self.hide()
                    return
                except Exception as import_err:
                    QMessageBox.critical(self, "Import Error", f"Cannot open staff screen: {import_err}")
                    print("DEBUG: Import error:", import_err)
                    return

            # --- If all failed ---
            QMessageBox.warning(self, "Error", "Invalid credentials. Try again.")

        except Exception as e:
            QMessageBox.critical(self, "Crash Error", str(e))
            print("DEBUG: Login crash:", e)

    # contact support modal
    def open_contact_support(self):
        try:
            from Modals import Contact_Support
            self.support_window = Contact_Support()
            self.support_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open Contact Support: {e}")
            print("DEBUG: Contact Support open error:", e)

# BLUR EFFECTS
    def closeEvent(self, event):
        self.finished.emit()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    login = Login_via_Email()
    login.show()
    sys.exit(app.exec())