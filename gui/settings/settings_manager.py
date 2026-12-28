# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import logging
from PySide6.QtCore import Signal, QObject, QSettings

class SettingsManager(QObject):
    theme_changed = Signal(str)
    show_fps_counter_changed = Signal(bool)
    target_framerate_changed = Signal(int)
    log_level_changed = Signal(str)
    log_format_changed = Signal(str)
    log_date_format_changed = Signal(str)
    log_use_utc_changed = Signal(bool)
    log_max_bytes_changed = Signal(int)
    log_backup_count_changed = Signal(int)
    log_encoding_changed = Signal(str)
    
    def __init__(self):
        super().__init__()
        
        self.logger = logging.getLogger("[SETTINGS_MANAGER]")
        
        self._settings = QSettings("CRUMBLE_EMULATOR", "CRUMBLE_EMULATOR")  #Shouldn't need this, just in case
        self._theme = self._settings.value("appearance/theme", "system", str)
        
        self._remember_window_size = self._settings.value("appearance/remember_window_size", True, bool)
        
        self._show_fps_counter = self._settings.value("advanced/show_fps_counter", False, bool)
        self._target_framerate = self._settings.value("advanced/target_framerate", 60, int)
        self._log_level = self._settings.value("advanced/log_level", "WARNING", str)
        self._log_format = self._settings.value("advanced/log_format", "[%(levelname)s] %(pathname)s on line %(lineno)d @ %(asctime)s (UTC): %(message)s", str)
        self._log_use_utc = self._settings.value("advanced/log_use_utc", True, bool)    #TODO: Allow for "timezone" changes
        self._log_date_format = self._settings.value("advanced/log_date_format", "%Y-%m-%dT%H:%M:%S", str)
        self._log_max_bytes = self._settings.value("advanced/log_max_bytes", 5242880, int)
        self._log_backup_count = self._settings.value("advanced/log_backup_count", 5, int)
        self._log_encoding = self._settings.value("advanced/log_encoding", "UTF-8", str)
        
    @property
    def get_theme(self) -> str:
        return self._theme
    
    def set_theme(self, value: str) -> None:
        lower_value = value.lower()
        if lower_value not in ("light", "dark", "system"):
            return
        
        if self._theme == lower_value:
            return

        self._theme = lower_value
        self._settings.setValue("appearance/theme", lower_value)
        self.theme_changed.emit(lower_value)
    
    @property
    def get_remember_window_size(self) -> bool:
        return self._remember_window_size
    
    def set_remember_window_size(self, value: bool) -> None:
        if self._remember_window_size == value:
            return
        
        self._remember_window_size = value
        self._settings.setValue("appearance/remember_window_size", value)
        #See if I want a signal here or not
    
    @property
    def get_show_fps_counter(self) -> bool:
        return self._show_fps_counter
    
    def set_show_fps_counter(self, value: bool) -> None:
        if self._show_fps_counter == value:
            return
        self._show_fps_counter = value
        self._settings.setValue("advanced/show_fps_counter", value)
        self.show_fps_counter_changed.emit(value)
    
    @property
    def get_target_framerate(self) -> int:
        return self._target_framerate
    
    def set_target_framerate(self, target_fps: int) -> None:
        if self._target_framerate == target_fps:
            return
        self._target_framerate = target_fps
        self._settings.setValue("advanced/target_framerate", target_fps)
        self.target_framerate_changed.emit(target_fps)
        self.logger.warning("Advanced setting has been modified: 'target_framerate'. New value: %d", target_fps)
        
    @property
    def get_log_level(self) -> str:
        return self._log_level

    def set_log_level(self, level: str) -> None:
        if self._log_level == level:
            return
        self._log_level = level
        self._settings.setValue("advanced/log_level", level)
        self.log_level_changed.emit(level)
        self.logger.warning("Advanced setting has been modified: 'log_level'. New value: %s", level)

    @property
    def get_log_format(self) -> str:
        return self._log_format

    def set_log_format(self, format: str) -> None:
        if self._log_format == format:
            return
        self._log_format = format
        self._settings.setValue("advanced/log_format", format)
        self.log_format_changed.emit(format)
        self.logger.warning("Advanced setting has been modified: 'log_format'. New value: %s", format)
        
    @property
    def get_log_date_format(self) -> str:
        return self._log_date_format

    def set_log_date_format(self, date_format: str) -> None:
        if self._log_date_format == date_format:
            return
        self._log_date_format = date_format
        self._settings.setValue("advanced/log_date_format", date_format)
        self.log_date_format_changed.emit(date_format)
        self.logger.warning("Advanced setting has been modified: 'log_date_format'. New value: %s", date_format)
        
    @property
    def get_log_use_utc(self) -> bool:
        return self._log_use_utc

    def set_log_use_utc(self, use_utc: bool) -> None:
        if self._log_use_utc == use_utc:
            return
        self._log_use_utc = use_utc
        self._settings.setValue("advanced/log_use_utc", use_utc)
        self.log_use_utc_changed.emit(use_utc)
        self.logger.warning("Advanced setting has been modified: 'log_use_utc'. New value: %s", use_utc)

#TODO: Limit what values user can insert on numerical inputs
    @property
    def get_log_max_bytes(self) -> int:
        return self._log_max_bytes

    def set_log_max_bytes(self, max_bytes: int) -> None:
        if self._log_max_bytes == max_bytes:
            return
        self._log_max_bytes = max_bytes
        self._settings.setValue("advanced/log_max_bytes", max_bytes)
        self.log_max_bytes_changed.emit(max_bytes)
        self.logger.warning("Advanced setting has been modified: 'log_max_bytes'. New value: %d", max_bytes)
    
    @property
    def get_log_backup_count(self) -> int:
        return self._log_backup_count

    def set_log_backup_count(self, backup_count: int) -> None:
        if self._log_backup_count == backup_count:
            return
        self._log_backup_count = backup_count
        self._settings.setValue("advanced/log_backup_count", backup_count)
        self.log_backup_count_changed.emit(backup_count)
        self.logger.warning("Advanced setting has been modified: 'log_backup_count'. New value: %d", backup_count)
    
    @property
    def get_log_encoding(self) -> str:
        return self._log_encoding

    def set_log_encoding(self, encoding: str) -> None:
        if self._log_encoding == encoding:
            return
        self._log_encoding = encoding
        self._settings.setValue("advanced/log_encoding", encoding)
        self.log_encoding_changed.emit(encoding)
        self.logger.warning("Advanced setting has been modified: 'log_encoding'. New value: %d", encoding)