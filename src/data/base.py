"""
数据基类模块
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple
import pandas as pd
import numpy as np


class DataLoader(ABC):
    """数据加载器基类"""
    
    @abstractmethod
    def load_users(self) -> pd.DataFrame:
        """加载用户数据"""
        pass
    
    @abstractmethod
    def load_movies(self) -> pd.DataFrame:
        """加载电影数据"""
        pass
    
    @abstractmethod
    def load_ratings(self) -> pd.DataFrame:
        """加载评分数据"""
        pass
    
    @abstractmethod
    def load_posters(self) -> Dict[int, np.ndarray]:
        """加载电影海报数据"""
        pass


class DataProcessor(ABC):
    """数据处理器基类"""
    
    @abstractmethod
    def clean_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """数据清洗"""
        pass
    
    @abstractmethod
    def extract_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """特征提取"""
        pass
    
    @abstractmethod
    def transform_format(self, data: pd.DataFrame) -> pd.DataFrame:
        """格式转换"""
        pass
