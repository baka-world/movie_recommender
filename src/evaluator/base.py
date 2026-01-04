"""
评估器基类模块
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
import numpy as np


class BaseEvaluator(ABC):
    """评估器基类"""
    
    def __init__(self, name: str = "base_evaluator"):
        self.name = name
    
    @abstractmethod
    def evaluate(self, predictions: np.ndarray, 
                ground_truth: np.ndarray) -> Dict:
        """执行评估"""
        pass
    
    @abstractmethod
    def get_metric_name(self) -> str:
        """获取评估指标名称"""
        pass
