# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import miscellaneous.validation as vl
import miscellaneous.paths as pt
from emulator import emulator_main, file_process, objects
from PySide6.QtWidgets import QApplication
from gui import gui_main
import logging

import time

def main_emulator_init(path):
    return emulator_main.main(path)

def main():
    logger = logging.getLogger("[MAIN]")
    logging.basicConfig(filename=pt.LOGS_FILE, encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')
    logger.info("CRUMBLE EMULATOR now starting. Validations in progress...")
    
    vl.validate()
    
    logger.info("Validations finished. Emulation engine starting")
    emulator_runtime_context = emulator_main.instantiate()
    logger.info("Emulator engine started. GUI starting")
    
    #Find how to fit these into gui_main.generate.gui(), won't work for some reason
    app = QApplication([])
    gui_emulator = gui_main.Emulator(emulator_runtime_context)
    window = gui_main.MainWindow(emulator_runtime_context)
    window.file_selected.connect(lambda path: emulator_main.main(path, emulator_runtime_context))
    window.showMaximized()
    app.exec()
    
    #window.file_selected.connect(lambda path: emulator_main.main(path, emulator_runtime_context)

    gui_emulator.start()
    logger.info("Startup finished, CRUMBLE EMULATOR ready")
    
if __name__ == "__main__":
    main()