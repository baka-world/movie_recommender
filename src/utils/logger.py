"""
日志工具
"""

import logging
from typing import Optional


class Logger:
    """日志工具类"""
    
    _instance = None
    _logger = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize_logger()
        return cls._instance
    
    def _initialize_logger(self, level: int = logging.INFO, 
                          log_file: Optional[str] = None):
        """初始化日志器"""
        self._logger = logging.getLogger('MovieRecommender')
        self._logger.setLevel(level)
        
        self._logger.handlers.clear()
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        self._logger.addHandler(console_handler)
        
        if log_file:
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(level)
            file_handler.setFormatter(formatter)
            self._logger.addHandler(file_handler)
    
    def info(self, message: str):
        """info级别日志"""
        self._logger.info(message)
    
    def warning(self, message: str):
        """warning级别日志"""
        self._logger.warning(message)
    
    def error(self, message: str):
        """error级别日志"""
        self._logger.error(message)
    
    def debug(self, message: str):
        """debug级别日志"""
        self._logger.debug(message)
