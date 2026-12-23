# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from PySide6.QtCore import Signal, QObject, QSettings

class SettingsManager(QObject):
    theme_changed = Signal(str)
    show_fps_counter_changed = Signal(bool)
    
    def __init__(self):
        super().__init__()
        
        self._settings = QSettings("LUKA_DEBUG", "CRUMBLE EMULATOR")
        self._theme = self._settings.value("appearance/theme", "system", str)
        self._remember_window_size = self._settings.value("appearance/remember_window_size", True, bool)
        self._show_fps_counter = self._settings.value("advanced/show_fps_counter", False, bool)
        
    @property
    def get_theme(self):
        return self._theme
    
    def set_theme(self, value: str):
        lower_value = value.lower()
        if lower_value not in ("light", "dark", "system"):
            return
        
        if self._theme == lower_value:
            return

        self._theme = lower_value
        self._settings.setValue("appearance/theme", lower_value)
        self.theme_changed.emit(lower_value)
    
    @property
    def get_remember_window_size(self):
        return self._remember_window_size
    
    def set_remember_window_size(self, value: bool):
        if self._remember_window_size == value:
            return
        
        self._remember_window_size = value
        self._settings.setValue("appearance/remember_window_size", value)
        #See if I want a signal here or not
    
    @property
    def get_show_fps_counter(self):
        return self._show_fps_counter
    
    def set_show_fps_counter(self, value: bool):
        if self._show_fps_counter == value:
            return
        self._show_fps_counter = value
        self._settings.setValue("advanced/show_fps_counter", value)
        self.show_fps_counter_changed.emit(value)