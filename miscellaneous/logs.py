import logging
from logging.handlers import RotatingFileHandler
import time
from miscellaneous.paths import LOGS_FILE

DEFAULT_FORMAT = '[%(levelname)s] %(pathname)s on line %(lineno)d @ %(asctime)s (UTC): %(message)s'
DEFAULT_DATE_FORMAT = "%Y-%m-%dT%H:%M:%S"

def create_def_logger() -> logging.Logger:
    logging.basicConfig(
        filename=LOGS_FILE,
        encoding='UTF-8',
        level=logging.WARNING,
        format='[%(levelname)s] %(pathname)s on line %(lineno)d @ %(asctime)s (local): %(message)s',
        datefmt=DEFAULT_DATE_FORMAT,
        force=True,
    )
    
    return logging.getLogger("[BACKUP_LOGGER]")

def root_logger_init(
    level: str = "WARNING",
    format: str = DEFAULT_FORMAT,
    date_format: str = DEFAULT_DATE_FORMAT,
    max_bytes: int = 5242880,
    backup_count: int = 5,
    encoding: str = "UTF-8",
    timezone: str = "GMT",      #Gotta work on this last timezone one
    ) -> logging.Logger:

    formatter = logging.Formatter(fmt=format, datefmt=date_format)
    dummy = logging.LogRecord(
        name="logger_validation",
        level=logging.DEBUG,
        pathname="",
        lineno=0,
        msg="test",
        args=(),
        exc_info=None
    )
    formatter.format(dummy)
    
    handler = RotatingFileHandler(
        LOGS_FILE,          #Not sure if I should allow the user to change the logs file location
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding=encoding
    )

    formatter.converter = time.gmtime

    handler.setFormatter(formatter)

    logging.basicConfig(
        level=level,
        handlers=[handler],
        force=True
    )
    
    return logging.getLogger()