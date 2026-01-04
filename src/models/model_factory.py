"""
模型工厂类
"""

from typing import Dict, Type, Optional
from .base import BaseModel
from .user_cf import UserCFModel
from .item_cf import ItemCFModel
from .popularity import PopularityModel
from .newest import NewestModel


class ModelFactory:
    """模型工厂类，用于创建各类推荐模型"""
    
    _models: Dict[str, Type[BaseModel]] = {
        'user_cf': UserCFModel,
        'item_cf': ItemCFModel,
        'popularity': PopularityModel,
        'newest': NewestModel,
    }
    
    @classmethod
    def create_model(cls, model_type: str, 
                    **kwargs) -> BaseModel:
        """创建推荐模型"""
        model_class = cls._models.get(model_type)
        if model_class is None:
            raise ValueError(f"Unknown model type: {model_type}")
        return model_class(**kwargs)
    
    @classmethod
    def register_model(cls, model_type: str, model_class: Type[BaseModel]) -> None:
        """注册新模型类型"""
        cls._models[model_type] = model_class
    
    @classmethod
    def get_available_models(cls) -> list:
        """获取可用的模型类型"""
        return list(cls._models.keys())
