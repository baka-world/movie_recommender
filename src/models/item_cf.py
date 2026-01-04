"""
电影协同过滤模型
"""

import numpy as np
import pandas as pd
from typing import List, Dict
from sklearn.metrics.pairwise import cosine_similarity
from .base import BaseModel


class ItemCFModel(BaseModel):
    """电影协同过滤模型"""
    
    def __init__(self, n_neighbors: int = 50, similarity: str = 'cosine'):
        super().__init__("ItemCF")
        self.n_neighbors = n_neighbors
        self.similarity = similarity
        self.rating_matrix = None
        self.item_similarity = None
        self.user_idx_map = {}
        self.idx_user_map = {}
        self.movie_idx_map = {}
        self.idx_movie_map = {}
    
    def fit(self, train_data: pd.DataFrame) -> None:
        """训练模型：构建电影相似度矩阵"""
        users = train_data['UserID'].unique()
        movies = train_data['MovieID'].unique()
        
        self.user_idx_map = {user: idx for idx, user in enumerate(users)}
        self.idx_user_map = {idx: user for user, idx in self.user_idx_map.items()}
        self.movie_idx_map = {movie: idx for idx, movie in enumerate(movies)}
        self.idx_movie_map = {idx: movie for movie, idx in self.movie_idx_map.items()}
        
        n_users = len(users)
        n_movies = len(movies)
        self.rating_matrix = np.zeros((n_users, n_movies))
        
        for _, row in train_data.iterrows():
            u_idx = self.user_idx_map[row['UserID']]
            m_idx = self.movie_idx_map[row['MovieID']]
            self.rating_matrix[u_idx][m_idx] = row['Rating']
        
        self.item_similarity = cosine_similarity(self.rating_matrix.T)
        self.is_fitted = True
    
    def predict(self, user_id: int, movie_id: int) -> float:
        """预测评分"""
        if not self.is_fitted:
            raise ValueError("Model not fitted yet")
        
        if user_id not in self.user_idx_map:
            return 3.0
        
        if movie_id not in self.movie_idx_map:
            return 3.0
        
        u_idx = self.user_idx_map[user_id]
        m_idx = self.movie_idx_map[movie_id]
        
        rated_movies = np.where(self.rating_matrix[u_idx] > 0)[0]
        
        if len(rated_movies) == 0:
            return 3.0
        
        weighted_sum = 0
        similarity_sum = 0
        
        for rated_idx in rated_movies:
            similarity = self.item_similarity[m_idx][rated_idx]
            weighted_sum += similarity * self.rating_matrix[u_idx][rated_idx]
            similarity_sum += abs(similarity)
        
        if similarity_sum == 0:
            return 3.0
        
        return weighted_sum / similarity_sum
    
    def recommend(self, user_id: int, n: int, 
                  exclude_known: bool = True) -> List[int]:
        """生成推荐列表"""
        if not self.is_fitted:
            raise ValueError("Model not fitted yet")
        
        if user_id not in self.user_idx_map:
            return []
        
        u_idx = self.user_idx_map[user_id]
        
        rated_movies = np.where(self.rating_matrix[u_idx] > 0)[0]
        
        if len(rated_movies) == 0:
            return []
        
        predictions = []
        
        for m_idx in range(self.rating_matrix.shape[1]):
            if exclude_known and self.rating_matrix[u_idx][m_idx] > 0:
                continue
            
            weighted_sum = 0
            similarity_sum = 0
            
            for rated_idx in rated_movies:
                similarity = self.item_similarity[m_idx][rated_idx]
                weighted_sum += similarity * self.rating_matrix[u_idx][rated_idx]
                similarity_sum += abs(similarity)
            
            if similarity_sum > 0:
                pred_rating = weighted_sum / similarity_sum
                predictions.append((m_idx, pred_rating))
        
        predictions.sort(key=lambda x: x[1], reverse=True)
        
        return [self.idx_movie_map[m_idx] for m_idx, _ in predictions[:n]]
    
    def get_similar_items(self, movie_id: int, n: int = 10) -> List[int]:
        """获取相似电影"""
        if not self.is_fitted or movie_id not in self.movie_idx_map:
            return []
        
        m_idx = self.movie_idx_map[movie_id]
        similarities = self.item_similarity[m_idx]
        
        similar_indices = np.argsort(similarities)[::-1][1:n+1]
        
        return [self.idx_movie_map[idx] for idx in similar_indices]
    
    def save(self, path: str) -> None:
        """保存模型"""
        import pickle
        with open(path, 'wb') as f:
            pickle.dump({
                'rating_matrix': self.rating_matrix,
                'item_similarity': self.item_similarity,
                'user_idx_map': self.user_idx_map,
                'idx_user_map': self.idx_user_map,
                'movie_idx_map': self.movie_idx_map,
                'idx_movie_map': self.idx_movie_map,
                'n_neighbors': self.n_neighbors,
            }, f)
    
    def load(self, path: str) -> None:
        """加载模型"""
        import pickle
        with open(path, 'rb') as f:
            data = pickle.load(f)
            self.rating_matrix = data['rating_matrix']
            self.item_similarity = data['item_similarity']
            self.user_idx_map = data['user_idx_map']
            self.idx_user_map = data['idx_user_map']
            self.movie_idx_map = data['movie_idx_map']
            self.idx_movie_map = data['idx_movie_map']
            self.n_neighbors = data['n_neighbors']
            self.is_fitted = True
