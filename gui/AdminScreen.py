from Modals import Confirmation_Logout
from database import queries
from Redirect import Add_Candidate
from StudentScreen import VoteX_Candidates

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel, QTableWidgetItem,
    QWidget, QFrame, QGraphicsDropShadowEffect, QStackedWidget, QVBoxLayout,
    QGraphicsBlurEffect, QCheckBox, QLineEdit, QTableWidget, QHeaderView,
    QMessageBox
)
from PyQt6.QtGui import QFont, QPixmap, QColor
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, pyqtSignal, QTimer
import sys

class Admin_Results(QWidget):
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

        overview = QLabel("Voting Activity", main)
        overview.setGeometry(740, 20, 460, 80)
        overview.setStyleSheet("""
            QLabel { 
                font: Infer;
                color: #00DEE5; 
                font-size: 60px;
                font-weight: 900;
                background-color: transparent;
                border: none;
            }
        """)

        publish_button = QPushButton("Publish Results", center_panel)
        publish_button.setGeometry(100, 110, 300, 50)
        publish_button.setStyleSheet("""
            QPushButton {   
                background-color: #1B0035; 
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

        activity_box = QLabel(center_panel)
        activity_box.setGeometry(80, 170, 1180, 700)
        AB_pixmap = QPixmap("icons/votex_bg.png")
        activity_box.setPixmap(AB_pixmap.scaled(1100, 600, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        activity_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        activity_box.setStyleSheet("border: 2px solid #00DEE5")

        self.table = QTableWidget(activity_box)
        self.table.setGeometry(0, 0, 1180, 700)
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Candidate ID", "Candidate Name", "Position", "Vote Count"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setDefaultSectionSize(260)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #150029;
                color: white;
                font-size: 18px;
                border: 1px solid #00DEE5;
            }
            QHeaderView::section {
                background-color: #200F23;
                color: #00DEE5;
                font-weight: bold;
                font-size: 20px;
            }
            QTableWidget::item:selected {
                background-color: #417485; 
                color: white;               
            }
            QTableWidget QLineEdit {
                background-color: #417485;
                color: white;
                selection-background-color: #00DEE5;
                selection-color: black;
            }
        """)

        self.timer = QTimer()
        self.timer.start(10000)

        candidates_stat = QFrame(center_panel)
        candidates_stat.setGeometry(1400, 220, 400, 170)
        candidates_stat.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.candidates_label = QLabel("Total Candidates", candidates_stat)
        self.candidates_label.setGeometry(130, 120, 300, 40)
        self.candidates_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.candidates_count = QLabel("0", candidates_stat)
        self.candidates_count.setGeometry(170, 40, 300, 70)
        self.candidates_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)
        self.update_candidate_count()
        self.timer.timeout.connect(self.update_candidate_count)


        students_participation = QFrame(center_panel)
        students_participation.setGeometry(1400, 430, 400, 170)
        students_participation.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.participation_label = QLabel("Participation Rate", students_participation)
        self.participation_label.setGeometry(120, 120, 300, 40)
        self.participation_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.participation_percent = QLabel("0%", students_participation)
        self.participation_percent.setGeometry(120, 40, 300, 70)
        self.participation_percent.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)
        # self.update_participation_rate()
        self.timer.timeout.connect(self.update_participation_rate)

        total_votes = QFrame(center_panel)
        total_votes.setGeometry(1400, 650, 400, 170)
        total_votes.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.votes_label = QLabel("Total Votes Casted", total_votes)
        self.votes_label.setGeometry(120, 120, 300, 40)
        self.votes_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.votes_count = QLabel("0", total_votes)
        self.votes_count.setGeometry(160, 40, 300, 70)
        self.votes_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)
        self.update_total_votes()
        self.timer.timeout.connect(self.update_total_votes)

        student_votes = [
            ("2024-09-8", "Katuski Bakugo", "k.bakugo.233223@umindanao.edu.ph", "Reported"),
            ("2024-09-8", "Yaoyorozu Momo", "200399", "Voted"),
            ("2024-09-8", "Monkey D. Luffy", "123322", "Voted"),
            ("2024-09-8", "Kyojuro Rengoku", "112364", "Questioned"),
            ("2024-09-7", "Light Yagami", "l.yagami.231123@umindanao.edu.ph", "Requested"),
            ("2024-09-7", "Ochako Uraraka", "o.uraraka.266543@umindanao.edu.ph", "Voted"),
            ("2024-09-6", "998855", "Voted"),
            ("2024-09-6", "Mikasa Ackerman", "m.ackerman.664544@uminanao.edu.ph", "Requested"),
            ("2024-09-5", "Annie Leonheart", "665522", "Questioned"),
        ]

        frames = [candidates_stat, students_participation, total_votes]

        for f in frames:
            shadow_effect = QGraphicsDropShadowEffect()
            shadow_effect.setBlurRadius(100)
            shadow_effect.setColor(QColor("00DEE5"))
            shadow_effect.setOffset(5, 5)
            f.setGraphicsEffect(shadow_effect)

        self.load_vote_data()


    def load_vote_data(self):
        results = queries.get_vote_overview()
        self.table.setRowCount(len(results))

        for row_index, row_data in enumerate(results):
            candidateID, fullName, positionName, voteCount = row_data
            self.table.setItem(row_index, 0, QTableWidgetItem(str(candidateID)))
            self.table.setItem(row_index, 1, QTableWidgetItem(fullName))
            self.table.setItem(row_index, 2, QTableWidgetItem(positionName))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(voteCount)))

        # fetchng data from the database
    def update_candidate_count(self):
        from database import queries
        count = queries.get_candidate_count()
        self.candidates_count.setText(str(count))

    def update_participation_rate(self):
        from database import queries
        percent = queries.get_student_participation()
        self.participation_percent.setText(f"{percent}%")

        if percent < 25:
            color = "#FF4C4C"
        elif percent < 75:
            color = "#FFA500"
        else:
            color = "#00DEE5"
        self.participation_percent.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }}
        """)

    def update_total_votes(self):
        from database import queries
        total = queries.get_total_votes()
        self.votes_count.setText(str(total))

class Admin_Controls(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23;")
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

        allowed_domains = QLabel(center_panel)
        allowed_domains.setGeometry(360, 60, 1200, 150)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        allowed_domains.setPixmap(pixmap_bg.scaled(1200, 150, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        allowed_domains.setAlignment(Qt.AlignmentFlag.AlignCenter)
        allowed_domains.setStyleSheet("border: 2px solid #00DEE5;")

        student_email = QCheckBox("Student Emails", allowed_domains)
        student_email.setGeometry(40, 20, 300, 40)
        student_email.setStyleSheet("""
            QCheckBox {
                font: Infer;
                font-size: 20px;
                color: white;
                spacing: 10px;
                min-width: 30px;
                min-height: 30px;
            }
        """)
        student_email.setChecked(True)

        email_input = QLineEdit(allowed_domains)
        email_input.setGeometry(40, 70, 350, 40)
        email_input.setText("@umindanao.edu.ph")
        email_input.setStyleSheet("""
            QLineEdit {
                background-color: #200F23;
                border: 2px solid #00DEE5;
                font-size: 18px;
                color: white;
                padding-left: 10px;
                border-radius: 8px;
            }
        """)

        student_id = QCheckBox("Student ID", allowed_domains)
        student_id.setGeometry(650, 20, 300, 40)
        student_id.setStyleSheet("""
            QCheckBox {
                font: Infer;
                font-size: 20px;
                color: white;
                spacing: 10px;
                outline: none;
            }
        """)
        student_id.setChecked(True)

        max_char_label = QLabel("Maximum Characters:", allowed_domains)
        max_char_label.setGeometry(650, 70, 250, 40)
        max_char_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 20px;
                color: white;
                background: transparent;
                border: none;
                outline: none;
            }
        """)

        max_char_input = QLineEdit(allowed_domains)
        max_char_input.setGeometry(850, 70, 100, 40)
        max_char_input.setText("6")
        max_char_input.setStyleSheet("""
            QLineEdit {
                background-color: #200F23;
                border: 2px solid #00DEE5;
                font-size: 18px;
                color: white;
                padding-left: 10px;
                border-radius: 8px;
            }
        """)

        self.table = QTableWidget(center_panel)
        self.table.setGeometry(360, 250, 1200, 600)
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["loginID", "Name", "ID/Email", "Login Type", "Timestamp"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #150029;
                color: white;
                font-size: 18px;
                border: 1px solid #00DEE5;
            }
            QHeaderView::section {
                background-color: #200F23;
                color: #00DEE5;
                font-weight: bold;
                font-size: 20px;
            }
            QTableWidget::item:selected {
                background-color: #417485; 
                color: white;               
            }
            QTableWidget QLineEdit {
                background-color: #417485;
                color: white;
                selection-background-color: #00DEE5;
                selection-color: black;
            }
        """)
        self.table.setColumnHidden(0, True)

        self.table.selectionModel().selectionChanged.connect(self.on_table_selection_changed)
        self.load_login_records()

        self.remove_button = QPushButton("Remove Selected", center_panel)
        self.remove_button.setGeometry(1380, 870, 180, 40)
        self.remove_button.setStyleSheet("""
            QPushButton {
                background-color: #200F23;
                border: 2px solid #00DEE5;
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
        self.remove_button.clicked.connect(self.remove_selected_record)
        self.remove_button.setEnabled(False)

        boxes = [self.table, self.remove_button]
        for b in boxes:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#800080"))
            shadow.setOffset(0, 0)
            b.setGraphicsEffect(shadow)

    # fetch all the data related to logging in
    def load_login_records(self):
        from database import queries

        records = queries.get_login_records()

        self.table.setRowCount(0)
        for row_index, row in enumerate(records):
            login_id, name, login_value, login_type, timestamp = row
            self.table.insertRow(row_index)
            self.table.setItem(row_index, 0, QTableWidgetItem(str(login_id)))
            self.table.setItem(row_index, 1, QTableWidgetItem(name or "Unknown"))
            self.table.setItem(row_index, 2, QTableWidgetItem(login_value))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(login_type).capitalize()))
            self.table.setItem(row_index, 4, QTableWidgetItem(str(timestamp)))

    # click on a row, then it will show a confirmation
    def remove_selected_record(self):
        from database import queries

        selected_row = self.table.currentRow()
        if selected_row == -1:
            msg = QMessageBox(self)
            msg.setWindowTitle("No Selection")
            msg.setText("Please select a row to remove.")
            msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
                border: 2px solid #00DEE5;
            }
            QMessageBox QLabel {
                color: black;
                background-color: white;
                font-size: 16px;
            }
            QMessageBox QPushButton {
                background-color: #00DEE5;
                color: black;
                border-radius: 5px;
                padding: 6px 12px;
                font-weight: bold;
                outline: none;
            }
            QMessageBox QPushButton:hover {
                background-color: #00bfc2;
                outline: none;
            }
            """)
            msg.exec()
            return

        # confirmation dialog
        confirm = QMessageBox(self)
        confirm.setWindowTitle("Confirm Removal")
        confirm.setText("Are you sure you want to remove this record?")
        confirm.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        confirm.setStyleSheet("""
        QMessageBox {
            background-color: white;
            border: 2px solid #00DEE5;
        }
        QMessageBox QLabel {
            color: black;
            background-color: white;
            font-size: 16px;
        }
        QMessageBox QPushButton {
            background-color: #00DEE5;
            color: black;
            border-radius: 5px;
            padding: 6px 12px;
            font-weight: bold;
            outline: none;
        }
        QMessageBox QPushButton:hover {
            background-color: #00bfc2;
            outline: none;
        }
        """)
        result = confirm.exec()

        if result == QMessageBox.StandardButton.No:
            return

        login_id_item = self.table.item(selected_row, 0)
        if login_id_item is None:
            msg = QMessageBox(self)
            msg.setWindowTitle("Error")
            msg.setText("Cannot find login ID for the selected row.")
            msg.setStyleSheet(confirm.styleSheet())
            msg.exec()
            return

        try:
            login_id = int(login_id_item.text())
        except Exception:
            msg = QMessageBox(self)
            msg.setWindowTitle("Error")
            msg.setText("Invalid login ID value.")
            msg.setStyleSheet(confirm.styleSheet())
            msg.exec()
            return

        # delete record
        success = queries.delete_login_record_by_id(login_id)
        if success:
            self.table.removeRow(selected_row)
            msg = QMessageBox(self)
            msg.setWindowTitle("Success")
            msg.setText("Record removed successfully.")
            msg.setStyleSheet(confirm.styleSheet())
            msg.exec()
        else:
            msg = QMessageBox(self)
            msg.setWindowTitle("Error")
            msg.setText("Failed to remove record from database.")
            msg.setStyleSheet(confirm.styleSheet())
            msg.exec()

    def on_table_selection_changed(self, selected, deselected):
        has = self.table.selectionModel().hasSelection()
        self.remove_button.setEnabled(has)


class Admin_Candidates(QWidget):
    candidate_added = pyqtSignal(dict)
    view_details_clicked = pyqtSignal()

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

        overview = QLabel("Overview", main)
        overview.setGeometry(820, 30, 300, 60)
        overview.setStyleSheet("""
            QLabel { 
                color: #00DEE5; 
                font-size: 60px;
                font-weight: 900;
                background-color: transparent;
            }
        """)

        self.list_button = QPushButton("List", main)
        self.list_button.setGeometry(450, 130, 200, 40)

        self.view_button = QPushButton("View", main)
        self.view_button.setGeometry(730, 130, 200, 40)

        self.remove_button = QPushButton("Remove", main)
        self.remove_button.setGeometry(1010, 130, 200, 40)

        self.save_button = QPushButton("Save", main)
        self.save_button.setGeometry(1290, 130, 200, 40)

        for btn in [self.list_button, self.view_button, self.remove_button, self.save_button]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #150029;
                    border: 2px solid #715F7F;
                    color: white;
                    font-weight: bold;
                    font-size: 18px;
                    border-radius: 6px;
                    outline: none;
                }
                QPushButton:hover { background-color: #1B0035; }
                QPushButton:pressed { background-color: #417485; }
            """)
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#00DEE5"))
            shadow.setOffset(0, 0)
            btn.setGraphicsEffect(shadow)

        self.list_button.clicked.connect(self.open_add_candidate)
        self.remove_button.clicked.connect(self.on_remove_clicked)
        self.save_button.clicked.connect(self.on_save_clicked)

        content_box = QLabel(center_panel)
        content_box.setGeometry(310, 190, 1300, 700)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        content_box.setPixmap(pixmap_bg.scaled(1300, 700, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        content_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_box.setStyleSheet("border: 2px solid #7EC0DD;")

        list_candidates = QLabel("List of Candidates", content_box)
        list_candidates.setGeometry(530, 10, 260, 60)
        list_candidates.setStyleSheet("""
            QLabel {
                font-size: 30px;
                font-weight: bold;
                color: white;
                background: transparent;
                border: none;
            }
        """)

        self.table = QTableWidget(content_box)
        self.table.setGeometry(50, 80, 1200, 600)
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Candidate ID", "Name", "Position", "Partylist"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #150029;
                color: white;
                font-size: 18px;
                border: 1px solid #00DEE5;
            }
            QHeaderView::section {
                background-color: #200F23;
                color: #00DEE5;
                font-weight: bold;
                font-size: 20px;
            }
            QTableWidget::item:selected {
                background-color: #417485; 
                color: white;               
            }
            QTableWidget QLineEdit {
                background-color: #417485;
                color: white;
                selection-background-color: #00DEE5;
                selection-color: black;
            }
        """)
        self.table.setEditTriggers(QTableWidget.EditTrigger.DoubleClicked)
        self.table.cellChanged.connect(self.update_candidate_in_db)

        self.load_candidates_from_db()

    # load data from database
    def load_candidates_from_db(self):
        try:
            self.table.blockSignals(True)
            self.table.setRowCount(0)
            candidates = queries.get_all_candidates()

            for c in candidates:
                row = self.table.rowCount()
                self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(str(c[0])))
                self.table.setItem(row, 1, QTableWidgetItem(c[1]))
                self.table.setItem(row, 2, QTableWidgetItem(c[2]))
                self.table.setItem(row, 3, QTableWidgetItem(c[3]))

        except Exception as e:
            print(f"Error loading candidates: {e}")
        finally:
            self.table.blockSignals(False)

    def on_view_clicked(self):
        print("🟢 View button clicked — emitting signal to main window.")
        self.view_details_clicked.emit()

    def add_to_table(self, candidate_info):
        try:
            studentID = candidate_info.get("studentID")
            positionID = candidate_info.get("positionID")
            partylistID = candidate_info.get("partylistID")
            description = candidate_info.get("description", "")
            platforms = candidate_info.get("platforms", "")

            success = queries.add_candidate(studentID, positionID, partylistID, description, platforms)

            if success:
                print(f"Candidate added: {candidate_info.get('FullName', 'Unknown')}")
                self.load_candidates_from_db()

                self.candidate_added.emit(candidate_info)
            else:
                print("Failed to add candidate to database.")
        except Exception as e:
            print(f"Error adding candidate: {e}")

    def open_add_candidate(self):
        self.add_dialog = Add_Candidate(self)
        self.add_dialog.candidate_added.connect(self.refresh_candidates)
        self.add_dialog.exec()

    def refresh_candidates(self):
        print("Refreshing candidate list...")
        self.load_candidates_from_db()

    def update_candidate_in_db(self, row, column):
        try:
            candidateID = self.table.item(row, 0).text()
            positionName = self.table.item(row, 2).text()
            partylistName = self.table.item(row, 3).text()

            positionID = queries.get_position_id_by_name(positionName)
            partylistID = queries.get_partylist_id_by_name(partylistName)

            queries.update_candidate(candidateID, positionID, partylistID, description="")
            print(f"Updated candidate {candidateID}")

        except Exception as e:
            print(f"Error updating candidate: {e}")

    # === Remove candidate ===
    def remove_candidate(self, studentID):
        try:
            queries.delete_candidate(studentID)
            self.load_candidates_from_db()
            print(f"Candidate {studentID} deleted.")
        except Exception as e:
            print(f"Error deleting candidate: {e}")

    def on_remove_clicked(self):
        selected_row = self.table.currentRow()

        if selected_row < 0:
            print("No row selected.")
            return

        candidate_id_item = self.table.item(selected_row, 0)
        if not candidate_id_item or not candidate_id_item.text().strip():
            print("Selected row has no Candidate ID.")
            return

        candidate_id = candidate_id_item.text()

        from PyQt6.QtWidgets import QMessageBox
        confirm = QMessageBox(self)
        confirm.setWindowTitle("Confirm Deletion")
        confirm.setText(f"Are you sure you want to delete Candidate ID {candidate_id}?")
        confirm.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        confirm.setStyleSheet("""
            QMessageBox {
                background-color: white;
                border: 2px solid #00DEE5;
            }
            QMessageBox QLabel {
                color: black;
                background-color: white;
                font-size: 16px;
            }
            QMessageBox QPushButton {
                background-color: #00DEE5;
                color: black;
                border-radius: 5px;
                padding: 6px 12px;
                font-weight: bold;
                outline: none;
            }
            QMessageBox QPushButton:hover {
                background-color: #00bfc2;
                outline: none;
            }
        """)

        response = confirm.exec()

        if response == QMessageBox.StandardButton.Yes:
            self.remove_candidate(candidate_id)
            self.table.removeRow(selected_row)
            print(f"🗑️ Candidate {candidate_id} removed successfully.")

    def on_save_clicked(self):
        row_count = self.table.rowCount()
        print("Saving all changes...")

        for row in range(row_count):
            try:
                candidateID_item = self.table.item(row, 0)
                positionName_item = self.table.item(row, 2)
                partylistName_item = self.table.item(row, 3)

                if not candidateID_item or not positionName_item or not partylistName_item:
                    continue

                candidateID = candidateID_item.text().strip()
                positionName = positionName_item.text().strip()
                partylistName = partylistName_item.text().strip()

                if not candidateID:
                    continue

                positionID = queries.get_position_id_by_name(positionName)
                partylistID = queries.get_partylist_id_by_name(partylistName)

                # skip if IDs not found
                if not positionID or not partylistID:
                    print(f"Skipping candidate {candidateID} — invalid position or partylist.")
                    continue

                queries.update_candidate(candidateID, positionID, partylistID, description="")
                print(f"Candidate {candidateID} saved successfully.")

            except Exception as e:
                print(f"Error saving row {row}: {e}")

        print("All changes saved.")

class Admin_Dashboard(QWidget):
    def __init__(self, adminID, fullName):
        super().__init__()
        self.adminID = adminID
        self.fullName = fullName

        self.setGeometry(0, 0, 1920, 1080)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(pixmap_bg.scaled(1920, 950, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        center_panel.setGeometry(0, 0, 1920, 950)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        votes_text = QLabel("Votes Casted", center_panel)
        votes_text.setGeometry(30, 10, 300, 70)
        votes_text.setStyleSheet(""" 
            QLabel {
                color: #00DEE5;
                border: none;
                font: Infer;
                font-size: 50px;
                font-weight: 700;
                background: transparent;
            }
        """)

        hour_text = QLabel("per Hour", center_panel)
        hour_text.setGeometry(340, 10, 200, 70)
        hour_text.setStyleSheet(""" 
            QLabel {
                color: white;
                border: none;
                font: Infer;
                font-size: 50px;
                font-weight: 400;
                background: transparent;
            }
        """)

        # graph holder
        chart_holder = QFrame(center_panel)
        chart_holder.setGeometry(60, 90, 1270, 550)
        chart_holder.setStyleSheet("""
            QFrame { 
	            background-color: white;
	            border: 2px solid #715F7F; 
 	        } 
        """)
        # the dynamic graph
        chart_layout = QVBoxLayout(chart_holder)
        chart_layout.setContentsMargins(0, 0, 0, 0)
        self.figure = Figure(figsize=(6, 4), tight_layout=True)
        self.canvas = FigureCanvas(self.figure)
        chart_layout.addWidget(self.canvas)

        self.load_vote_data()

        refresh_btn = QPushButton("Refresh Graph", chart_holder)
        refresh_btn.setGeometry(1100, 510, 150, 30)
        refresh_btn.setStyleSheet("""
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
        refresh_btn.clicked.connect(self.load_vote_data)

        # auto-refresh every 60s
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_vote_data)
        self.timer.start(10000)

        self.admin_id = QLabel("Admin ID: ", center_panel)
        self.admin_id.setGeometry(1500, 0, 200, 40)
        self.admin_id.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 16px;
                font-weight: 700;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        self.admin_name = QLabel("Full Name: ", center_panel)
        self.admin_name.setGeometry(1500, 30, 200, 40)
        self.admin_name.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 16px;
                font-weight: 700;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        self.admin_id.setText(f"Admin ID: {self.adminID}")
        self.admin_name.setText(f"Full Name: {self.fullName}")

        election_status = QFrame(center_panel)
        election_status.setGeometry(1400, 90, 400, 170)
        election_status.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        status_label = QLabel("Ongoing", election_status)
        status_label.setGeometry(100, 50, 250, 70)
        status_label.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 50px;
                font-weight: 900;
                background: transparent;
            }
        """)


        candidates_stat = QFrame(center_panel)
        candidates_stat.setGeometry(1400, 290, 400, 170)
        candidates_stat.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.candidates_label = QLabel("Total Candidates", candidates_stat)
        self.candidates_label.setGeometry(130, 120, 300, 40)
        self.candidates_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.candidates_count = QLabel("0", candidates_stat)
        self.candidates_count.setGeometry(170, 40, 300, 70)
        self.candidates_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)
        self.timer.timeout.connect(self.update_candidate_count)

        # Load initial count
        self.update_candidate_count()

        students_participation = QFrame(center_panel)
        students_participation.setGeometry(1400, 490, 400, 170)
        students_participation.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.participation_label = QLabel("Participation Rate", students_participation)
        self.participation_label.setGeometry(120, 120, 300, 40)
        self.participation_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.participation_percent = QLabel("0%", students_participation)
        self.participation_percent.setGeometry(120, 40, 300, 70)
        self.participation_percent.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)
        self.update_participation_rate()
        self.timer.timeout.connect(self.update_participation_rate)

        total_voters = QFrame(center_panel)
        total_voters.setGeometry(1400, 690, 400, 170)
        total_voters.setStyleSheet("""
           QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.votes_label = QLabel("Total Votes Casted", total_voters)
        self.votes_label.setGeometry(120, 120, 300, 40)
        self.votes_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.votes_count = QLabel("0", total_voters)
        self.votes_count.setGeometry(160, 40, 300, 70)
        self.votes_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)

        self.update_total_votes()
        self.timer.timeout.connect(self.update_total_votes)

        frames = [election_status, candidates_stat, students_participation, total_voters]

        for f in frames:
            shadow_effect = QGraphicsDropShadowEffect()
            shadow_effect.setBlurRadius(100)
            shadow_effect.setColor(QColor("00DEE5"))
            shadow_effect.setOffset(5, 5)
            f.setGraphicsEffect(shadow_effect)

        votext = QLabel("VoteX", center_panel)
        votext.setGeometry(90, 660, 400, 100)
        votext.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 100px;
                font-weight: 900;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        student_council_text = QLabel("Student Council Election", center_panel)
        student_council_text.setGeometry(200, 750, 750, 100)
        student_council_text.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 70px; 
                font-weight: 500;
                color: white;
                border: none;
                background: transparent;
            }
        """)

    # fetching the vote counts inside the databse
    def load_vote_data(self):
        from database import queries

        vote_data = queries.get_votes_per_hour()

        if not vote_data:
            print("⚠️ No vote data available yet.")
            return

        hours = [h for h, _ in vote_data]
        counts = [c for _, c in vote_data]

        ax = self.figure.add_subplot(111)
        ax.clear()
        ax.bar(hours, counts, color="#00DEE5")

        ax.set_facecolor("#F5F5F5")
        ax.set_title("Votes Per Hour", color="#333333", fontsize=16)
        ax.set_xlabel("Hour of the Day", color="#333333")
        ax.set_ylabel("Vote Count", color="#333333")
        ax.tick_params(colors="#333333")

        self.canvas.draw()

        # fetching the data in the database
    def update_candidate_count(self):
        from database import queries
        count = queries.get_candidate_count()
        self.candidates_count.setText(str(count))

    def update_participation_rate(self):
        from database import queries
        percent = queries.get_student_participation()
        self.participation_percent.setText(f"{percent}%")

        if percent < 25:
            color = "#FF4C4C"
        elif percent < 75:
            color = "#FFA500"
        else:
            color = "#00DEE5"
        self.participation_percent.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }}
        """)

    def update_total_votes(self):
        from database import queries
        total = queries.get_total_votes()
        self.votes_count.setText(str(total))

