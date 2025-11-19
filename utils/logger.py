import logging
from pathlib import Path
from datetime import datetime
import re
from dataclasses import dataclass

"""
logger.py - Generic logger setup. Can be called by any application and setup a logfile 
for that application.
"""

@dataclass
class TestSession:
    logger: logging.Logger
    directory: Path
    instruments: dict

def _setup_logger(
    name: str = "default_app",
    log_directory: str | Path = r"C:\Santec Data",
    log_file: str | Path = "default_log",
) -> logging.Logger:
    
    #Add the app name to the directory path
    log_directory = Path(log_directory) / name / log_file

    #Add a timestamp to the file name
    timestamp = datetime.now().strftime("%m%d%Y-%H%M%S%p")
    log_file = f"{log_file}_{timestamp}.log"

    #Combine file and directory to create the final path
    log_path = log_directory / log_file

    #Make sure the application directory exists
    log_directory.mkdir(parents=True,exist_ok=True)

    #start fresh loggers
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    #Start the logger
    logger=logging.getLogger(name)
    logger.setLevel(logging.DEBUG) #Lowest level to log
    
    #Setup file handler (log everything)
    file_handler = logging.FileHandler(log_path,mode="a",encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(file_formatter)

    #Setup console messages (only INFO and above)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter("%(asctime)s - %(message)s")
    console_handler.setFormatter(console_formatter)

    #Add the handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logging.getLogger("pyvisa").setLevel(logging.WARNING)
    logger.info(f"Started new logging session for {name}")
    logger.info(f"Logging to file:{log_path}")

    #Set the logger directory
    logger.log_dir = log_directory

    return logger

#Create a TestSession dataclass and return the object
def start_session(app_name:str, log_name:str) -> TestSession:
    logger = _setup_logger(name=app_name, log_file=log_name)

    return TestSession(logger=logger,directory=logger.log_dir,instruments={})
