"""
模型基类模块
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
import pandas as pd
import numpy as np


class BaseModel(ABC):
    """推荐模型基类"""
    
    def __init__(self, model_name: str = "base_model"):
        self.model_name = model_name
        self.is_fitted = False
    
    @abstractmethod
    def fit(self, train_data: pd.DataFrame) -> None:
        """模型训练"""
        pass
    
    @abstractmethod
    def predict(self, user_id: int, movie_id: int) -> float:
        """预测评分"""
        pass
    
    @abstractmethod
    def recommend(self, user_id: int, n: int, 
                  exclude_known: bool = True) -> List[int]:
        """生成推荐列表"""
        pass
    
    @abstractmethod
    def save(self, path: str) -> None:
        """保存模型"""
        pass
    
    @abstractmethod
    def load(self, path: str) -> None:
        """加载模型"""
        pass
    
    def _validate_data(self, data: pd.DataFrame) -> bool:
        """验证数据格式"""
        required_columns = ['UserID', 'MovieID', 'Rating']
        return all(col in data.columns for col in required_columns)
