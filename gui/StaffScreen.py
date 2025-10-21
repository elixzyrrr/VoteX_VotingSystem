from Modals import Confirmation_Logout
from database import queries
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QStackedWidget,
    QGraphicsBlurEffect, QCalendarWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
)
from PyQt6.QtGui import QFont, QPixmap, QColor, QTextCharFormat
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, QDate, QTimer, QTime
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from datetime import datetime, timedelta
import sys, random

class Staff_Report(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 930)
        self.setStyleSheet("background-color: #200F23;")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.Content()

    def Content(self):
        main = QWidget(self)
        main.setGeometry(0, 0, 1920, 930)
        main.setContentsMargins(0, 0, 0, 0)

        center_panel = QLabel(main)
        pixmap_bg = QPixmap("icons/votex_bg.png")
        center_panel.setPixmap(
            pixmap_bg.scaled(1920, 930, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
        )
        center_panel.setGeometry(0, 0, 1920, 930)
        center_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # single timer for all count updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_counts)
        self.timer.start(1000)

        report_label = QLabel("Reports Received", center_panel)
        report_label.setGeometry(40, 40, 510, 80)
        report_label.setStyleSheet("""
            QLabel { 
                font: Infer;
                color: #00DEE5; 
                font-size: 60px;
                font-weight: 900;
                background-color: transparent;
                border: none;
            }
        """)

        tech_issue = QFrame(center_panel)
        tech_issue.setGeometry(80, 250, 430, 250)
        tech_issue.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.tech_issue_label = QLabel("Tech Issue Reports", tech_issue)
        self.tech_issue_label.setGeometry(130, 150, 300, 40)
        self.tech_issue_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.tech_issue_count = QLabel("0", tech_issue)
        self.tech_issue_count.setGeometry(200, 60, 300, 70)
        self.tech_issue_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)

        faq_box = QFrame(center_panel)
        faq_box.setGeometry(770, 240, 430, 250)
        faq_box.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.faq_box_label = QLabel("FAQ Box Entries", faq_box)
        self.faq_box_label.setGeometry(140, 150, 300, 40)
        self.faq_box_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.faq_box_count = QLabel("0", faq_box)
        self.faq_box_count.setGeometry(200, 60, 300, 70)
        self.faq_box_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)

        login_reports = QFrame(center_panel)
        login_reports.setGeometry(1410, 250, 430, 250)
        login_reports.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.login_report_label = QLabel("Login Reports", login_reports)
        self.login_report_label.setGeometry(160, 150, 300, 40)
        self.login_report_label.setStyleSheet("""
            QLabel {
                color: white;
                font: Infer;
                font-size: 22px;
                font-weight: 600;
                background: transparent;
            }
        """)

        self.login_report_count = QLabel("0", login_reports)
        self.login_report_count.setGeometry(200, 60, 300, 70)
        self.login_report_count.setStyleSheet("""
            QLabel {
                color: #00DEE5;
                font: Infer;
                font-size: 60px;
                font-weight: 900;
                background: transparent;
            }
        """)

        self.update_counts()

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

        generate_button = QPushButton("Generate Report", center_panel)
        generate_button.setGeometry(1530, 840, 300, 40)
        generate_button.setStyleSheet("""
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
        generate_button.clicked.connect(self.generate_report_pdf)

        frames = [tech_issue, faq_box, login_reports]
        for f in frames:
            shadow_effect = QGraphicsDropShadowEffect()
            shadow_effect.setBlurRadius(100)
            shadow_effect.setColor(QColor("#00DEE5"))
            shadow_effect.setOffset(5, 5)
            f.setGraphicsEffect(shadow_effect)

    # refreshes the counts
    def update_counts(self):
        self.update_tech_issue_count()
        self.update_faq_box_count()
        self.update_login_report_count()

    # fetching data from the database
    def update_tech_issue_count(self):
        self.tech_issue_count.setText(str(queries.get_total_tech_issues()))

    def update_faq_box_count(self):
        self.faq_box_count.setText(str(queries.get_total_faqs()))

    def update_login_report_count(self):
        self.login_report_count.setText(str(queries.get_total_login_reports()))

    # generate pdf reports
    def generate_report_pdf(self):
        import os
        from datetime import datetime
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import inch

        try:
            now = datetime.now()
            filename = f"VoteX_Report_{now.strftime('%Y-%m-%d_%H-%M-%S')}.pdf"
            filepath = os.path.join(os.getcwd(), filename)

            c = canvas.Canvas(filepath, pagesize=A4)
            width, height = A4

            y = height - inch

            # Title
            c.setFont("Helvetica-Bold", 24)
            c.drawString(inch, y, "VoteX Staff Report")
            y -= 40

            # Technical issues / support requests
            c.setFont("Helvetica-Bold", 18)
            c.drawString(inch, y, "Technical / Contact Support Issues")
            y -= 25
            c.setFont("Helvetica", 12)

            support_requests = queries.get_all_support_requests()  # <-- fetch all rows
            if not support_requests:
                c.drawString(inch, y, "No support requests found.")
                y -= 20
            else:
                for req in support_requests:
                    text = f"[{req['created_at']}] {req['issue_type']} - {req['message']}"
                    c.drawString(inch, y, text)
                    y -= 20
                    if y < inch:  # new page
                        c.showPage()
                        y = height - inch

            # Add counts for FAQs and login reports
            y -= 20
            c.setFont("Helvetica-Bold", 18)
            c.drawString(inch, y, f"Total FAQs: {queries.get_total_faqs()}")
            y -= 25
            c.drawString(inch, y, f"Total Login Reports: {queries.get_total_login_reports()}")

            c.save()
            print(f"PDF report generated: {filepath}")

        except Exception as e:
            print("Error generating PDF report:", e)


class Staff_Data(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 930)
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

        overview_label = QLabel("Voting Overview", center_panel)
        overview_label.setGeometry(400, 70, 500, 70)
        overview_label.setStyleSheet("""
            QLabel { 
                color: #00DEE5; 
                font-size: 50px;
                font-weight: 900;
                background-color: transparent;
            }
        """)

        overview = QLabel(center_panel)
        overview.setGeometry(50, 150, 1100, 600)
        overview_pixmap = QPixmap("icons/votex_bg.png")
        overview.setPixmap(overview_pixmap.scaled(1100, 600, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
        overview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        overview.setStyleSheet("border: 2px solid #00DEE5")


        self.table = QTableWidget(overview)
        self.table.setGeometry(20, 20, 1060, 560)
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


        stats_label = QLabel("Voting Overview", center_panel)
        stats_label.setGeometry(1320, 70, 500, 70)
        stats_label.setStyleSheet("""
            QLabel { 
                color: #00DEE5; 
                font-size: 50px;
                font-weight: 900;
                background-color: transparent;
            }
        """)

        pie_holder = QFrame(center_panel)
        pie_holder.setGeometry(1170, 150, 700, 600)
        pie_holder.setStyleSheet("""
            QFrame { 
	            background-color: #200F23;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        self.figure = Figure(facecolor="#200F23")
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(pie_holder)
        self.canvas.setGeometry(0, 0, 700, 600)
        self.update_pie_chart()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.    load_vote_data)
        self.timer.start(5000)
        self.timer.timeout.connect(self.refresh_dashboard)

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

        print(f"Loaded {len(results)} candidate vote records.")

    # dynamic functions for the pie chart
    def update_pie_chart(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor("#200F23")

        active, inactive = queries.get_student_activity_stats()

        labels = ['Active Students', 'Inactive Students']
        sizes = [active, inactive]
        colors = ['#00DEE5', '#715F7F']

        wedges, texts, autotexts = ax.pie(
            sizes,
            labels=labels,
            autopct='%1.1f%%',
            startangle=140,
            colors=colors,
            textprops={'color': 'white', 'fontsize': 14}
        )

        for t in texts:
            t.set_color('white')
        for at in autotexts:
            at.set_color('black')

        ax.set_title("Student Activity Status", color='#00DEE5', fontsize=20, pad=20)
        self.canvas.draw()

        # refresh the pie chart automatically
    def refresh_dashboard(self):
        self.load_vote_data()
        self.update_pie_chart()

class Staff_Dashboard(QWidget):
    def __init__(self, staffID, fullName):
        super().__init__()
        self.staffID = staffID
        self.fullName = fullName

        self.setGeometry(0, 0, 1920, 930)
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

        self.label = QLabel(center_panel)
        self.label.setGeometry(80, 30, 470, 40)
        self.label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 30px;
                font-weight: 700;
                color: #00DEE5;
                background-color: transparent;
                border: none;
            }
        """)

        calendar_placeholder = QFrame(center_panel)
        calendar_placeholder.setGeometry(60, 80, 710, 450)
        calendar_placeholder.setStyleSheet("""
            QFrame {
                border: 2px solid #00DEE5;
                background-color: white;
            }
        """)

        self.calendar = QCalendarWidget(calendar_placeholder)
        self.calendar.setGeometry(10, 10, 690, 440)
        self.calendar.setGridVisible(True)
        self.calendar.setSelectedDate(QDate.currentDate())

        timer = QTimer(self)
        timer.timeout.connect(self.update_datetime)
        timer.start(1000)

        self.update_datetime()
        self.highlight_today()

        self.staff_id = QLabel("Staff ID: ", center_panel)
        self.staff_id.setGeometry(1500, 0, 200, 40)
        self.staff_id.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 16px;
                font-weight: 700;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        self.staff_name = QLabel("Full Name: ", center_panel)
        self.staff_name.setGeometry(1500, 30, 300, 40)
        self.staff_name.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 16px;
                font-weight: 700;
                color: #00DEE5;
                border: none;
                background: transparent;
            }
        """)

        self.staff_id.setText(f"Staff ID: {self.staffID}")
        self.staff_name.setText(f"Full Name: {self.fullName}")

        election_status = QFrame(center_panel)
        election_status.setGeometry(60, 560, 710, 170)
        election_status.setStyleSheet("""
            QFrame { 
	            background-color: white;
                border-color: #00DEE5; 
                border-radius: 10px;
 	        } 
        """)

        status_label = QLabel("Election Status: Ongoing", election_status)
        status_label.setGeometry(50, 50, 650, 70)
        status_label.setStyleSheet("""
            QLabel {
                font: Infer;
                font-size: 50px;
                font-weight: 900;
                color: #00DEE5;
                background: transparent;
            }
        """)

        # the bar graph
        graph_placeholder = QFrame(center_panel)
        graph_placeholder.setGeometry(850, 80, 1000, 800)
        graph_placeholder.setStyleSheet("""
            QFrame {
                border: 2px solid #00DEE5;
                background-color: white;
            }
        """)

        self.figure = Figure(figsize=(10, 4))
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        graph_placeholder.setLayout(layout)
        layout.addWidget(self.canvas)

        def update_votes_graph():
            from database import queries
            vote_data = queries.get_votes_per_hour()

            if not vote_data:
                vote_data = [(f"{h:02d}:00", 0) for h in range(24)]

            hours = [h for h, _ in vote_data]
            counts = [c for _, c in vote_data]

            self.ax.clear()
            self.ax.bar(hours, counts, color="#00DEE5")
            self.ax.set_facecolor("white")
            self.ax.set_title("Votes Per Hour", color="#333333", fontsize=16)
            self.ax.set_xlabel("Hour of the Day", color="#333333")
            self.ax.set_ylabel("Vote Count", color="#333333")
            self.ax.tick_params(colors="#333333")
            self.ax.set_xticks(hours[::2])

            self.canvas.draw()

        self.graph_timer = QTimer(self)
        self.graph_timer.timeout.connect(update_votes_graph)
        self.graph_timer.start(10000)

        update_votes_graph()

    # for the update of the calendar
    def update_datetime(self):
        current_date = QDate.currentDate().toString("dddd, MMMM d, yyyy")
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.label.setText(f"📅 {current_date}\n⏰ {current_time}")

        self.calendar.setSelectedDate(QDate.currentDate())

    # to hightlight what day is today
    def highlight_today(self):
        today = QDate.currentDate()

        default_format = QTextCharFormat()
        self.calendar.setDateTextFormat(QDate(), default_format)

        highlight_format = QTextCharFormat()
        highlight_format.setBackground(QColor("#417485"))
        highlight_format.setForeground(QColor("black"))

        self.calendar.setDateTextFormat(today, highlight_format)

