import os
import shutil
from database import queries
from PyQt6.QtWidgets import (
    QApplication, QDialog, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QStackedWidget,
    QVBoxLayout, QFileDialog, QLineEdit, QRadioButton,
    QTextEdit
)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, pyqtSignal
import sys

class Add_Candidate(QDialog):
    candidate_added = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setGeometry(0, 0, 1920, 930)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.photo_path = None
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

        self.student_id_input = QLineEdit(center_panel)
        self.student_id_input.setPlaceholderText("Student ID")
        self.student_id_input.setGeometry(50, 60, 350, 40)
        self.student_id_input.setStyleSheet("""
            QLineEdit {
                background-color: #090014;
                border: 2px solid #00DEE5;
                color: #F6F6F6;
                font-size: 18px;
            }     
        """)

        self.position_id_input = QLineEdit(center_panel)
        self.position_id_input.setPlaceholderText("Position ID")
        self.position_id_input.setGeometry(490, 60, 350, 40)
        self.position_id_input.setStyleSheet("""
            QLineEdit {
                background-color: #090014;
                border: 2px solid #00DEE5;
                color: #F6F6F6;
                font-size: 18px;
            }     
        """)

        self.partylist_id_input = QLineEdit(center_panel)
        self.partylist_id_input.setPlaceholderText("Partylist ID")
        self.partylist_id_input.setGeometry(920, 60, 350, 40)
        self.partylist_id_input.setStyleSheet("""
            QLineEdit {
                background-color: #090014;
                border: 2px solid #00DEE5;
                color: #F6F6F6;
                font-size: 18px;
            }     
        """)

        line_separator = QFrame(center_panel)
        line_separator.setGeometry(36, 150, 1250, 1)
        line_separator.setFrameShape(QFrame.Shape.HLine)
        line_separator.setFrameShadow(QFrame.Shadow.Sunken)
        line_separator.setStyleSheet("background-color: #00DEE5; border: none;")

        self.description_input = QTextEdit(center_panel)
        self.description_input.setPlaceholderText("Candidate Description")
        self.description_input.setGeometry(50, 200, 600, 500)
        self.description_input.setStyleSheet("""
            QTextEdit {
                background-color: #090014;
                border: 2px solid #00DEE5;
                color: #F6F6F6;
                font-size: 18px;
            }     
        """)

        self.platforms_input = QTextEdit(center_panel)
        self.platforms_input.setPlaceholderText("Candidate Platforms")
        self.platforms_input.setGeometry(670, 200, 600, 500)
        self.platforms_input.setStyleSheet("""
            QTextEdit {
                background-color: #090014;
                border: 2px solid #00DEE5;
                color: #F6F6F6;
                font-size: 18px;
            }     
        """)

        self.profile_pic = QLabel(center_panel)
        self.profile_pic.setGeometry(1430, 120, 400, 350)
        self.profile_pic.setStyleSheet("""
            QLabel {
                border: 2px solid #00DEE5; 
                background: white; 
            }
        """)
        self.profile_pic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        default_pixmap = QPixmap("icons/default_profile.png")
        self.profile_pic.setPixmap(
            default_pixmap.scaled(
                400, 400,
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )
        )

        upload_button = QPushButton("Upload Photo", center_panel)
        upload_button.setGeometry(1470, 490, 300, 30)
        upload_button.setStyleSheet("""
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
        upload_button.clicked.connect(self.upload_photo)

        votext = QLabel("VoteX", center_panel)
        votext.setGeometry(1330, 680, 400, 100)
        votext.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 70px;
                font-weight: 900;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        student_council_text = QLabel("Student Council Election", center_panel)
        student_council_text.setGeometry(1390, 750, 750, 100)
        student_council_text.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 46px;
                font-weight: 500;
                color: #F6CEFC;
                border: none;
                background: transparent;
            }
        """)

        self.add_button = QPushButton("Add Candidate", center_panel)
        self.add_button.setGeometry(480, 750, 350, 40)
        self.add_button.setStyleSheet("""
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
        self.add_button.clicked.connect(self.handle_add_candidate)

        cancel_button = QPushButton("Cancel", center_panel)
        cancel_button.setGeometry(506, 820, 300, 30)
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

    def upload_photo(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Profile Photo", "", "Image Files (*.png *.jpg *.jpeg)")

        if file_path:
            student_id = self.student_id_input.text().strip()
            if not student_id:
                print("Please enter Student ID before uploading photo.")
                return

            save_dir = "profile_photos"
            os.makedirs(save_dir, exist_ok=True)

            file_ext = os.path.splitext(file_path)[1]
            new_filename = f"{student_id}{file_ext}"
            new_file_path = os.path.join(save_dir, new_filename)

            shutil.copy(file_path, new_file_path)

            # save path to use later
            self.photo_path = new_file_path

            pixmap = QPixmap(new_file_path)
            scaled_pixmap = pixmap.scaled(
                400, 400,
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )
            self.profile_pic.setPixmap(scaled_pixmap)
            self.profile_pic.setAlignment(Qt.AlignmentFlag.AlignCenter)

            print(f"Profile photo saved and displayed: {new_file_path}")

    def handle_add_candidate(self):
        student_id = self.student_id_input.text().strip()
        position_id = self.position_id_input.text().strip()
        partylist_id = self.partylist_id_input.text().strip()
        description = self.description_input.toPlainText().strip()
        platforms = self.platforms_input.toPlainText().strip()

        if not student_id or not position_id or not partylist_id:
            print("Fill all required fields.")
            return

        success = queries.add_candidate(student_id, position_id, partylist_id, description, platforms, self.photo_path)
        print("Add candidate success:", success)

        if success:
            all_candidates = queries.get_all_candidates()
            if all_candidates:
                c = max(all_candidates, key=lambda x: x[0])
                print("Signal emitted for:", c)

                candidate_info = {
                    "candidateID": c[0],
                    "name": c[1],
                    "position": c[2],
                    "partylist": c[3],
                    "description": c[4],
                    "platforms": c[5],
                    "photo_path": c[8] if len(c) > 8 else self.photo_path
                }

                self.candidate_added.emit(candidate_info)
                self.accept()

            # Clear form
            self.student_id_input.clear()
            self.position_id_input.clear()
            self.partylist_id_input.clear()
            self.description_input.clear()
            self.platforms_input.clear()
            self.profile_pic.setPixmap(QPixmap("icons/default_profile.png").scaled(400, 400))
            self.photo_path = None
        else:
            print("Failed to add candidate. Check console for details.")



class Candidate_Details(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 150, 1920, 930)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def load_candidate(self, candidate):
        self.name.setText(candidate.get("name", ""))
        self.course.setText(candidate.get("course", ""))
        self.year.setText(candidate.get("year", ""))
        self.partylist.setText(candidate.get("partylist", ""))
        self.description_details.setText(candidate.get("description", ""))
        self.platform_details.setText(candidate.get("platforms", ""))

        # load profile picture
        photo_path = candidate.get("photo_path", "icons/default_profile.png")
        pixmap = QPixmap(photo_path)
        if pixmap.isNull():
            pixmap = QPixmap("icons/default_profile.png")
        self.profile_pic.setPixmap(pixmap.scaled(370, 320, Qt.AspectRatioMode.KeepAspectRatioByExpanding))

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 930)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        if pixmap_bg.isNull():
            print("Warning: votex_bg.png not found!")
        else:
            center_panel.setPixmap(pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        profile_box = QLabel(center_panel)
        profile_box.setGeometry(80, 60, 460, 800)
        profile_pixmap = QPixmap("icons/votex_bg.png")
        if profile_pixmap.isNull():
            print("Warning: votex_bg.png not found!")
        else:
            profile_box.setPixmap(profile_pixmap.scaled(1200, 800, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        profile_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        profile_box.setStyleSheet("border: 2px solid #00DEE5")

        profile_layout = QVBoxLayout(profile_box)
        profile_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        profile_layout.setContentsMargins(20, 40, 20, 20)
        profile_layout.setSpacing(20)

        self.profile_pic = QLabel()
        self.profile_pic.setFixedSize(370, 320)
        self.profile_pic.setStyleSheet("""
            QLabel {
                border: 2px solid #00DEE5; 
                background: white; 
            }
        """)
        self.profile_pic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.name = QLabel("Damian Duncan")
        self.name.setStyleSheet("""
            QLabel {
                font-size: 40px;
                font-weight: bold;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.course = QLabel("BS in Information Technology")
        self.course.setStyleSheet("""
            QLabel {
                font-size: 26px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.course.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.year = QLabel("2nd Year")
        self.year.setStyleSheet("""
            QLabel {
                font-size: 26px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.year.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.partylist = QLabel("Laban Partylist")
        self.partylist.setStyleSheet("""
            QLabel {
                font-size: 26px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.partylist.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.back_button = QPushButton("Back")
        self.back_button.setFixedSize(320, 40)
        self.back_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #00DEE5;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
            QPushButton:hover { background-color: #1B0035;}
            QPushButton:pressed { background-color: #417485;}
        """)
        self.back_button.clicked.connect(self.hide)

        profile_layout.addWidget(self.profile_pic)
        profile_layout.addWidget(self.name)
        profile_layout.addWidget(self.course)
        profile_layout.addWidget(self.year)
        profile_layout.addWidget(self.partylist)
        profile_layout.addStretch()
        profile_layout.addWidget(self.back_button, alignment=Qt.AlignmentFlag.AlignCenter)

        deets = QLabel(center_panel)
        deets.setGeometry(640, 60, 1200, 800)
        pixmap_bg2 = QPixmap("icons/votex_bg.png")
        if pixmap_bg2.isNull():
            print("Warning: votex_bg.png not found!")
        else:
            deets.setPixmap(pixmap_bg2.scaled(1200, 800, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        deets.setAlignment(Qt.AlignmentFlag.AlignCenter)
        deets.setStyleSheet("border: 2px solid #00DEE5")

        self.description = QLabel("Description", deets)
        self.description.setGeometry(30, 30, 300, 50)
        self.description.setStyleSheet("""
            QLabel {
                font-size: 40px;
                font-weight: bold;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)

        upper_line = QFrame(deets)
        upper_line.setGeometry(30, 100, 1140, 2)
        upper_line.setFrameShape(QFrame.Shape.HLine)
        upper_line.setFrameShadow(QFrame.Shadow.Sunken)
        upper_line.setStyleSheet("background-color: #00DEE5; border: none;")

        self.description_details = QLabel("blablala", deets)
        self.description_details.setGeometry(50, 110, 1000, 100)
        self.description_details.setStyleSheet("""
            QLabel {
                font-size: 30px;
                font-weight: 600;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)

        self.platform = QLabel("Platforms", deets)
        self.platform.setGeometry(30, 410, 300, 50)
        self.platform.setStyleSheet("""
            QLabel {
                font-size: 40px;
                font-weight: bold;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)

        lower_line = QFrame(deets)
        lower_line.setGeometry(30, 480, 1140, 2)
        lower_line.setFrameShape(QFrame.Shape.HLine)
        lower_line.setFrameShadow(QFrame.Shadow.Sunken)
        lower_line.setStyleSheet("background-color: #00DEE5; border: none;")

        self.platform_details = QLabel("blabla", deets)
        self.platform_details.setGeometry(50, 490, 1000, 100)
        self.platform_details.setStyleSheet("""
            QLabel {
                font-size: 30px;
                font-weight: 600;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Candidate_Details()
    window.show()
    sys.exit(app.exec())
