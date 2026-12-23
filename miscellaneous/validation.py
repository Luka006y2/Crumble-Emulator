# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from .paths import *#(        #'.' is an immedaite fix for it to work inside of Crumble/main.py

import os
import platform
import logging
import time

#Later change the log format to UTC
# formatter = logging.Formatter(
#     "[%(levelname)s] [%(name)s] @ %(asctime)s: %(message)s",
#     datefmt="%Y-%m-%d %H:%M:%S"
# )

# formatter.converter = time.gmtime

logger = logging.getLogger("[VALIDATION_SVC]")
logging.basicConfig(filename=LOGS_FILE, encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')
#TODO: Change later logging level back to WARNING when testing's done

#Make it more open as I test other OS's, right now I can only ensure it works on Windows 11
def validate_os() -> None:
    if platform.system() != "Windows":
        logger.critical(f"Unsupported Operating System: {platform.system()}.")
        raise OSError
    
    if platform.win32_ver()[0] != "11":
        logger.critical(f"Unsupported Windows version: {platform.win32_ver()[0]}.")
        raise OSError
    
    logger.info("OS Validation completed.")
        
#TODO: Can probably refactor validations and make the code more compact
#Rework whole exception messaging for all functions, evaluate whether to keep alongside logger
#TODO: Raise warning if more directories than expected
def validate_root_dir() -> None:
    required_assets = [
        EMULATOR_DIR,
        GUI_DIR,
        MISCELLANEOUS_DIR,
        GITIGNORE,
        LICENSE,
        ROOT_MAIN,
    ]
    
    optional_assets = [
        ROOT_PYCACHE,
        VSCODE_CONFIG,
        TESTS_DIR,
        ROOT_INIT
    ]

    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError(
                f"Required directory does not exist: '{asset}'."
            )

        logger.debug(f"Verification completed for asset: '{asset}'.")
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning(f"Optional asset was not found and will attempt to regenerate: '{asset}'.")
        logger.debug(f"Verification completed for asset: '{asset}'")
        
    logger.info(f"Root directory validation completed ('{PROJECT_DIR}').")

def validate_emulator_assets() -> None:
    required_assets = [
        EMULATOR_MAIN,
        EMULATOR_FILE_PROCESS,
        EMULATOR_FILE_SELECT,
        EMULATOR_OBJECTS,
        EMULATOR_PARSERS,
    ]
    
    optional_assets = [
        EMULATOR_PYCACHE,
        EMULATOR_INIT,
    ]
    
    file_count = len(os.listdir(EMULATOR_DIR))
    if file_count > (len(required_assets) + len(optional_assets)):
        logger.warning(f"Found {file_count - (len(required_assets) + len(optional_assets))} unexpected file(s) within directory '{EMULATOR_DIR}'.")
        logger.debug(f"Amount of files found: {file_count}")
        logger.debug(f"Amount of expected files: {len(required_assets) + len(optional_assets)}")
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError
        logger.debug(f"Verification completed for asset: '{asset}'")
        
    for asset in optional_assets:
        if not asset.exists():
            logger.warning(f"Optional asset was not found and will attempt to regenerate: '{asset}'.")
        logger.debug(f"Verification completed for asset: '{asset}'")
            
    logger.info(f"Asset validation completed within directory: '{EMULATOR_DIR}'.")

def validate_gui_assets() -> None:
    required_assets = [
        GUI_MAIN,
        GUI_OBJECTS,
        GUI_SIMULATION_VIEW,
        ASSETS_DIR,
        SETTINGS_DIR,
    ]
    
    optional_assets = [
        GUI_PYCACHE,
        GUI_INIT,
    ]
    
    file_count = len(os.listdir(GUI_DIR))
    if file_count > (len(required_assets) + len(optional_assets) + 1):      #+1 for assets DIR
        logger.warning(f"Found {file_count - (len(required_assets) + len(optional_assets) + 1)} unexpected file(s) within directory '{GUI_DIR}'.")
        logger.debug(f"Amount of files found: {file_count}")
        logger.debug(f"Amount of expected files: {len(required_assets) + len(optional_assets) + 1}")
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning(f"Optional asset was not found and will attempt to regenerate: '{asset}'.")
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    logger.info(f"Asset validation completed within directory: '{GUI_DIR}'.")

def validate_image_assets() -> None:
    required_assets = [
        BOARD_IMAGE,
        MOTOR_IMAGE,
        RED_CABLE_HEAD_IMAGE,
        BLACK_CABLE_HEAD_IMAGE,
        GEAR_IMAGE,
    ]

    file_count = len(os.listdir(IMAGES_DIR))
    if file_count > len(required_assets):
        logger.warning(f"Found {file_count - len(required_assets)} unexpected file(s) within directory '{IMAGES_DIR}'.")
        logger.debug(f"Amount of files found: {file_count}")
        logger.debug(f"Amount of expected files: {len(required_assets)}")
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError
        
        if not asset.is_file():
            raise FileNotFoundError(
                f"Expected a file, but found '{asset}'."
            )
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    logger.info(f"Asset validation completed within directory: '{IMAGES_DIR}'.")

def validate_settings_assets() -> None:
    required_assets = [
        SETTINGS_DIALOGUE,
        SETTINGS_MANAGER,
    ]
    
    optional_assets = [
        SETTINGS_INIT,
        SETTINGS_PYCACHE,
    ]
    
    file_count = len(os.listdir(SETTINGS_DIR))
    if file_count > len(required_assets) + len(optional_assets):
        logger.warning(f"Found {file_count - (len(required_assets) + len(optional_assets))} unexpected file(s) within directory '{IMAGES_DIR}'.")
        logger.debug(f"Amount of files found: {file_count}")
        logger.debug(f"Amount of expected files: {len(required_assets)}")
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning(f"Optional asset was not found and will attempt to regenerate: '{asset}'.")
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    logger.info(f"Asset validation completed within directory: '{SETTINGS_DIR}'.")

def validate_miscellaneous_assets() -> None:
    required_assets = [
        PATHS_FILE,
        VALIDATION_SVC,
    ]
    
    optional_assets = [
        MISC_PYCACHE,
        MISC_INIT,
        LOGS_FILE,
    ]
    
    file_count = len(os.listdir(MISCELLANEOUS_DIR))
    if file_count > len(required_assets) + len(optional_assets):
        logger.warning(f"Found {file_count - (len(required_assets) + len(optional_assets))} unexpected file(s) within directory '{MISCELLANEOUS_DIR}'.")
        logger.debug(f"Amount of files found: {file_count}")
        logger.debug(f"Amount of expected files: {len(required_assets) + len(optional_assets) + 1}")
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical(f"Required asset was not found: '{asset}'.")
            raise FileNotFoundError
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning(f"Optional asset was not found and will attempt to regenerate: '{asset}'.")
        logger.debug(f"Verification completed for asset: '{asset}'")
    
    logger.info(f"Asset validation completed within directory: '{MISCELLANEOUS_DIR}'.")
        
#TODO: A critical missing file doesn't immediately stop everything: instead, everything is checked (for other missing files), THEN stopped
def validate() -> None:
    validate_os()
    validate_root_dir()
    validate_emulator_assets()
    validate_gui_assets()
    validate_image_assets()
    validate_miscellaneous_assets()