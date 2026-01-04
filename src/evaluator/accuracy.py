"""
准确性评估器
"""

import numpy as np
from typing import Dict, List
from sklearn.metrics import accuracy_score, mean_absolute_error, \
                          mean_squared_error, confusion_matrix
from .base import BaseEvaluator


class AccuracyEvaluator(BaseEvaluator):
    """准确性评估器"""
    
    def __init__(self, metrics: List[str] = None):
        super().__init__("AccuracyEvaluator")
        self.metrics = metrics or ['accuracy', 'mae', 'rmse']
    
    def evaluate(self, predictions: np.ndarray, 
                ground_truth: np.ndarray) -> Dict:
        """计算准确性指标"""
        results = {}
        
        if 'accuracy' in self.metrics:
            results['accuracy'] = self.compute_accuracy(predictions, ground_truth)
        
        if 'mae' in self.metrics:
            results['mae'] = self.compute_mae(predictions, ground_truth)
        
        if 'rmse' in self.metrics:
            results['rmse'] = self.compute_rmse(predictions, ground_truth)
        
        return results
    
    def compute_accuracy(self, predictions: np.ndarray, 
                        ground_truth: np.ndarray) -> float:
        """计算准确率（四舍五入后）"""
        pred_rounded = np.clip(np.round(predictions), 1, 5)
        return accuracy_score(ground_truth, pred_rounded)
    
    def compute_mae(self, predictions: np.ndarray, 
                   ground_truth: np.ndarray) -> float:
        """计算MAE"""
        return mean_absolute_error(ground_truth, predictions)
    
    def compute_rmse(self, predictions: np.ndarray, 
                    ground_truth: np.ndarray) -> float:
        """计算RMSE"""
        return np.sqrt(mean_squared_error(ground_truth, predictions))
    
    def compute_confusion_matrix(self, predictions: np.ndarray, 
                                ground_truth: np.ndarray) -> np.ndarray:
        """计算混淆矩阵"""
        pred_rounded = np.clip(np.round(predictions), 1, 5)
        return confusion_matrix(ground_truth, pred_rounded, labels=[1, 2, 3, 4, 5])
    
    def get_metric_name(self) -> str:
        return "Accuracy Metrics"
