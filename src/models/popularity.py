"""
热门推荐模型
"""

import pandas as pd
import numpy as np
from typing import List, Dict
from datetime import datetime
from .base import BaseModel


class PopularityModel(BaseModel):
    """热门推荐模型"""
    
    def __init__(self, time_decay_factor: float = 0.1):
        super().__init__("Popularity")
        self.time_decay_factor = time_decay_factor
        self.movie_scores = None
        self.movies = None
    
    def fit(self, train_data: pd.DataFrame) -> None:
        """计算电影热度得分"""
        movie_stats = train_data.groupby('MovieID').agg({
            'Rating': ['count', 'mean'],
            'Timestamp': 'max'
        }).reset_index()
        movie_stats.columns = ['MovieID', 'rating_count', 'avg_rating', 'latest_timestamp']
        
        max_timestamp = train_data['Timestamp'].max()
        movie_stats['time_decay'] = np.exp(
            -self.time_decay_factor * (max_timestamp - movie_stats['latest_timestamp']) / 86400
        )
        
        movie_stats['popularity_score'] = (
            movie_stats['avg_rating'] * 
            np.log1p(movie_stats['rating_count']) * 
            movie_stats['time_decay']
        )
        
        self.movie_scores = movie_stats.sort_values('popularity_score', ascending=False)
        self.movies = train_data['MovieID'].unique()
        self.is_fitted = True
    
    def predict(self, user_id: int, movie_id: int) -> float:
        """返回电影的预计算热度得分"""
        if not self.is_fitted:
            return 3.0
        
        movie_data = self.movie_scores[self.movie_scores['MovieID'] == movie_id]
        if len(movie_data) == 0:
            return 3.0
        
        return movie_data['popularity_score'].values[0]
    
    def recommend(self, user_id: int, n: int, 
                  exclude_known: bool = True) -> List[int]:
        """返回热门电影列表"""
        if not self.is_fitted:
            return []
        
        recommendations = self.movie_scores['MovieID'].tolist()
        return recommendations[:n]
    
    def save(self, path: str) -> None:
        """保存模型"""
        import pickle
        with open(path, 'wb') as f:
            pickle.dump({
                'movie_scores': self.movie_scores,
                'time_decay_factor': self.time_decay_factor,
            }, f)
    
    def load(self, path: str) -> None:
        """加载模型"""
        import pickle
        with open(path, 'rb') as f:
            data = pickle.load(f)
            self.movie_scores = data['movie_scores']
            self.time_decay_factor = data['time_decay_factor']
            self.is_fitted = True
