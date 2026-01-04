"""
推荐器基类模块
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models import BaseModel


class BaseRecommender(ABC):
    """推荐器基类"""
    
    def __init__(self, name: str = "base_recommender"):
        self.name = name
        self.model = None
    
    @abstractmethod
    def get_recommendations(self, user_id: Optional[int], 
                           n: int) -> List[Dict]:
        """获取推荐结果"""
        pass
    
    @abstractmethod
    def set_model(self, model: 'BaseModel') -> None:
        """设置模型"""
        pass
    
    def update_model(self) -> None:
        """更新模型（可选实现）"""
        pass
