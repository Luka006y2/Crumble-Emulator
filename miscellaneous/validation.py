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

logger = logging.getLogger("[VALIDATION_SVC]")

#Make it more open as I test other OS's, right now I can only ensure it works on Windows 11
def validate_os() -> None:
    if platform.system() != "Windows":
        logger.warning("Unsupported Operating System: %s. Errors are to be expected.", platform.system())
    
    if platform.win32_ver()[0] != "11":
        logger.warning("Unsupported Windows version: %s. Errors are to be expected.", platform.win32_ver()[0])
    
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
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError(
                "Required directory does not exist: '%s'.", asset
            )

        logger.debug("Verification completed for asset: '%s'.", asset)
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
        
    logger.info("Root directory validation completed ('%s').", PROJECT_DIR)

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
        logger.warning("Found %d unexpected file(s) within directory '%s'.", (file_count - (len(required_assets) + len(optional_assets))), EMULATOR_DIR)
        logger.debug("Amount of files found: %d.", file_count)
        logger.debug("Amount of expected files: %d.", ((len(required_assets)) + len(optional_assets)))
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError
        logger.debug("Verification completed for asset: '%s'.", asset)
        
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
            
    logger.info("Asset validation completed within directory: '%s'.", EMULATOR_DIR)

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
    if file_count > (len(required_assets) + len(optional_assets)):
        logger.warning("Found %d unexpected file(s) within directory '%s'.", (file_count - (len(required_assets) + len(optional_assets))), GUI_DIR)
        logger.debug("Amount of files found: %d.", file_count)
        logger.debug("Amount of expected files: %d.", len(required_assets) + len(optional_assets))
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    logger.info("Asset validation completed within directory: '%s'.", GUI_DIR)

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
        logger.warning("Found %d unexpected file(s) within directory '%s'.", (file_count - len(required_assets)), IMAGES_DIR)
        logger.debug("Amount of files found: %d.", file_count)
        logger.debug("Amount of expected files: %d.", len(required_assets))
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError
        
        if not asset.is_file():
            raise FileNotFoundError(
                f"Expected a file, but found '{asset}'."
            )
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    logger.info("Asset validation completed within directory: '%s'.", IMAGES_DIR)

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
        logger.warning("Found %d unexpected file(s) within directory '%s'.", (file_count - (len(required_assets) + len(optional_assets))), IMAGES_DIR)
        logger.debug("Amount of files found: %d.", file_count)
        logger.debug("Amount of expected files: %d.", len(required_assets))
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    logger.info("Asset validation completed within directory: '%s'.", SETTINGS_DIR)

def validate_miscellaneous_assets() -> None:
    required_assets = [
        PATHS_FILE,
        VALIDATION_SVC,
        LOGS_CONFIG,
        BOOTSTRAP,
    ]
    
    optional_assets = [
        MISC_PYCACHE,
        MISC_INIT,
        LOGS_FILE,
    ]
    
    file_count = len(os.listdir(MISCELLANEOUS_DIR))
    if file_count > len(required_assets) + len(optional_assets):
        logger.warning("Found %d unexpected file(s) within directory '%s'.", (file_count - (len(required_assets) + len(optional_assets))), MISCELLANEOUS_DIR)
        logger.debug("Amount of files found: %d.", file_count)
        logger.debug("Amount of expected files: %d.", (len(required_assets) + len(optional_assets)))
    
    for asset in required_assets:
        if not asset.exists():
            logger.critical("Required asset was not found: '%s'.", asset)
            raise FileNotFoundError
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
    
    logger.info("Asset validation completed within directory: '%s'.", MISCELLANEOUS_DIR)

def validate_appdata_dir() -> None:
    optional_assets = [
        LOGS_DIR,
    ]
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)

def validate_logs_dir() -> None:
    optional_assets = [
        LOGS_FILE,
    ]
    
    for asset in optional_assets:
        if not asset.exists():
            logger.warning("Optional asset was not found and will attempt to regenerate: '%s'.", asset)
        logger.debug("Verification completed for asset: '%s'.", asset)
#TODO: A critical missing file shouldn't immediately stop everything: instead, everything is checked (for other missing files), THEN stopped
def validate() -> None:
    validate_os()
    validate_root_dir()
    validate_emulator_assets()
    validate_gui_assets()
    validate_image_assets()
    validate_miscellaneous_assets()