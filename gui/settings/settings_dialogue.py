# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from PySide6.QtWidgets import QDialog, QVBoxLayout, QTabWidget, QWidget, QFormLayout, QCheckBox, QComboBox, QPushButton, QHBoxLayout, QLabel, QApplication, QTextBrowser, QInputDialog, QLineEdit, QSpinBox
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
    
    def _create_checkbox(self, name: str, is_checked: bool, socket, layout: QFormLayout) -> None:
        checkbox = QCheckBox()
        checkbox.setChecked(is_checked)
        checkbox.toggled.connect(socket)
        layout.addRow(name, checkbox)
        
    def _create_dropdown(self, name: str, items: list, def_text: str, socket, layout: QFormLayout) -> None:
        dropdown = QComboBox()
        dropdown.addItems(items)
        dropdown.setCurrentText(def_text)
        dropdown.textActivated.connect(socket)
        layout.addRow(name, dropdown)
        
    def _create_text_input(self, name: str, def_text: str, socket, layout: QFormLayout) -> None:
        input_field = QLineEdit(def_text)
        input_field.returnPressed.connect(self.setFocus)
        input_field.editingFinished.connect(lambda: socket(input_field.text()))
        layout.addRow(name, input_field)
    
    def _create_integer_input(self, name: str, def_int: int, min_value: int, max_value: int, socket, layout: QFormLayout) -> None:
        input_field = QSpinBox()
        input_field.setRange(min_value, max_value)
        input_field.setValue(def_int)
        input_field.returnPressed.connect(self.setFocus)
        input_field.editingFinished.connect(lambda: socket(input_field.value()))
        layout.addRow(name, input_field)
        
    def create_general_tab(self) -> None:
        layout = QFormLayout(self.general_tab)
        
        self._create_checkbox("INOP: Remember window size on exit", self.settings._remember_window_size, self.settings.set_remember_window_size, layout)
    
    def create_appearance_tab(self) -> None:
        layout = QFormLayout(self.appearance_tab)
        #layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.FieldsStayAtSizeHint)
        
        self._create_dropdown("Theme", ["System", "Light", "Dark"], self.settings._theme.capitalize(), self.settings.set_theme, layout)
        
    def create_advanced_tab(self) -> None:
        layout = QFormLayout(self.advanced_tab)
        
        self._create_checkbox("Show FPS counter", self.settings._show_fps_counter, self.settings.set_show_fps_counter, layout)
        self._create_integer_input("Target framerate", self.settings._target_framerate, 1, 999, self.settings.set_target_framerate, layout)
        self._create_dropdown("Log level", ["NOTSET", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "FATAL"], self.settings._log_level.upper(), self.settings.set_log_level, layout)
        self._create_text_input("Log format", self.settings._log_format, self.settings.set_log_format, layout)
        self._create_text_input("Log date format", self.settings._log_date_format, self.settings.set_log_date_format, layout)
        self._create_checkbox("Logs use UTC timestamps", self.settings._log_use_utc, self.settings.set_log_use_utc, layout)
        self._create_integer_input("Log file max bytes", self.settings._log_max_bytes, 0, 999999999, self.settings.set_log_max_bytes, layout)
        self._create_integer_input("Log file backup count", self.settings._log_backup_count, 0, 999999999, self.settings.set_log_backup_count, layout)
        self._create_text_input("Log file encoding", self.settings._log_encoding, self.settings.set_log_encoding, layout)
        