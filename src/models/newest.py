"""
新品推荐模型
"""

import pandas as pd
import numpy as np
from typing import List, Dict
from .base import BaseModel


class NewestModel(BaseModel):
    """新品推荐模型"""
    
    def __init__(self, recent_years: int = 5):
        super().__init__("Newest")
        self.recent_years = recent_years
        self.new_movies = None
        self.movies_data = None
    
    def fit(self, train_data: pd.DataFrame) -> None:
        """筛选近期电影"""
        from data import DataFactory
        loader = DataFactory.create_loader('ml-1m', 'data/ml-1m')
        self.movies_data = loader.load_movies()
        
        current_year = 2025
        recent_movies = self.movies_data[
            self.movies_data['Year'].apply(
                lambda x: x is not None and int(x) >= current_year - self.recent_years
            )
        ]
        
        recent_movies = recent_movies.copy()
        recent_movies['Year'] = recent_movies['Year'].astype(int)
        recent_movies['sort_key'] = recent_movies['Year'] * 100
        
        movie_avg_ratings = train_data.groupby('MovieID')['Rating'].mean().reset_index()
        recent_movies = recent_movies.merge(movie_avg_ratings, on='MovieID', how='left')
        recent_movies['Rating'] = recent_movies['Rating'].fillna(0)
        
        recent_movies['newest_score'] = (
            recent_movies['Year'] * 10 + 
            recent_movies['Rating']
        )
        
        self.new_movies = recent_movies.sort_values('newest_score', ascending=False)
        self.is_fitted = True
    
    def predict(self, user_id: int, movie_id: int) -> float:
        """新品推荐不使用预测评分"""
        return 3.0
    
    def recommend(self, user_id: int, n: int, 
                  exclude_known: bool = True) -> List[int]:
        """返回新品电影列表"""
        if not self.is_fitted:
            return []
        
        recommendations = self.new_movies['MovieID'].tolist()
        return recommendations[:n]
    
    def save(self, path: str) -> None:
        """保存模型"""
        import pickle
        with open(path, 'wb') as f:
            pickle.dump({
                'new_movies': self.new_movies,
                'recent_years': self.recent_years,
            }, f)
    
    def load(self, path: str) -> None:
        """加载模型"""
        import pickle
        with open(path, 'rb') as f:
            data = pickle.load(f)
            self.new_movies = data['new_movies']
            self.recent_years = data['recent_years']
            self.is_fitted = True
