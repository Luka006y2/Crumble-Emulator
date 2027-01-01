# Copyright (C) 2026 Alexandro Luka Scorosanu López

# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import logging
import platform
import time
from urllib.parse import urlencode
import sys
import PySide6      #TODO: Got this for bug report. See if there's another way
from PySide6.QtCore import Qt, QPointF, QLineF, QTimer, QObject, Signal, QUrl
from PySide6.QtGui import QPen, QTextOption, QDesktopServices
from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsEllipseItem, QGraphicsLineItem, QWidget, QLabel, QDialog, QTabWidget, QFormLayout, QHBoxLayout, QPushButton, QApplication, QVBoxLayout, QTextBrowser
from __init__ import __version__ as software_version
import emulator.objects
from miscellaneous.paths import LICENSE

logger = logging.getLogger("[GUI_OBJECTS]")

class Clock(QObject):
    tick = Signal(float)
    gui_fps_update = Signal(float)
    
    def __init__(self, fps_update_interval = 0.25, target_fps = 60, parent=None):
        super().__init__(parent)
        self.target_fps = target_fps
        self.interval = 1 / target_fps
        
        self.actual_fps = 0
        self.delta_time = 0.0

        self._last_frame = None
        self._next_frame = None

        self._fps_alpha = 0.1
        self.smoothed_delta_time = 0.0
        
        self.fps_update_interval = fps_update_interval
        self.time_since_fps_emit = 0.0
        
        self._timer = QTimer(self)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self._on_tick)
        
    def start(self):
        if self._timer.isActive():
            return

        now = time.perf_counter()

        self._last_frame = now
        self._next_frame = now + self.interval

        self._timer.start(0)
        
        logger.debug("GUI clock started.")
    
    def stop(self):
        self._timer.stop()
        logger.debug("GUI clock stopped.")
    
    def _on_tick(self):
        now = time.perf_counter()

        self.delta_time = now - self._last_frame
        self._last_frame = now

        if self.delta_time > 0:
            instant_fps = 1.0 / self.delta_time

            if self.actual_fps == 0:
                self.actual_fps = instant_fps
            else:
                self.actual_fps += self._fps_alpha * (
                    instant_fps - self.actual_fps
                )

        self.tick.emit(self.delta_time)

        self.time_since_fps_emit += self.delta_time
        if self.time_since_fps_emit >= self.fps_update_interval:
            self.gui_fps_update.emit(self.actual_fps)
            self.time_since_fps_emit = 0.0
        
        self._next_frame += self.interval

        now = time.perf_counter()

        if self._next_frame <= now:
            self._next_frame = now + self.interval

        remaining = self._next_frame - now

        delay_ms = max(1, round(remaining * 1000))

        self._timer.start(delay_ms)
    
    def _change_target_framerate(self, target):
        self.target_fps = target
        self.interval = 1 / self.target_fps

class FPSLabel(QWidget):
    def __init__(self, clock: Clock, parent=None):
        super().__init__(parent)
        self.clock = clock
        
        self.fps_label = QLabel("FPS: XX", self)
        self.fps_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.fps_label.setStyleSheet(
            "background-color: rgba(0, 0, 0, 160);"
            "color: #00FF00;"
            "font-family: monospace;"
            "font-size: 13px;"
            "padding: 4px 8px;"
            "border-radius: 4px;"
        )
        self.fps_label.move(10, 10)
        
        self.clock.gui_fps_update.connect(self.fps_update)
        
    def fps_update(self, fps: float):
        self.fps_label.setText(f"FPS: {fps:.1f}")
        self.fps_label.adjustSize()
        ratio = fps / self.clock.target_fps
        #TODO: Would like to tune this to specific FPS tracks
        if ratio >= 0.8:        #48-60FPS
            color = "#00FF00"
        elif ratio >= 0.4:      #24-48 FPS
            color = "#FFD700"
        else:                   #o-24 FPS (this one was obvious)
            color = "#FF4444"
        
        self.fps_label.setStyleSheet(
            f"background-color: rgba(0, 0, 0, 160);"
            f"color: {color};"
            f"font-family: monospace;"
            f"font-size: 13px;"
            f"font-weight: bold;"
            f"padding: 4px 8px;"
            f"border-radius: 4px;"
        )
    
    def resizeEvent(self, event):
        super().resizeEvent(event)
        margin = 10
        x = self.width() - self.fps_label.width() - margin
        self.fps_label.move(max(margin, x), margin)