class VoteX_Admin(QMainWindow):
    def __init__(self, adminID, fullName):
        super().__init__()
        self.adminID = adminID
        self.fullName = fullName

        self.setGeometry(0, 0, 1920, 1080)
        self.setStyleSheet("background-color: #200F23")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 1080)
        main.setContentsMargins(0, 0, 0, 0)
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

        self.dashboard_button = QPushButton("Dashboard", panel)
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
        self.dashboard_button.setGeometry(800, 40, 180, 60)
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

        self.candidates_button = QPushButton("Candidates", panel)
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
        self.candidates_button.setGeometry(1000, 40, 180, 60)

        self.control_button = QPushButton("Controls", panel)
        self.control_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
        """)
        self.control_button.setGeometry(1200, 40, 180, 60)

        self.results_button = QPushButton("Results", panel)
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

        self.logout_button = QPushButton("Log out", panel)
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

        center_panel = QFrame(main)
        center_panel.setStyleSheet("""
            QFrame {
                background-color: #200F23;
            }
        """)
        center_panel.setGeometry(0, 150, 1920, 930)

        buttons = [self.dashboard_button, self.candidates_button, self.control_button, self.results_button, self.logout_button]
        for button in buttons:
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(20)
            shadow.setColor(QColor("#54C0C4"))
            shadow.setOffset(0, 0)
            button.setGraphicsEffect(shadow)

        self.nav_line = QFrame(panel)
        self.nav_line.setGeometry(802, 100, 180, 2)
        self.nav_line.setStyleSheet("""
            QFrame {
                background-color: #00DEE5;
                border: none;
                }
            """)

        self.stack = QStackedWidget(center_panel)
        self.stack.setGeometry(0, 0, 1920, 950)

        self.admin_dashboard = Admin_Dashboard(adminID=self.adminID, fullName=self.fullName)
        self.admin_candidates = Admin_Candidates()
        student_id = "555083"
        self.view_screen = VoteX_Candidates(student_id)
        self.controls_page = Admin_Controls()
        self.results_page = Admin_Results()

        self.stack.addWidget(self.admin_dashboard)
        self.stack.addWidget(self.admin_candidates)
        self.stack.addWidget(self.view_screen)
        self.stack.addWidget(self.controls_page)
        self.stack.addWidget(self.results_page)

        self.stack.setCurrentWidget(self.admin_dashboard)

        self.dashboard_button.clicked.connect(lambda: self.switch_page(self.dashboard_button, self.admin_dashboard, 802))
        self.candidates_button.clicked.connect(lambda: self.switch_page(self.candidates_button, self.admin_candidates, 1002))
        self.control_button.clicked.connect(lambda: self.switch_page(self.control_button, self.controls_page, 1202))
        self.results_button.clicked.connect(lambda: self.switch_page(self.results_button, self.results_page, 1402))

        self.admin_candidates.view_button.clicked.connect(self.show_view_screen)
        self.admin_candidates.view_details_clicked.connect(self.show_view_screen)

    def show_view_screen(self):
        print("Switching to VoteX_Candidates view...")
        try:
            self.stack.setCurrentWidget(self.view_screen)
        except Exception as e:
            print(f"Error switching to view screen: {e}")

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
        self.blur_overlay = QWidget(self)
        self.blur_overlay.setGeometry(self.rect())
        self.blur_overlay.setStyleSheet("background-color: rgba(0, 0, 0, 150);")
        blur_effect = QGraphicsBlurEffect()
        blur_effect.setBlurRadius(100)
        self.blur_overlay.setGraphicsEffect(blur_effect)
        self.blur_overlay.show()

        def on_confirm():
            self.blur_overlay.deleteLater()
            self.close()
            from WelcomeScreen import VoteX_Welcome
            self.welcome = VoteX_Welcome()
            self.welcome.show()

        self.logout_modal = Confirmation_Logout(on_confirm=on_confirm)
        self.logout_modal.show()

        original_close_event = self.logout_modal.closeEvent

        def handle_close(event):
            self.blur_overlay.deleteLater()
            if original_close_event:
                original_close_event(event)

        self.logout_modal.closeEvent = handle_close
if __name__ == "__main__":
    app = QApplication(sys.argv)
    # window = VoteX_Admin(adminID="A001", fullName="Admin User")  # example data
    # window = Admin_Dashboard(adminID="A001", fullName="Admin User")
    window = Admin_Results()
    window.show()
    sys.exit(app.exec())