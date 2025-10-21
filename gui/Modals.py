from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QLineEdit, QCheckBox
)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
import sys

class Contact_Support(QMainWindow):
    finished = pyqtSignal()

    def __init__(self, student_id=None, issue_type=None):
        super().__init__()
        self.student_id = student_id
        self.issue_type = issue_type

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
        self.shadow_frame.setStyleSheet("border: 2px solid #715F7F")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor("#715F7F"))
        self.shadow_frame.setGraphicsEffect(shadow)

        main = QWidget(self.shadow_frame)
        main.setGeometry(0, 0, 570, 600)
        self.setCentralWidget(main)

        innerbox = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(440, 440, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #00DEE5;")
        innerbox.setGeometry(66, 60, 440, 480)

        CS_text = QLabel("Contact Support", innerbox)
        CS_text.setStyleSheet("""
        QLabel {
                font: Infer;
                font-size: 36px;
                font-weight: bold;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)
        CS_text.setGeometry(78, 10, 300, 90)

        select_text = QLabel("Select", innerbox)
        select_text.setStyleSheet("""
        QLabel {
            font: Infer;
            font-size: 28px;
            font-weight: 600;   /* semi-bold */
            color: white;
            background-color: transparent;
            border: none;
        }
        """)
        select_text.setGeometry(180, 80, 200, 40)

        ballot_question = QPushButton("Ballot Question", innerbox)
        ballot_question.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: white;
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
        ballot_question.setGeometry(60, 150, 320, 50)
        ballot_question.clicked.connect(lambda: self.open_input_dialog("Ballot Question"))

        help_request = QPushButton("Help Request", innerbox)
        help_request.setStyleSheet("""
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
        help_request.setGeometry(60, 230, 320, 50)
        help_request.clicked.connect(lambda: self.open_input_dialog("Help Request"))

        report_issue = QPushButton("Report Issue", innerbox)
        report_issue.setStyleSheet("""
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
        report_issue.setGeometry(60, 310, 320, 50)
        report_issue.clicked.connect(lambda: self.open_input_dialog("Report Issue"))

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
        cancel_button.setGeometry(108, 400, 230, 40)
        cancel_button.clicked.connect(self.close)

    def closeEvent(self, event):
        self.finished.emit()
        super().closeEvent(event)

    # input dialogs for askign questons or assists
    def open_input_dialog(self, issue_type):
        from PyQt6.QtWidgets import QInputDialog, QMessageBox

        title = f"{issue_type}"
        prompt = {
            "Ballot Question": "Type your question about the ballot or candidates:",
            "Help Request": "Describe your issue or assistance request:",
            "Report Issue": "Describe the technical problem you encountered:",
        }.get(issue_type, "Enter your message:")

        text, ok = QInputDialog.getMultiLineText(self, title, prompt)

        if ok and text.strip():
            self.save_issue_to_db(issue_type, text.strip())
            QMessageBox.information(self, "Submitted", "✅ Your message has been sent successfully!")
        else:
            QMessageBox.warning(self, "Cancelled", "No message submitted.")

    # save to the database
    def save_issue_to_db(self, issue_type, message):
        try:
            import database.queries as queries
            student_id = getattr(self, "student_id", None)
            success = queries.insert_support_request(issue_type, message, student_id)
            if success:
                print(f"✅ {issue_type} saved to database: {message[:50]}...")
            else:
                print(f"⚠️ Failed to save {issue_type} to database.")
        except Exception as e:
            print(f"❌ Database error: {e}")

class Vote_Confirmation(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setGeometry(680, 350, 570, 300)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.Content()

    def Content(self):
        self.shadow_frame = QLabel(self)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        self.shadow_frame.setPixmap(pixmap_bg.scaled(570, 300, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        self.shadow_frame.setGeometry(0, 0, 570, 300)
        self.shadow_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.shadow_frame.setStyleSheet("border: 2px solid #715F7F")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor("#715F7F"))
        self.shadow_frame.setGraphicsEffect(shadow)

        main = QWidget(self.shadow_frame)
        main.setGeometry(0, 0, 570, 300)
        self.setCentralWidget(main)

        innerbox = QLabel(main)
        innerbox.setGeometry(40, 30, 490, 140)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(490, 140, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #00DEE5;")

        confirmation_text = QLabel("Are you sure you want to \nvote this candidate?", innerbox)
        confirmation_text.setGeometry(46, 16, 400, 100)
        confirmation_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        confirmation_text.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 32px;
                font-weight: bold;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)

        confirm_button = QPushButton("Confirm", main)
        confirm_button.setGeometry(70, 210, 200, 40)
        confirm_button.setStyleSheet("""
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
        confirm_button.clicked.connect(self.open_successful_vote)  # now works

        cancel_button = QPushButton("Cancel", main)
        cancel_button.setGeometry(300, 210, 200, 40)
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
        cancel_button.clicked.connect(self.close)

    def open_successful_vote(self):
        self.vote_modal = Successful_Vote()
        self.vote_modal.show()
        self.close()

class Confirmation_Logout(QMainWindow):
    def __init__(self, on_confirm=None):
        super().__init__()

        self.on_confirm = on_confirm  # Save the callback

        self.setGeometry(680, 350, 570, 300)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.Content()

    def Content(self):
        self.shadow_frame = QLabel(self)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        self.shadow_frame.setPixmap(pixmap_bg.scaled(570, 300, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        self.shadow_frame.setGeometry(0, 0, 570, 300)
        self.shadow_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.shadow_frame.setStyleSheet("border: 2px solid #00DEE5")


        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(0)
        shadow.setColor(QColor("#00DEE5"))
        self.shadow_frame.setGraphicsEffect(shadow)

        main = QWidget(self.shadow_frame)
        main.setGeometry(0, 0, 570, 300)
        self.setCentralWidget(main)

        innerbox = QLabel(main)
        innerbox.setGeometry(40, 30, 490, 140)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(490, 140, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #7EC0DD;")

        confirmation_text = QLabel("Are you sure you want\n"
                                   "to log out?", innerbox)
        confirmation_text.setGeometry(46, 16, 400, 100)
        confirmation_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        confirmation_text.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 32px;
                font-weight: bold;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)

        self.confirm_button = QPushButton("Confirm", main)
        self.confirm_button.setGeometry(70, 210, 200, 40)
        self.confirm_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: white;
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
        self.confirm_button.clicked.connect(self.handle_confirm)  # connect confirm

        self.cancel_button = QPushButton("Cancel", main)
        self.cancel_button.setGeometry(300, 210, 200, 40)
        self.cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #715F7F;
                color: white;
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
        self.cancel_button.clicked.connect(self.close)

    def handle_confirm(self):
        if self.on_confirm:
            self.on_confirm()
        self.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Election_Selection()
    window.show()
    sys.exit(app.exec())