class AboutDialogue(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About Crumble Emulator")
        self.setMinimumWidth(450)
        
        self.tabs = QTabWidget()
        self.about_tab = QWidget()
        self.credits_tab = QWidget()
        
        self.tabs.addTab(self.about_tab, "About")
        self.tabs.addTab(self.credits_tab, "Credits")
        
        self.create_about_tab()
        self.create_credits_tab()
        
        exit_button = QPushButton("Close")
        exit_button.clicked.connect(self.accept)
                
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(exit_button)
        
        main_layout = QVBoxLayout(self)
        main_layout.addWidget(self.tabs)
        main_layout.addLayout(button_layout)
        
    def create_about_tab(self):
            layout = QFormLayout(self.about_tab)
            button_layout = QHBoxLayout()
            
            self.info_label = QLabel(
                "<h2>Crumble Emulator</h2>"
                f"<h4>Version {software_version} - Created and developed by Alexandro Luka Scorosanu López</h4>"
                "<p>Copyright (C) 2026 Alexandro Luka Scorosanu López<br>"
                "Licensed under the <b>GNU General Public License v3.0 (GPLv3)</b>.</p>"
                "<p>Source code, midnight commits and coding time:<br>"
                "   - <a href='https://github.com/Luka006y2/Crumble-Emulator'>Github</a><br>"
                "   - <a href='https://hackatime.hackclub.com/@luka006y2/project/GUI_Version'>Hackatime</a></p>"
                "<p><small>Built with Python (PSF License) and PySide6 / Qt (LGPLv3 / GPLv3).<br>"
                "Crumble Emulator is a third-party tool developed independently. It is <b>not supported by, maintained by,<br>"
                "sponsored by, endorsed by, or affiliated with Redfern Electronics, or any of its subsidiaries or affiliates.</b><br>"
                "The official Redfern Electronics website may be found <a href='https://redfernelectronics.co.uk/'>here</a>. Any issues or support requests should<br>"
                "be directed via this project's GitHub repository rather than Redfern Electronics.</small></p>"
            )
            self.info_label.setOpenExternalLinks(True)
            self.appropriate_legal_notices = QPushButton("Appropriate Legal Notices")
            self.appropriate_legal_notices.pressed.connect(self.show_appropriate_legal_notices)
            self.show_my_license = QPushButton("Crumble Emulator License")
            self.show_my_license.pressed.connect(self.show_license)
            self.show_qt_license = QPushButton("Qt License")
            self.show_qt_license.pressed.connect(QApplication.aboutQt)
            button_layout.addWidget(self.appropriate_legal_notices)
            button_layout.addWidget(self.show_my_license)
            button_layout.addWidget(self.show_qt_license)
            layout.addRow(self.info_label)
            layout.addRow(button_layout)
    
    def show_appropriate_legal_notices(self):
        dialogue = QDialog(self)
        dialogue.setWindowTitle("Appropriate Legal Notices")
        dialogue.resize(600, 450)
        
        viewer = QTextBrowser()
        viewer.setHtml(
            "<h4>Warranty:</h4>"
            "THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN "
            "WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE PROGRAM “AS IS” WITHOUT WARRANTY OF ANY KIND, "
            "EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS "
            "FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM IS WITH YOU. SHOULD "
            "THE PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR OR CORRECTION.<br>"
            "<h4>Liability:</h4>"
            "IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER "
            "PARTY WHO MODIFIES AND/OR CONVEYS THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY "
            "GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE PROGRAM "
            "(INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD "
            "PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER PROGRAMS), EVEN IF SUCH HOLDER OR OTHER PARTY HAS "
            "BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES."
        )
        
        box = QVBoxLayout(dialogue)
        box.addWidget(viewer)
        
        exit_button = QPushButton("Close")
        exit_button.clicked.connect(dialogue.accept)
        box.addWidget(exit_button)
        dialogue.exec()
        
    def show_license(self):
        dialogue = QDialog(self)
        dialogue.setWindowTitle("GNU General Public License version 3 (GNU GPLv3)")
        dialogue.resize(600, 450)
            
        box = QVBoxLayout(dialogue)
            
        viewer = QTextBrowser()     #Qt has indeed got everything!
        centered_text = QTextOption()
        centered_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        viewer.document().setDefaultTextOption(centered_text)
        viewer.setPlainText(LICENSE.read_text(encoding='UTF-8'))
        box.addWidget(viewer)
        
        exit_button = QPushButton("Close")
        exit_button.clicked.connect(dialogue.accept)
        box.addWidget(exit_button)
        dialogue.exec()

    def create_credits_tab(self):
        layout = QFormLayout(self.credits_tab)
        layout.setContentsMargins(0, 0, 0, 0)
        
        viewer = QTextBrowser()
        viewer.setHtml(
            "<h2>Authors and credits</h2>"
            "<b>Developer:</b><br>"
            "- Alexandro Luka Scorosanu López, 'Luka006y2'<br>"
            "<b>Image sources:</b><br>"
            "- Crumble Board: <i><a href='https://redfernelectronics.co.uk/crumble/'>https://redfernelectronics.co.uk/crumble/</a></i><br>"
            "- Motor: <i><a href='https://projects.raspberrypi.org/en/projects/getting-started-crumble/8'>https://projects.raspberrypi.org/en/projects/getting-started-crumble/8</a></i><br>"
            "- Motor's gear: <i>Designed by Magnific, <a href='https://www.magnific.com'>https://www.magnific.com</a></i><br>"
            "<b>Documentation Inspiration</b><br>"
            "- CHANGELOG.md: <i><a href='https://keepachangelog.com'>keepachangelog.com</a>.</i><br>"
            "- CODE_OF_CONDUCT.md: <i><a href='https://www.contributor-covenant.org'>Contributor Covenant's website</a>.</i><br>"
            "- CONTRIBUTING.md: <i><a href='https://github.com/thoughtbot/templates/blob/main/CONTRIBUTING.md.template'>Thoughtbot's CONTRIBUTING.md.template</a>.</i><br>"
            "- README.md: <i><a href='https://github.com/banesullivan/README'>Bane Sullivan's \"How to write a good README\"</a>.</i><br>"
            "- SECURITY.md: <i><a href='https://safeguard.sh/resources/blog/write-a-security-md-for-your-open-source-repo'>SafeGuard's SECURITY.md writing guide</a>, <a href='https://safeguard.sh/resources/blog/how-to-write-a-vulnerability-disclosure-policy-developers-respect'>SafeGuard's Vulnerability Disclosure Policy writing guide</a>, and <a href='https://disclose.io/'>disclose.io</a></i>.<br>"
            "<b>Special thanks:</b><br>"
            "- <b>To Cecilia and everyone else who I taught Crumble</b> for inspiring me into developing this project with the purpose of helping her and all of the others learn Crumble in an easy way.<br>"
            "- <b>To Fernando</b> for convincing me to learn Python in a car trip and always listening to my crazy ideas. Shoutout to <a href='https://www.youtube.com/watch?v=nKPbfIU442g'>Dalto's Python Course on YouTube!</a><br>"
        )
        
        viewer.setOpenExternalLinks(True)
        layout.addRow(viewer)

class BugReportDialogue(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bug Report - Crumble Emulator")
        self.resize(600, 350)
        
        main_layout = QVBoxLayout(self)
        
        viewer = QTextBrowser()
        viewer.setOpenExternalLinks(True)
        viewer.setHtml("<h2>Bug Report</h2>"
                    "<p>Thanks for helping improve Crumble Emulator! As of right now, you can submit a bug report in two ways:</p>"
                    "<p>1. <b>Using the Quick Report Form</b>. Best suited for quick reporting and those unfamiliar with GitHub.<br>"
                    "2. <b>Opening a GitHub issue on our repository <i>(requires free GitHub account)</i></b>. Best suited for detailed reports that get directly sent to us. By submitting directly on GitHub, you help us track and fix issues faster.</p>"
                    "<p><b>Regardless of the chosen option, we will try our best to keep you updated with the status of your report.</b></p>"
                    "<p><small>Issues may be organized by severity and not submission order. Submitting an issue does not guarantee developer action. Your form of contact, GitHub handle or email, will be kept as long as your issue is open within our repository. By reporting an issue you may be added to Crumble Emulator's credits by GitHub handle or preferred name (never email). You may request a copy of your data or a modification of the credits (if applicable) by sending an email to <a href='mailto:crumbleemulator@gmail.com'>crumbleemulator@gmail.com</a>"
        )
        
        main_layout.addWidget(viewer)

        report_form_button = QPushButton("Quick Report Form")
        #TODO: Make a form for this
        report_form_button.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://google.com")))
        github_issue_button = QPushButton("Create GitHub issue")
        github_issue_button.clicked.connect(self.open_github_issue)
        exit_button = QPushButton("Close")
        exit_button.clicked.connect(self.accept)
                
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(report_form_button)
        button_layout.addWidget(github_issue_button)
        button_layout.addWidget(exit_button)
        
        main_layout.addLayout(button_layout)

    def open_github_issue(self):
        report_template = (
            f"### Describe the bug\n"
            f"Please include a clear and concise description of what happened.\n\n"
            f"### Steps to reproduce the issue\n"
            f"1. \n2. \n[...]\n\n"
            f"### Expected behavior\n"
            f"Include a clear and concise description of what you expected to happen.\n"
            f"### System Information\n"
            f"- **Crumble Emulator Version:** {software_version}\n"
            f"- **OS Version:** {platform.system()} {platform.release()} ({platform.machine()})\n"
            f"- **Python Version:** {sys.version.split()[0]}\n"
            f"- **PySide6 Version:** {PySide6.__version__}\n"
            f"### Additional context\n"
            f"Add any other context or useful information about the problem here.\n"
        )

        parameters = urlencode({
            "title": "[Bug]: ",
            "labels": "Bug",
            "body": report_template,
        })

        QDesktopServices.openUrl(QUrl(f"https://github.com/Luka006y2/Crumble-Emulator/issues/new?{parameters}"))

class FeatureRequestDialogue(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Feature Request - Crumble Emulator")
        self.resize(600, 350)
        
        main_layout = QVBoxLayout(self)
        
        viewer = QTextBrowser()
        viewer.setOpenExternalLinks(True)
        viewer.setHtml("<h2>Feature Request</h2>"
                    "<p>Thanks for helping improve Crumble Emulator! As of right now, you can submit a feature request in two ways:</p>"
                    "<p>1. <b>Using the Quick Request Form</b>. Best suited for quick requests and those unfamiliar with GitHub.<br>"
                    "2. <b>Opening a GitHub issue on our repository <i>(requires free GitHub account)</i></b>. Best suited for detailed requests that get directly sent to us. By submitting directly on GitHub, you help us track and implement features faster.</p>"
                    "<p><b>Regardless of the chosen option, we will try our best to keep you updated with the status of your request.</b></p>"
                    "<p><small>Submitting a request does not guarantee developer action. Your form of contact, GitHub handle or email, will be kept as long as your request is open within our repository. By requesting a feature you may be added to Crumble Emulator's credits by GitHub handle or preferred name (never email). You may request a copy of your data or a modification of the credits (if applicable) by sending an email to <a href='mailto:crumbleemulator@gmail.com'>crumbleemulator@gmail.com</a>"
        )
        
        main_layout.addWidget(viewer)

        request_form_button = QPushButton("Quick Request Form")
        #TODO: Make a form for this
        request_form_button.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://google.com")))
        github_issue_button = QPushButton("Create GitHub issue")
        github_issue_button.clicked.connect(self.open_github_issue)
        exit_button = QPushButton("Close")
        exit_button.clicked.connect(self.accept)
                
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(request_form_button)
        button_layout.addWidget(github_issue_button)
        button_layout.addWidget(exit_button)
        
        main_layout.addLayout(button_layout)

    def open_github_issue(self):
        request_template = (
            f"### Motivation\n"
            f"Is your feature request related to a problem? If so, please describe it.\n"
            f"### Describe the solution you'd like\n"
            f"Please provide a clear and concise description of what you want to happen. Include any examples (if any) here\n"
            f"### Describe alternatives you've considered\n"
            f"Please include a clear and concise description of any alternative solutions or features you've considered.\n"
            f"### Additional context\n"
            f"Add any other context or screenshots about the feature request here.\n"
        )

        parameters = urlencode({
            "title": "[Feature]: ",
            "labels": "Feature",
            "body": request_template,
        })

        QDesktopServices.openUrl(QUrl(f"https://github.com/Luka006y2/Crumble-Emulator/issues/new?{parameters}"))
        
class GearImage(QGraphicsPixmapItem):
    def __init__(self, pixmap, clock: Clock, motor: emulator.objects.Motor, parent=None):
        super().__init__(pixmap, parent)
        self.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
        self.setTransformOriginPoint(self.boundingRect().center())
        self.setScale(0.35)
        self.setZValue(255.0)
        self.clock = clock
        self.motor = motor
        
        self.angular_speed = 0
        
        self.angle = 0.0
        
    def update_rotation(self, delta_time):
        self.angle = (self.angle + self.angular_speed * delta_time) % 360

        self.setRotation(self.angle)
    
    def update_speed(self):
        if self.motor.state.action == emulator.objects.MotorAction.FORWARD:
            self.angular_speed = self.motor.state.speed
            return
        if self.motor.state.action == emulator.objects.MotorAction.REVERSE:
            self.angular_speed = -self.motor.state.speed
            return
        self.angular_speed = 0
    
    #TODO: Check this works and I forgot nothing
    def delete(self):
        self.scene
        self.clock.tick.disconnect(self.update_rotation)
        logger.debug("Object deleted: GearImage (%s)", self)
        
class PortItem(QGraphicsEllipseItem):
    def __init__(self, port: emulator.objects.Port, parent=None):
        super().__init__(-12.5, -12.5, 25, 25, parent)
        
        self.port = port
        self.setPen(QPen(Qt.GlobalColor.red, 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))

class CableItem(QGraphicsLineItem):
    def __init__(self, start, end, start_port: PortItem, end_port: PortItem):
        super().__init__(QLineF(start, end))
        self.start_port = start_port
        self.end_port = end_port

        self.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))

    def set_end(self, end):
        line = self.line()
        line.setP2(end)
        self.setLine(line)
    
    def can_connect(self, end_port: emulator.objects.Port) -> bool:
        return self.start_port.can_connect(end_port)

class BoardItem(QGraphicsPixmapItem):
    def __init__(self, board: emulator.objects.BoardClass, pixmap, parent=None):
        super().__init__(pixmap, parent)

        self.board = board
        self.ports = {}
        self.create_ports()

    def create_ports(self):
        RAW_POSITIONS = [QPointF(38, 135), QPointF(38, 180), QPointF(168, 180), QPointF(168, 135), QPointF(38, 40), QPointF(38, 85),
                         QPointF(168, 40), QPointF(168, 85), QPointF(38, 230), QPointF(168, 230), QPointF(38, 275), QPointF(168, 275)]
        PORT_POSITIONS = dict(zip(self.board._ports.values(), RAW_POSITIONS))
        
        for emulator_port, position in PORT_POSITIONS.items():
            visual_port = PortItem(emulator_port, self)
            visual_port.setPos(position)
            self.ports[emulator_port] = visual_port

#TODO: Motor could actually add itself onto the scene...
#TODO: Get self.motor into the runtime_context, reference SAME object
class MotorItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, gear_pixmap, scene, clock: Clock, parent=None):
        super().__init__(pixmap, parent)
        self.gear_pixmap = gear_pixmap
        self.scene = scene
        self.clock = clock
        self.motor = emulator.objects.Motor()#state=emulator.objects.MotorState(emulator.objects.MotorAction.FORWARD, 50))
        
        self.can_run = False
        
        self.ports = {}
        self.create_ports()
        self.create_gear()
        self.clock.tick.connect(self.on_tick)
    PORT_POSITIONS = {
        emulator.objects.Port("MOTOR_POSITIVE", emulator.objects.PortType.MOTOR_POSITIVE, emulator.objects.DigitalState.HI): QPointF(180, 30),
        emulator.objects.Port("MOTOR_NEGATIVE", emulator.objects.PortType.MOTOR_NEGATIVE, emulator.objects.DigitalState.LO): QPointF(180,95),
    }
    
    def create_ports(self):
        for emulator_port, position in self.PORT_POSITIONS.items():
            visual_port = PortItem(emulator_port, self)
            visual_port.setPos(position)
            self.ports[emulator_port] = visual_port
    
    def create_gear(self):
        self.gear = GearImage(self.gear_pixmap, self.clock, self.motor)
        self.gear.setPos(QPointF(330, 180))
        self.scene.addItem(self.gear)
    
    def on_tick(self, delta_time):
        #Not sure if this counts as slow, considerate, busy wait
        if self.can_run and self.motor.state:
            self.gear.update_speed()
            self.gear.update_rotation(delta_time)
            return
        return
        #TODO: Consider slowing down
    
    def delete(self):
        self.gear.delete()
        self.scene.removeItem(self.gear)
        self.scene.removeItem(self)
        logger.debug("Object deleted: MotorItem (%s)", self)
        #TODO: Heard I must disconnect from clock before deleting