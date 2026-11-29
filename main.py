import miscellaneous.validation as vl
import miscellaneous.paths as pt
from emulator import emulator_main, file_process, objects
from PySide6.QtWidgets import QApplication
from gui import gui_main
import logging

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
    
    #window.file_selected.connect(lambda path: emulator_main.main(path, emulator_runtime_context))

    gui_emulator.start()
    logger.info("Startup finished, CRUMBLE EMULATOR ready")
    
    
    #---------
    
    # while True:
    #     if [0==0]:      #Placeholder condition, replace with file selected event from GUI. May perform busy wait
    #         main_emulator = emulator_main.main("C:/")     #Placeholder path, replace with event-provided information

if __name__ == "__main__":
    main()