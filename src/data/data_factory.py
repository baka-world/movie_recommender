"""
数据工厂类
"""

from typing import Dict, Type, Optional, Tuple
from .base import DataLoader, DataProcessor
from .loader import ML1mDataLoader
from .processor import RatingsProcessor
from .poster_processor import PosterProcessor


class DataFactory:
    """数据工厂类，用于创建数据相关对象"""
    
    _loaders: Dict[str, Type[DataLoader]] = {
        'ml-1m': ML1mDataLoader,
    }
    
    _processors: Dict[str, Type[DataProcessor]] = {
        'ratings': RatingsProcessor,
    }
    
    @classmethod
    def create_loader(cls, dataset: str, data_path: str) -> DataLoader:
        """创建数据加载器"""
        loader_class = cls._loaders.get(dataset)
        if loader_class is None:
            raise ValueError(f"Unknown dataset: {dataset}")
        return loader_class(data_path)
    
    @classmethod
    def create_processor(cls, processor_type: str) -> DataProcessor:
        """创建数据处理器"""
        processor_class = cls._processors.get(processor_type)
        if processor_class is None:
            raise ValueError(f"Unknown processor type: {processor_type}")
        return processor_class()
    
    @classmethod
    def create_poster_processor(cls, 
                                target_size: Tuple[int, int] = (224, 224)) -> PosterProcessor:
        """创建海报处理器"""
        return PosterProcessor(target_size)
    
    @classmethod
    def register_loader(cls, dataset: str, loader_class: Type[DataLoader]) -> None:
        """注册新的数据加载器"""
        cls._loaders[dataset] = loader_class
    
    @classmethod
    def register_processor(cls, processor_type: str, 
                          processor_class: Type[DataProcessor]) -> None:
        """注册新的数据处理器"""
        cls._processors[processor_type] = processor_class
