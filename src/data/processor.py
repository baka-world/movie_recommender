"""
数据处理器实现
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
from sklearn.preprocessing import LabelEncoder, StandardScaler
from .base import DataProcessor


class RatingsProcessor(DataProcessor):
    """评分数据处理器"""
    
    def __init__(self):
        self.user_encoder = LabelEncoder()
        self.movie_encoder = LabelEncoder()
    
    def clean_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """数据清洗：处理缺失值和异常值"""
        data = data.dropna()
        data = data[(data['Rating'] >= 1) & (data['Rating'] <= 5)]
        return data
    
    def extract_features(self, data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """特征提取"""
        user_stats = data.groupby('UserID').agg({
            'Rating': ['count', 'mean', 'std'],
            'Timestamp': ['min', 'max']
        }).reset_index()
        user_stats.columns = ['UserID', 'rating_count', 'rating_mean', 
                            'rating_std', 'first_rating', 'last_rating']
        
        movie_stats = data.groupby('MovieID').agg({
            'Rating': ['count', 'mean'],
            'Timestamp': 'mean'
        }).reset_index()
        movie_stats.columns = ['MovieID', 'popularity', 'avg_rating', 
                             'recent_rating_time']
        
        return user_stats, movie_stats
    
    def transform_format(self, data: pd.DataFrame) -> pd.DataFrame:
        """格式转换：编码用户和电影ID"""
        data = data.copy()
        data['UserID_encoded'] = self.user_encoder.fit_transform(data['UserID'])
        data['MovieID_encoded'] = self.movie_encoder.fit_transform(data['MovieID'])
        return data
    
    def build_rating_matrix(self, data: pd.DataFrame) -> np.ndarray:
        """构建评分矩阵"""
        n_users = data['UserID_encoded'].max() + 1
        n_movies = data['MovieID_encoded'].max() + 1
        rating_matrix = np.zeros((n_users, n_movies))
        
        for _, row in data.iterrows():
            rating_matrix[row['UserID_encoded']][row['MovieID_encoded']] = row['Rating']
        
        return rating_matrix