class VoteX_Staff(QMainWindow):
    def __init__(self, staffID, fullName):
        super().__init__()

        self.staffID = staffID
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

        self.data_button = QPushButton("Data", nav_panel)
        self.data_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.data_button.setGeometry(1200, 40, 180, 60)

        self.reports_button = QPushButton("Reports", nav_panel)
        self.reports_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
                }
            """)
        self.reports_button.setGeometry(1400, 40, 180, 60)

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

        buttons = [self.dashboard_button, self.data_button, self.reports_button, self.logout_button]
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

        # create screens
        try:
            self.staff_dashboard = Staff_Dashboard(staffID=self.staffID, fullName=self.fullName)
        except Exception:
            print("Staff_Dashboard not available at import time — using placeholder.")
            self.staff_dashboard = QWidget()

        self.data_screen = Staff_Data()
        self.report_screen = Staff_Report()

        # add to stack
        self.stack.addWidget(self.staff_dashboard)
        self.stack.addWidget(self.data_screen)
        self.stack.addWidget(self.report_screen)

        self.stack.setCurrentWidget(self.staff_dashboard)

        # connect navigation
        self.dashboard_button.clicked.connect(lambda: self.switch_page(self.dashboard_button, self.staff_dashboard, 1002))
        self.data_button.clicked.connect(lambda: self.switch_page(self.data_button, self.data_screen, 1202))
        self.reports_button.clicked.connect(lambda: self.switch_page(self.reports_button, self.report_screen, 1402))

    def _style_nav_button(self, btn: QPushButton):
        btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                font-size: 18px;
                border-radius: 10px;
                outline: none;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor("#54C0C4"))
        shadow.setOffset(0, 0)
        btn.setGraphicsEffect(shadow)

    def switch_page(self, button, widget, x_position):
        try:
            self.stack.setCurrentWidget(widget)
        except Exception as e:
            print("Error switching page:", e)
        # animate nav line
        self.animate_line_to(x_position)

    def animate_line_to(self, target_x):
        # Corrected use of QPropertyAnimation
        try:
            animation = QPropertyAnimation(self.nav_line, b"geometry")
            animation.setDuration(100)
            animation.setStartValue(self.nav_line.geometry())
            animation.setEndValue(QRect(target_x, 100, 180, 2))
            animation.start()
            self.animation = animation
        except Exception as e:
            print("animate_line_to error:", e)

    def confirm_logout(self):
        # blur overlay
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

        # removes the blur effect after pressing cancel
        original_close_event = getattr(self.logout_modal, "closeEvent", None)

        def handle_close(event):
            try:
                self.blur_overlay.deleteLater()
            except Exception:
                pass
            if original_close_event:
                original_close_event(event)

        self.logout_modal.closeEvent = handle_close

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # window = VoteX_Staff(staffID="STF001", fullName="Maria Cruz")
    window = Staff_Report()
    window.show()
    sys.exit(app.exec())