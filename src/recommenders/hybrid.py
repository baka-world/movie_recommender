"""
混合推荐器
"""

from typing import Dict, List, Optional, Tuple
from .base import BaseRecommender
from models import BaseModel


class HybridRecommender(BaseRecommender):
    """混合推荐器"""
    
    def __init__(self, popularity_weight: float = 0.2, 
                 newest_weight: float = 0.3, 
                 personalized_weight: float = 0.5):
        super().__init__("HybridRecommender")
        self.popularity_weight = popularity_weight
        self.newest_weight = newest_weight
        self.personalized_weight = personalized_weight
        self.popularity_recommender = None
        self.newest_recommender = None
        self.personalized_recommender = None
    
    def set_model(self, model: BaseModel, recommender_type: str) -> None:
        """设置各类型推荐器"""
        if recommender_type == 'popularity':
            self.popularity_recommender = model
        elif recommender_type == 'newest':
            self.newest_recommender = model
        elif recommender_type == 'personalized':
            self.personalized_recommender = model
    
    def set_recommenders(self, popularity, newest, personalized) -> None:
        """批量设置推荐器"""
        self.popularity_recommender = popularity
        self.newest_recommender = newest
        self.personalized_recommender = personalized
    
    def get_recommendations(self, user_id: Optional[int], 
                           n: int) -> List[Dict]:
        """获取混合推荐结果"""
        pop_n = max(1, int(n * self.popularity_weight))
        new_n = max(1, int(n * self.newest_weight))
        pers_n = n - pop_n - new_n
        
        pop_results = []
        new_results = []
        pers_results = []
        
        if self.popularity_recommender:
            pop_results = self.popularity_recommender.recommend(user_id, pop_n)
        if self.newest_recommender:
            new_results = self.newest_recommender.recommend(user_id, new_n)
        if self.personalized_recommender:
            pers_results = self.personalized_recommender.recommend(user_id, pers_n)
        
        return self.mix_recommendations(pop_results, new_results, pers_results, n)
    
    def mix_recommendations(self, pop_results: List[int], 
                           new_results: List[int],
                           pers_results: List[int], 
                           n: int) -> List[Dict]:
        """混合推荐结果"""
        combined = []
        seen = set()
        
        for movie_id in pers_results:
            if movie_id not in seen and len(combined) < n:
                combined.append({
                    'movie_id': movie_id,
                    'source': 'personalized'
                })
                seen.add(movie_id)
        
        for movie_id in pop_results:
            if movie_id not in seen and len(combined) < n:
                combined.append({
                    'movie_id': movie_id,
                    'source': 'popularity'
                })
                seen.add(movie_id)
        
        for movie_id in new_results:
            if movie_id not in seen and len(combined) < n:
                combined.append({
                    'movie_id': movie_id,
                    'source': 'newest'
                })
                seen.add(movie_id)
        
        return combined
