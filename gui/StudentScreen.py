from matplotlib import pyplot as plt

from Redirect import Candidate_Details
from database import queries
from Modals import Confirmation_Logout

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QStackedWidget,
    QMessageBox, QGraphicsBlurEffect, QVBoxLayout
)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, pyqtSignal, QTimer
import sys

class Result_Screen(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        innerbox = QLabel(center_panel)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        innerbox.setPixmap(pixmap_bg.scaled(1500, 800, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        innerbox.setGeometry(200, 60, 1500, 800)
        innerbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        innerbox.setStyleSheet("border: 2px solid #7EC0DD;")


        election_label = QLabel("Election Results", innerbox)
        election_label.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                border: none;
                font: Infer;
                font-size: 50px;
                font-weight: 700;
                background: transparent;
            }
        """)
        election_label.setGeometry(580, 60, 370, 50)

        content_box = QLabel(innerbox)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        content_box.setPixmap(pixmap_bg.scaled(1200, 570, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        content_box.setGeometry(160, 130, 1200, 570)
        content_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_box.setStyleSheet("border: 2px solid #7EC0DD;")

        self.winners_button = QPushButton("Winners Result", innerbox)
        self.winners_button.setGeometry(360, 720, 300, 40)
        self.winners_button.setStyleSheet("""
            QPushButton {   
                background-color: #417485;
                border: 2px solid #00DEE5;
                color: white;
                font-weight: bold;
                font-size: 18px;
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

        self.overall_button = QPushButton("Overall Result", innerbox)
        self.overall_button.setGeometry(860, 720, 300, 40)
        self.overall_button.setStyleSheet("""
            QPushButton {
                background-color: #150029;
                border: 2px solid #00DEE5;
                color: white;
                font-weight: bold;
                font-size: 18px;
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

# for votex_candidates positioning
# P.R.O - Public Relation Officer
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QFrame, QGraphicsOpacityEffect
from PyQt6.QtCore import Qt, pyqtSignal, QPropertyAnimation
from PyQt6.QtGui import QPixmap
from database import queries

POSITION_MAP = {
    "100001": "President",
    "100002": "Vice President",
    "100003": "Secretary",
    "100004": "Treasurer",
    "100005": "Auditor",
    "100006": "P.R.O",
    "100007": "Business Manager",
    "100008": "Representative"
}

DB_TO_BUTTON = {
    "Public Relations Officer": "P.R.O",
    "Representative": "Representative 1"
}

class VoteX_Candidates(QWidget):
    def __init__(self, studentID):
        super().__init__()
        self.studentID = studentID

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23;")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.active_style = """
            QPushButton {
                background-color: #00DEE5;
                border: 2px solid #00DEE5;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
            QPushButton:hover { background-color: #1B0035; }
            QPushButton:pressed { background-color: #417485; }
        """
        self.inactive_style = """
            QPushButton {
                background-color: #150029;
                border: 2px solid #00DEE5;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
            QPushButton:hover { background-color: #1B0035; }
            QPushButton:pressed { background-color: #417485; }
        """

        self.positions = {}
        self.candidate_frames = []
        self.animations = []

        self.bg_pixmap = QPixmap("icons/votex_bg.png")
        if self.bg_pixmap.isNull():
            print("Warning: votex_bg.png not found!")

        from Redirect import Candidate_Details
        self.details_page = Candidate_Details()
        self.details_page.hide()

        self.Content()
        self.load_candidates_from_db(initial=True)

    def cast_vote(self, candidate):
        student_id = self.studentID
        candidate_id = candidate["candidateID"]

        print("Casting vote for:", student_id, candidate_id)

        # positions of the candidates
        position_name = None
        for pos, candidates in self.positions.items():
            if any(c["candidateID"] == candidate_id for c in candidates):
                position_name = pos
                break

        if not position_name:
            print("Error: position not found for candidate")
            return

        try:
            boto_id = queries.insert_boto(student_id, candidate_id)
            print("Boto inserted, ID:", boto_id)
            queries.insert_votetransaction(student_id, boto_id)
            print("Vote transaction inserted")

            for frame_data in self.candidate_frames:
                candidate_name = frame_data["name"].text()
                if any(c["name"] == candidate_name for c in self.positions[position_name]):
                    frame_data["vote"].setEnabled(False)
                    frame_data["vote"].setStyleSheet(self.inactive_style)

        except Exception as e:
            print("Error in database operation:", e)
            msg = QMessageBox()
            msg.setWindowTitle("Vote Failed")
            msg.setText(f"Database error: {e}")
            msg.setIcon(QMessageBox.Icon.Critical)
            msg.exec()
            return

        msg = QMessageBox()
        msg.setWindowTitle("Vote Successful")
        msg.setText(f"You voted for {candidate['name']} ({position_name})")
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)

        center_panel = QLabel(main)
        if not self.bg_pixmap.isNull():
            center_panel.setPixmap(self.bg_pixmap.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # buttons
        self.position_buttons = {}
        x = 60
        for pid, pos_name in POSITION_MAP.items():
            btn = QPushButton(pos_name, center_panel)
            btn.setGeometry(x, 50, 180, 50)
            btn.setStyleSheet(self.inactive_style)
            btn.clicked.connect(lambda checked, p=pos_name: self.change_position(p))
            self.position_buttons[pos_name] = btn
            x += 230

    def load_candidates_from_db(self, initial=False):
        self.positions = {}
        candidates = queries.get_all_candidates()

        if not candidates:
            print("No candidates returned from DB!")
            return

        for c in candidates:
            if len(c) < 4:
                print("Invalid candidate row:", c)
                continue

            candidate_id = c[0]
            full_name = c[1]
            position_name = c[2].strip()
            partylist_name = c[3]
            description = c[4] if len(c) > 4 else ""
            platforms = c[5] if len(c) > 5 else ""
            course_name = c[6] if len(c) > 6 else ""
            year_level = c[7] if len(c) > 7 else ""
            photo_path = c[8] if len(c) > 8 else ""

            if position_name not in self.positions:
                self.positions[position_name] = []

            self.positions[position_name].append({
                "candidateID": candidate_id,
                "name": full_name,
                "partylist": partylist_name,
                "description": description,
                "platforms": platforms,
                "course": course_name,
                "year": year_level,
                "photo_path": photo_path
            })

        print("✅ Loaded positions:", {k: [c['name'] for c in v] for k, v in self.positions.items()})

        # auto-select first position on initial load
        if initial:
            first_position = list(self.positions.keys())[0] if self.positions else None
            if first_position:
                first_button = DB_TO_BUTTON.get(first_position, first_position)
                self.change_position(first_button)

    def change_position(self, position):
        # displays candidates under the selected position
        db_position = None
        for db_pos, button_name in DB_TO_BUTTON.items():
            if button_name == position:
                db_position = db_pos
                break
        if db_position is None:
            db_position = position

        for btn_name, btn in self.position_buttons.items():
            btn.setStyleSheet(self.active_style if btn_name == position else self.inactive_style)

        candidates = self.positions.get(db_position, [])

        # remove all existing frames before showing new ones
        for frame_data in self.candidate_frames:
            frame_data["frame"].hide()
        self.candidate_frames.clear()
        self.animations.clear()

        # create new frames for each candidate
        for i, candidate in enumerate(candidates):
            frame = QFrame(self)
            frame.setGeometry(373 + i * 773, 230, 400, 500)
            frame.setStyleSheet("border: 2px solid #00DEE5; background-color: #150029;")

            # profile picture
            photo = QLabel(frame)
            photo.setGeometry(50, 40, 300, 220)
            photo.setAlignment(Qt.AlignmentFlag.AlignCenter)
            photo.setStyleSheet("border: 2px solid #00DEE5; background-color: white;")

            # load image
            pixmap = QPixmap(candidate["photo_path"])
            if not pixmap.isNull():
                scaled = pixmap.scaled(photo.size(), Qt.AspectRatioMode.KeepAspectRatioByExpanding,Qt.TransformationMode.SmoothTransformation)
                rect = scaled.rect()
                x = (rect.width() - photo.width()) // 2
                y = (rect.height() - photo.height()) // 2
                cropped = scaled.copy(x, y, photo.width(), photo.height())
                photo.setPixmap(cropped)
            else:
                photo.setPixmap(QPixmap("icons/default_profile.png").scaled(photo.size(),Qt.AspectRatioMode.KeepAspectRatioByExpanding,Qt.TransformationMode.SmoothTransformation))

            name = QLabel(frame)
            name.setGeometry(50, 300, 300, 40)
            name.setAlignment(Qt.AlignmentFlag.AlignCenter)
            name.setStyleSheet("color: white; font-weight: bold; font-size: 20px;")
            name.setText(candidate["name"])

            info = QLabel(frame)
            info.setGeometry(50, 350, 300, 60)
            info.setAlignment(Qt.AlignmentFlag.AlignCenter)
            info.setStyleSheet("color: white; font-size: 16px;")
            info.setText(candidate["partylist"])

            vote_btn = QPushButton("Vote", frame)
            vote_btn.setGeometry(50, 430, 140, 50)
            vote_btn.setStyleSheet(self.inactive_style)
            vote_btn.clicked.connect(lambda checked, c=candidate: self.cast_vote(c))

            details_btn = QPushButton("View Details", frame)
            details_btn.setGeometry(210, 430, 140, 50)
            details_btn.setStyleSheet(self.inactive_style)

            opacity = QGraphicsOpacityEffect()
            frame.setGraphicsEffect(opacity)
            opacity.setOpacity(0)

            anim = QPropertyAnimation(opacity, b"opacity")
            anim.setDuration(300)
            anim.setStartValue(0)
            anim.setEndValue(1)
            anim.start()
            self.animations.append(anim)

            details_btn.clicked.connect(lambda checked, c=candidate.copy(): self.show_details_screen(c))

            self.candidate_frames.append({
                "frame": frame,
                "photo": photo,
                "name": name,
                "info": info,
                "vote": vote_btn,
                "details": details_btn,
                "opacity": opacity
            })

            frame.show()

    def show_details_screen(self, candidate_data):
        self.details_page.load_candidate(candidate_data)
        self.details_page.show()

    def refresh_candidates(self):
        print("Refreshing candidates list...")
        for frame_data in self.candidate_frames:
            frame_data["frame"].hide()
        self.candidate_frames.clear()
        self.animations.clear()

        self.load_candidates_from_db(initial=False)

        current_position = None
        for btn_name, btn in self.position_buttons.items():
            if btn.styleSheet() == self.active_style:
                current_position = btn_name
                break

        if current_position:
            self.change_position(current_position)
        else:
            if self.positions:
                first_position = list(self.positions.keys())[0]
                button_name = DB_TO_BUTTON.get(first_position, first_position)
                self.change_position(button_name)


class VoteX_StudentDash(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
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

        self.name_label = QLabel("Name", center_panel)
        self.name_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)
        self.name_label.setGeometry(120, 30, 730, 80)

        self.email_label = QLabel("email", center_panel)
        self.email_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 30px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.email_label.setGeometry(120, 110, 600, 40)

        self.id_number_label = QLabel("555083", center_panel)
        self.id_number_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 30px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.id_number_label.setGeometry(120, 160, 200, 30)

        self.course_label = QLabel("Course", center_panel)
        self.course_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 30px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.course_label.setGeometry(120, 230, 600, 40)

        self.college_year_label = QLabel("College Year", center_panel)
        self.college_year_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 30px;
                font-weight: 400;
                color: white;
                background-color: transparent;
                border: none;
            }
        """)
        self.college_year_label.setGeometry(120, 270, 200, 40)

        line = QFrame(center_panel)
        line.setGeometry(160, 330, 1600, 2)
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        line.setStyleSheet("background-color: #00DEE5; border: none;")

        election_status = QFrame(center_panel)
        election_status.setGeometry(160, 390, 400, 200)
        election_status.setStyleSheet("""
           QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        status_label = QLabel("Ongoing", election_status)
        status_label.setGeometry(100, 60, 250, 70)
        status_label.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 50px;
                font-weight: 900;
                background: transparent;
            }
        """)

        status = QLabel("Election status", election_status)
        status.setGeometry(20, 20, 200, 40)
        status.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        voting_status = QFrame(center_panel)
        voting_status.setGeometry(600, 390, 400, 200)
        voting_status.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.voting_status_label = QLabel()
        self.voting_status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.voting_status_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 40px;
                font-weight: 900;
                color: #00DEE5;
                background-color: transparent;
            }
        """)

        self.voting_status_layout = QVBoxLayout(voting_status)
        self.voting_status_layout.setContentsMargins(0, 0, 0, 0)
        self.voting_status_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.voting_status_layout.addWidget(self.voting_status_label)

        vote_stats = QLabel("Voting status", voting_status)
        vote_stats.setGeometry(20, 20, 200, 40)
        vote_stats.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        reports_sent = QFrame(center_panel)
        reports_sent.setGeometry(160, 630, 400, 200)
        reports_sent.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        report_count = QLabel("0", reports_sent)
        report_count.setGeometry(190, 60, 100, 70)
        report_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 50px;
                font-weight: 900;
                background: transparent;
            }
        """)

        report_stats = QLabel("Reports sent", reports_sent)
        report_stats.setGeometry(20, 20, 200, 40)
        report_stats.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.progress_circle = QFrame(center_panel)
        self.progress_circle.setGeometry(1260, 390, 500, 450)
        self.progress_circle.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        contact_support = QPushButton("Contact Support", center_panel)
        contact_support.setGeometry(1700, 890, 120, 20)
        contact_support.setStyleSheet("""
            QPushButton {
                font: Infer;
                font-size: 16px;
                font-weight: 400;
                color: #F6CEFC;
                background-color: transparent;
                border: none;
            }
        """)
        contact_support.clicked.connect(self.open_contact_support)

    def draw_progress_circle(self):
        if not hasattr(self, 'student_id'):
            return

        student_id = self.student_id

        # total number of positions
        total_positions = queries.get_position_count()
        if total_positions is None or total_positions == 0:
            total_positions = 1

        # count how many positions the student has already voted for
        voted_count = queries.get_student_voted_positions_count(student_id)
        voted_count = voted_count or 0
        fig, ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(aspect="equal"))
        ax.clear()

        sizes = [voted_count, total_positions - voted_count]
        colors = ["#00DEE5", "#E0E0E0"]
        wedges, _ = ax.pie(sizes, startangle=90, colors=colors, wedgeprops=dict(width=0.3))

        ax.text(0, 0, f"{voted_count}/{total_positions}", ha="center", va="center",
                fontsize=24, fontweight="bold", color="#333333")

        ax.set_axis_off()

        if hasattr(self, 'progress_canvas'):
            self.progress_circle.layout().removeWidget(self.progress_canvas)
            self.progress_canvas.setParent(None)

        self.progress_canvas = FigureCanvas(fig)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        label = QLabel("Voting Progress")
        label.setStyleSheet("""
               QLabel {
                   font: Infer;
                   font-size: 20px;
                   font-weight: bold;
                   color: white;
                   background-color: transparent;
               }
           """)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.progress_circle.setLayout(layout)
        layout.addWidget(label)
        layout.addWidget(self.progress_canvas)

        self.progress_canvas.draw()

    def update_student_info(self, student_info):
        self.student_id = student_info['id_number']

        self.name_label.setText(student_info['name'])
        self.email_label.setText(student_info['email'])
        self.id_number_label.setText(student_info['id_number'])
        self.course_label.setText(student_info['course'])
        self.college_year_label.setText(student_info['year'])

        self.update_voting_status()
        self.draw_progress_circle()

    def open_contact_support(self):
        try:
            from Modals import Contact_Support
            support_window = Contact_Support()
            support_window.show()
        except Exception as e:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Error", f"Failed to open Contact Support: {e}")
            print("Contact Support error:", e)

    # voting status, completed or pending
    def update_voting_status(self):
        if not hasattr(self, 'student_id'):
            return

        student_id = self.student_id

        total_positions = queries.get_position_count() or 0
        voted_count = queries.get_student_voted_positions_count(student_id) or 0

        if voted_count >= total_positions:
            status_text = "Completed"
        else:
            status_text = "Pending"

        self.voting_status_label.setText(status_text)


class Main(QMainWindow):
    def __init__(self, student_data):
        super().__init__()
        self.student_data = student_data

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)
        main.setContentsMargins(0, 0, 0, 0)
        self.setCentralWidget(main)

        nav_panel = QFrame(main)
        nav_panel.setStyleSheet("""
            QFrame {
                background-color: #150029;
                }
            """)
        nav_panel.setGeometry(0, 0, 1920, 150)

        VoteX_Icon = QLabel(nav_panel)
        VoteX_Icon.setStyleSheet("border: none;")
        pixmap = QPixmap("icons/cyan_logo.png")
        VoteX_Icon.setPixmap(
            pixmap.scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        VoteX_Icon.setGeometry(10, 10, 120, 120)

        votex = QLabel("VoteX", nav_panel)
        votex.setStyleSheet("QLabel { color: #00DEE5; border: none; }")
        votex.setGeometry(150, 26, 200, 80)
        font = QFont("Infer")
        font.setPointSize(40)
        font.setWeight(QFont.Weight.Black)
        votex.setFont(font)

        self.dashboard_button = QPushButton("Dashboard", nav_panel)
        self.dashboard_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.dashboard_button.setGeometry(1000, 40, 180, 60)

        self.candidates_button = QPushButton("Candidates", nav_panel)
        self.candidates_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.candidates_button.setGeometry(1200, 40, 180, 60)

        self.results_button = QPushButton("Results", nav_panel)
        self.results_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.results_button.setGeometry(1400, 40, 180, 60)

        self.logout_button = QPushButton("Log out", nav_panel)
        self.logout_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.logout_button.setGeometry(1700, 40, 180, 60)
        self.logout_button.clicked.connect(self.confirm_logout)

        buttons = [self.dashboard_button, self.candidates_button, self.results_button, self.logout_button]
        for button in buttons:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#54C0C4"))
            shadow.setOffset(0, 0)
            button.setGraphicsEffect(shadow)

        center_panel = QFrame(main)
        center_panel.setStyleSheet("""
            QFrame {
                background-color: #200F23;}
            """)
        center_panel.setGeometry(0, 150, 1920, 930)

        self.nav_line = QFrame(nav_panel)
        self.nav_line.setGeometry(1002, 100, 180, 2)
        self.nav_line.setStyleSheet("""
            QFrame {
                background-color: #00DEE5;
                border: none;
                }
            """)

        self.stack = QStackedWidget(center_panel)
        self.stack.setGeometry(0, 0, 1920, 930)

        self.student_dashboard = VoteX_StudentDash()
        self.student_dashboard.update_student_info(self.student_data)

        self.results_page = Result_Screen()
        self.candidate_page = VoteX_Candidates(self.student_data["id_number"])

        self.stack.addWidget(self.student_dashboard)
        self.stack.addWidget(self.candidate_page)
        self.stack.addWidget(self.results_page)

        self.stack.setCurrentWidget(self.student_dashboard)

        self.dashboard_button.clicked.connect(lambda: self.switch_page(self.dashboard_button, self.student_dashboard, 1002))
        self.candidates_button.clicked.connect(lambda: self.switch_page(self.candidates_button, self.candidate_page, 1202))
        self.results_button.clicked.connect(lambda: self.switch_page(self.results_button, self.results_page, 1402))

    def switch_page(self, button, widget, x_position):
        self.stack.setCurrentWidget(widget)
        self.animate_line_to(x_position)

    def animate_line_to(self, target_x):
        animation = QPropertyAnimation(self.nav_line, b"geometry")
        animation.setDuration(100)
        animation.setStartValue(self.nav_line.geometry())
        animation.setEndValue(QRect(target_x, 100, 180, 2))
        animation.start()
        self.animation = animation

    def confirm_logout(self):
        # blur overlay
        self.blur_overlay = QWidget(self)
        self.blur_overlay.setGeometry(self.rect())
        self.blur_overlay.setStyleSheet("background-color: rgba(0, 0, 0, 150);")
        blur_effect = QGraphicsBlurEffect()
        blur_effect.setBlurRadius(100)
        self.blur_overlay.setGraphicsEffect(blur_effect)
        self.blur_overlay.show()

        # show modal with confirm callback
        def on_confirm():
            self.blur_overlay.deleteLater()
            self.close()
            from WelcomeScreen import VoteX_Welcome
            self.welcome = VoteX_Welcome()
            self.welcome.show()

        self.logout_modal = Confirmation_Logout(on_confirm=on_confirm)
        self.logout_modal.show()

        # clean up blur on cancel (when modal is closed)
        original_close_event = self.logout_modal.closeEvent

        def handle_close(event):
            self.blur_overlay.deleteLater()
            if original_close_event:
                original_close_event(event)

        self.logout_modal.closeEvent = handle_close


if __name__ == "__main__":
    app = QApplication(sys.argv)
    dummy_student = {
        "name": "Ressa Porio",
        "email": "r.poriot@example.com",
        "id_number": "555083",
        "course": "BS in Information Technology",
        "year": "4th Year"
    }

    # window = Main(dummy_student)
    window = VoteX_StudentDash()
    window.show()
    sys.exit(app.exec())