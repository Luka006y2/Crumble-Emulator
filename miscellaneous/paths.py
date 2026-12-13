from pathlib import Path

# ============================================================
# Project
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent



EMULATOR_DIR = PROJECT_DIR / "emulator"
GUI_DIR = PROJECT_DIR / "gui"
ASSETS_DIR = GUI_DIR / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
MISCELLANEOUS_DIR = PROJECT_DIR / "miscellaneous"

# PROGRAMS_DIR = PROJECT_DIR / "programs"
EMULATOR_PYCACHE = EMULATOR_DIR / "__pycache__"
EMULATOR_INIT = EMULATOR_DIR / "__init__.py"
EMULATOR_MAIN = EMULATOR_DIR / "emulator_main.py"
EMULATOR_FILE_PROCESS = EMULATOR_DIR / "file_process.py"
EMULATOR_FILE_SELECT = EMULATOR_DIR / "file_select.py"
EMULATOR_OBJECTS = EMULATOR_DIR / "objects.py"
EMULATOR_PARSERS = EMULATOR_DIR / "parsers.py"

GUI_PYCACHE = GUI_DIR / "__pycache__"
GUI_INIT = GUI_DIR / "__init__.py"
GUI_MAIN = GUI_DIR / "gui_main.py"
GUI_OBJECTS = GUI_DIR / "objects.py"
GUI_SIMULATION_VIEW = GUI_DIR / "simulation_view.py"

MISC_PYCACHE = MISCELLANEOUS_DIR / "__pycache__"
MISC_INIT = MISCELLANEOUS_DIR / "__init__.py"
LOGS_FILE = MISCELLANEOUS_DIR / "logs.log"
PATHS_FILE = MISCELLANEOUS_DIR / "paths.py"
VALIDATION_SVC = MISCELLANEOUS_DIR / "validation.py"

BOARD_IMAGE = IMAGES_DIR / "crumble_board_temp.png"
MOTOR_IMAGE = IMAGES_DIR / "crumble_motor_temp.png"
RED_CABLE_HEAD_IMAGE = IMAGES_DIR / "crumble_red_cable_head_temp.png"
BLACK_CABLE_HEAD_IMAGE = IMAGES_DIR / "crumble_black_cable_head_temp.png"
GEAR_IMAGE = IMAGES_DIR / "gear.jpg"