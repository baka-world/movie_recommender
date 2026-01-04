"""
评估器工厂类
"""

from typing import Dict, Type
from .base import BaseEvaluator
from .accuracy import AccuracyEvaluator
from .diversity import DiversityEvaluator


class EvaluatorFactory:
    """评估器工厂类"""
    
    _evaluators: Dict[str, Type[BaseEvaluator]] = {
        'accuracy': AccuracyEvaluator,
        'diversity': DiversityEvaluator,
    }
    
    @classmethod
    def create_evaluator(cls, evaluator_type: str, 
                        **kwargs) -> BaseEvaluator:
        """创建评估器"""
        evaluator_class = cls._evaluators.get(evaluator_type)
        if evaluator_class is None:
            raise ValueError(f"Unknown evaluator type: {evaluator_type}")
        return evaluator_class(**kwargs)
    
    @classmethod
    def register_evaluator(cls, evaluator_type: str, 
                          evaluator_class: Type[BaseEvaluator]) -> None:
        """注册新评估器类型"""
        cls._evaluators[evaluator_type] = evaluator_class
    
    @classmethod
    def get_available_evaluators(cls) -> list:
        """获取可用的评估器类型"""
        return list(cls._evaluators.keys())
