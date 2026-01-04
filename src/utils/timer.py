"""
计时工具
"""

import time
from typing import Callable, Any


class Timer:
    """计时工具类"""
    
    def __init__(self):
        self.start_time = 0
        self.end_time = 0
        self.elapsed = 0
    
    def start(self) -> None:
        """开始计时"""
        self.start_time = time.time()
        self.elapsed = 0
    
    def stop(self) -> None:
        """停止计时"""
        self.end_time = time.time()
        self.elapsed = self.end_time - self.start_time
    
    def __enter__(self):
        """上下文管理器入口"""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.stop()
        return False
    
    def get_elapsed_time(self) -> float:
        """获取经过时间（秒）"""
        if self.start_time == 0:
            return 0
        if self.elapsed == 0:
            return time.time() - self.start_time
        return self.elapsed
    
    @staticmethod
    def time_function(func: Callable) -> Any:
        """函数计时装饰器"""
        def wrapper(*args, **kwargs):
            timer = Timer()
            with timer:
                result = func(*args, **kwargs)
            print(f"Function {func.__name__} took {timer.get_elapsed_time():.4f} seconds")
            return result
        return wrapper
