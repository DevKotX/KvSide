# Copyright (c) 2026 DevKotX
"""Libraries"""
from kvs.modules.filesenv import Data_Logcat_Path
import datetime as dt

"""Classes"""
class Logger:
    def __init__(self, session_name: str = "default", log_level: str = "INFO"):
        self.logfile_path = Data_Logcat_Path / f"Logcat_{session_name} ({dt.datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}).txt"
        self.log_level = log_level
    def log(self, message: str, level: str = "INFO"):
        if level == self.log_level:
            with open(self.logfile_path, "a") as logfile:
                logfile.write(f"[{dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] [{level}] {message}\n")