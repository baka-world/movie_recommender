"""
冷启动推荐器
"""

from typing import Dict, List, Optional
from .base import BaseRecommender
from models import BaseModel


class ColdStartRecommender(BaseRecommender):
    """冷启动推荐器"""
    
    def __init__(self, user_data=None, movie_data=None):
        super().__init__("ColdStartRecommender")
        self.user_data = user_data
        self.movie_data = movie_data
        self.popularity_recommender = None
    
    def set_model(self, model: BaseModel) -> None:
        """冷启动推荐器不使用模型"""
        self.popularity_recommender = model
    
    def get_recommendations(self, user_id: Optional[int], 
                           n: int) -> List[Dict]:
        """对于新用户，返回默认推荐"""
        if self.popularity_recommender:
            movie_ids = self.popularity_recommender.recommend(None, n)
            return [{'movie_id': mid, 'source': 'popularity'} for mid in movie_ids]
        return []
    
    def get_recommendations_by_features(self, user_features: Dict, 
                                        n: int) -> List[Dict]:
        """基于用户特征的推荐"""
        age_group = user_features.get('age_group', 'adult')
        gender = user_features.get('gender', 'unknown')
        
        movie_ids = self._get_demographic_recommendations(age_group, gender, n)
        
        return [{'movie_id': mid, 'source': 'demographic'} for mid in movie_ids]
    
    def _get_demographic_recommendations(self, age_group: str, 
                                         gender: str, n: int) -> List[int]:
        """根据人口统计特征获取推荐"""
        if self.popularity_recommender:
            return self.popularity_recommender.recommend(None, n)
        return []
