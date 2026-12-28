import argparse
import miscellaneous.logs

def parse_cli_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Crumble_Emulator")
    parser.add_argument(
        "--safe-mode",
        action="store_true",
        help="Ignores most user configuration overrides and runs the program off defaults."
    )
    
    arguments, _ = parser.parse_known_args()
    return arguments

#TODO: If any errors arise, should leave a warning for the GUI to later show
def run(settings) -> argparse.Namespace:
    arguments = parse_cli_arguments()
    
    if arguments.safe_mode:
        logger = miscellaneous.logs.create_def_logger()
        logger.warning("Booted in safe mode. Logging configuration overriden.")
        return arguments
    
    #SettingsManager.
    try:
        logger = miscellaneous.logs.root_logger_init(
            level=settings.get_log_level,
            format=settings.get_log_format,
            date_format=settings.get_log_date_format,
            max_bytes=settings.get_log_max_bytes,
            backup_count=settings.get_log_backup_count,
            encoding=settings.get_log_encoding
        )
    except Exception as exc:
        logger = miscellaneous.logs.create_def_logger()
        logger.critical("Main logger failed to initialize, running on default root logger (%s)", exc)
    
    return arguments