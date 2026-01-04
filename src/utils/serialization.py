"""
序列化工具
"""

import pickle
import json
from typing import Any, Dict
from pathlib import Path


class Serialization:
    """序列化工具类"""
    
    @staticmethod
    def save_pickle(obj: Any, path: str) -> None:
        """保存为pickle文件"""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'wb') as f:
            pickle.dump(obj, f)
    
    @staticmethod
    def load_pickle(path: str) -> Any:
        """加载pickle文件"""
        with open(path, 'rb') as f:
            return pickle.load(f)
    
    @staticmethod
    def save_json(obj: Dict, path: str, indent: int = 2) -> None:
        """保存为json文件"""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(obj, f, ensure_ascii=False, indent=indent)
    
    @staticmethod
    def load_json(path: str) -> Dict:
        """加载json文件"""
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
