"""
海报图像处理器
"""

import numpy as np
from PIL import Image
from typing import Tuple, Dict
import cv2


class PosterProcessor:
    """海报图像处理器"""
    
    def __init__(self, target_size: Tuple[int, int] = (224, 224)):
        self.target_size = target_size
    
    def preprocess(self, image: Image.Image) -> np.ndarray:
        """图像预处理：尺寸归一化和归一化"""
        image = image.resize(self.target_size)
        img_array = np.array(image)
        img_array = img_array.astype(np.float32) / 255.0
        return img_array
    
    def extract_features(self, poster: np.ndarray) -> np.ndarray:
        """特征提取：使用颜色直方图"""
        if len(poster.shape) == 3:
            gray = cv2.cvtColor(poster, cv2.COLOR_RGB2GRAY)
        else:
            gray = poster
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        cv2.normalize(hist, hist)
        return hist.flatten()
    
    def compute_similarity(self, poster1: np.ndarray, poster2: np.ndarray) -> float:
        """计算海报相似度（余弦相似度）"""
        dot_product = np.dot(poster1, poster2)
        norm1 = np.linalg.norm(poster1)
        norm2 = np.linalg.norm(poster2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
