import emulator.file_select as fs
import sys
from PySide6.QtWidgets import (QMainWindow, QApplication, QWidget, QPushButton, QVBoxLayout, QCheckBox, QStatusBar,
                               QToolBar, QLabel, QGraphicsScene, QGraphicsView)

from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtCore import QSize, Qt, Signal, QObject
from enum import Enum, auto
from dataclasses import dataclass
from gui.simulation_view import SimulationView
import logging

#TODO: See if I can make filename = pt.LOGS_FILE, works fine otherwise
logger = logging.getLogger("[GUI_MAIN]")
logging.basicConfig(filename="logs.log", encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')

class EmulatorState(Enum):
    NO_FILE = auto()
    SETUP = auto()
    RUNNING = auto()

class Emulator(QObject):
    def __init__(self, runtime_context):
        super().__init__()
        self.state = EmulatorState.SETUP
        self.emulator_runtime_context = runtime_context
    
    state_changed = Signal(EmulatorState)
    
    def start(self):
        self.state = EmulatorState.RUNNING
        self.state_changed.emit(self.state)

    def pause(self):
        self.state = EmulatorState.SETUP
        self.state_changed.emit(self.state)

    def reset(self):
        self.state = EmulatorState.NO_FILE
        self.state_changed.emit(self.state)
    
    def get_state(self):
        #BREAKPOINT: Debug method, removal pending unless warranted otherwise
        return self.state

class MainWindow(QMainWindow):
    def __init__(self, runtime_context):
        super().__init__()

        self.emulator_runtime_context = runtime_context
        
        self.setWindowTitle("Crumble Emulator")
        
        menu = self.menuBar()
        menu.addSeparator()
        
        toolbar = QToolBar("toolbar")
        self.addToolBar(toolbar)
        toolbar.setMovable(False)
        toolbar.setFloatable(False)
        toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
        
        self.setStatusBar(QStatusBar(self))
        
        label = QLabel("Hello World!")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.simulation_view = SimulationView(self.emulator_runtime_context)
        self.simulation_view.status_message.connect(self.statusBar().showMessage)
        self.setCentralWidget(self.simulation_view) #BREAKPOINT: label is temporary, central widget will be changed

        #TODO: Leave it here for now
        logger.debug("Menu")
        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)
        open_action.setStatusTip("Open new Crumble file")
        open_action.setShortcut(QKeySequence.StandardKey.Open)#("Ctrl+o"))
        #toolbar.addAction(open_action)
        file_menu = menu.addMenu("&File")
        file_menu.addAction(open_action)
        
        #BREAKPOINT: Add keyboard shortcuts for these
        start_emulator_action = QAction("Start Emulator", self)
        start_emulator_action.triggered.connect(self.emulator_start)
        start_emulator_action.setStatusTip("Run Crumble code in the emulator")
        stop_emulator_action = QAction("Stop Emulator", self)
        stop_emulator_action.triggered.connect(self.emulator_stop)
        stop_emulator_action.setStatusTip("Stop the emulator")
        emulator_menu = menu.addMenu("&Emulator")
        emulator_menu.addAction(start_emulator_action)
        emulator_menu.addAction(stop_emulator_action)
        
        zoom_in_action = QAction("Zoom In", self)
        #zoom_in_action.setStatusTip("Zoom in")
        zoom_in_action.triggered.connect(self.zoom_in)
        zoom_in_action.setShortcut(QKeySequence.StandardKey.ZoomIn)#("Ctrl++"))
        zoom_out_action = QAction("Zoom Out", self)
        zoom_out_action.triggered.connect(self.zoom_out)
        zoom_out_action.setShortcut(QKeySequence.StandardKey.ZoomOut)#("Ctrl+-"))
        view_menu = menu.addMenu("&View")
        view_menu.addAction(zoom_in_action)
        view_menu.addAction(zoom_out_action)
        #BREAKPOINT: Fullscreen won't work: Fix it!
        fullscreen_action = QAction("Set Fullscreen", self)
        fullscreen_action.triggered.connect(self.fullscreen)
        fullscreen_action.setShortcut(QKeySequence.StandardKey.FullScreen)
        
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.open_settings)
        settings_action.setStatusTip("Open Crumble Emulator settings")
        settings_action.setShortcut(QKeySequence("Ctrl+,"))#+"))
        #toolbar.addAction(settings_action)
        settings_menu = menu.addMenu("&Settings")
        settings_menu.addAction(settings_action)
        
        #BREAKPOINT: Add keyboard shortcut
        bug_action = QAction("Report Bug", self)
        bug_action.triggered.connect(self.report_bug)
        bug_action.setStatusTip("Report a bug to the developer!")
        feedback_action = QAction("Feedback", self)
        feedback_action.triggered.connect(self.give_feedback)
        feedback_action.setStatusTip("Give feedback about Crumble Emulator")
        help_menu = menu.addMenu("&Help")
        help_menu.addAction(bug_action)
        help_menu.addAction(feedback_action)
        #BREAKPOINT: See how I can make this be in the right side of the menu, not with other actions

    #BREAKPOINT: Find out if this would work (given parent is NOT QObject)
    file_selected = Signal(str)
    
    def open_file(self):
        #global path         #Testing something
        logger.debug("Action has been triggered: 'open_file'.")
        #print("File opening")
        path = fs.main()
        self.file_selected.emit(path)
        self.statusBar().showMessage("Opening file...", 2000)
        logger.debug("Signal should have been triggered succesfully")
        #return path
            
    def emulator_start(self):
        logger.debug("Action has been triggered: 'emulator_start'.")
        pass
    
    def emulator_stop(self):
        logger.debug("Action has been triggered: 'emulator_stop'.")
        pass
    
    def zoom_in(self):
        logger.debug("Action has been triggered: 'zoom_in'.")
        self.simulation_view.setTransformationAnchor(SimulationView.ViewportAnchor.AnchorViewCenter)
        self.simulation_view.scale(1.12, 1.12)
        self.statusBar().showMessage("Succesfully zoomed in", 1000)
    
    def zoom_out(self):
        logger.debug("Action has been triggered: 'zoom_out'.")
        self.simulation_view.setTransformationAnchor(SimulationView.ViewportAnchor.AnchorViewCenter)
        self.simulation_view.scale(0.88, 0.88)
        self.statusBar().showMessage("Succesfully zoomed out", 1000)
    
    #BREAKPOINT: Fullscreen won't work: Fix it!
    def fullscreen(self):
        logger.debug("Action has been triggered: 'fullscreen'.")
        window.showFullScreen()
    
    def open_settings(self):
        logger.debug("Action has been triggered: 'open_settings'.")
        pass
    
    def report_bug(self):
        logger.debug("Action has been triggered: 'report_bug'.")
        pass
    
    def give_feedback(self):
        logger.debug("Action has been triggered: 'give_feedback'.")
        pass

#BREAKPOINT: Global is temporary fix, fix at some point
def generate_gui():     #Change later back to main()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.showMaximized()
    app.exec()
    return window

if __name__ == "__main__":
    #Find out why sys.argv is better here (if better)
    app = QApplication(sys.argv)
    window = MainWindow()
    window.showMaximized()
    app.exec()

