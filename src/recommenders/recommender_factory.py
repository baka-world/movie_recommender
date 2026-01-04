"""
推荐器工厂类
"""

from typing import Dict, Type, Optional
from .base import BaseRecommender
from .hybrid import HybridRecommender
from .cold_start import ColdStartRecommender


class RecommenderFactory:
    """推荐器工厂类"""
    
    _recommenders: Dict[str, Type[BaseRecommender]] = {
        'hybrid': HybridRecommender,
        'cold_start': ColdStartRecommender,
    }
    
    @classmethod
    def create_recommender(cls, recommender_type: str, 
                          **kwargs) -> BaseRecommender:
        """创建推荐器"""
        recommender_class = cls._recommenders.get(recommender_type)
        if recommender_class is None:
            raise ValueError(f"Unknown recommender type: {recommender_type}")
        return recommender_class(**kwargs)
    
    @classmethod
    def register_recommender(cls, recommender_type: str, 
                            recommender_class: Type[BaseRecommender]) -> None:
        """注册新推荐器类型"""
        cls._recommenders[recommender_type] = recommender_class
    
    @classmethod
    def get_available_recommenders(cls) -> list:
        """获取可用的推荐器类型"""
        return list(cls._recommenders.keys())
