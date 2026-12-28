# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import logging
import sys
from PySide6.QtWidgets import QApplication
from emulator import emulator_main
from gui import gui_main
from gui.settings.settings_manager import SettingsManager
from miscellaneous.bootstrap import run
import miscellaneous.validation as vl

def main_emulator_init(path):
    return emulator_main.main(path)

def main():
    settings = SettingsManager()
    cli_args = run(settings)
    logger = logging.getLogger("[MAIN]")
    logger.info("CRUMBLE EMULATOR now starting. Validations in progress...")
    
    vl.validate()
    
    logger.info("Validations finished. Emulation engine starting")
    emulator_runtime_context = emulator_main.instantiate()
    logger.info("Emulator engine started. GUI starting")
    
    #Find how to fit these into gui_main.generate.gui(), won't work for some reason
    app = QApplication(sys.argv)
    app.setOrganizationName("Crumble_Emulator")
    app.setApplicationName("Crumble_Emulator")
    #gui_emulator = gui_main.Emulator(emulator_runtime_context)
    window = gui_main.MainWindow(emulator_runtime_context, settings)
    window.showMaximized()
    app.exec()

if __name__ == "__main__":
    main()