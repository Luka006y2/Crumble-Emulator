# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from PySide6.QtWidgets import QDialog, QVBoxLayout, QTabWidget, QWidget, QFormLayout, QCheckBox, QComboBox, QPushButton, QHBoxLayout, QLabel, QApplication, QTextBrowser
from PySide6.QtCore import Qt

class SettingsDialogue(QDialog):
    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.settings = settings
        
        self.setWindowTitle("Settings")
        self.setMinimumWidth(450)
                
        self.tabs = QTabWidget()
        self.general_tab = QWidget()
        self.appearance_tab = QWidget()
        self.advanced_tab = QWidget()
        self.tabs.addTab(self.general_tab, "General")
        self.tabs.addTab(self.appearance_tab, "Appearance")
        self.tabs.addTab(self.advanced_tab, "Advanced")

        self.create_general_tab()
        self.create_appearance_tab()
        self.create_advanced_tab()
        
        exit_button = QPushButton("Close settings")
        exit_button.clicked.connect(self.accept)
        
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(exit_button)

        main_layout = QVBoxLayout(self)
        main_layout.addWidget(self.tabs)
        main_layout.addLayout(button_layout)
        
    def create_general_tab(self):
        layout = QFormLayout(self.general_tab)
        
        self.remember_size = QCheckBox()
        self.remember_size.setChecked(self.settings._remember_window_size)
        self.remember_size.toggled.connect(self.settings.set_remember_window_size)
        layout.addRow("INOP: Remember window size on exit", self.remember_size)
    
    def create_appearance_tab(self):
        layout = QFormLayout(self.appearance_tab)
        layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.FieldsStayAtSizeHint)
        
        #NOT WORKING, to fix tomorrow
        self.theme = QComboBox()
        self.theme.addItems(["System", "Light", "Dark"])
        self.theme.setCurrentText(self.settings._theme.capitalize())
        layout.addRow("Themee", self.theme)
        self.theme.textActivated.connect(self.settings.set_theme)
        
    def create_advanced_tab(self):
        layout = QFormLayout(self.advanced_tab)
        
        self.show_fps_counter = QCheckBox()
        self.show_fps_counter.setChecked(self.settings._show_fps_counter)
        self.show_fps_counter.toggled.connect(self.settings.set_show_fps_counter)
        layout.addRow("Show FPS counter", self.show_fps_counter)