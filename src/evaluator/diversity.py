"""
多样性评估器
"""

import numpy as np
from typing import Dict, List, Set
from .base import BaseEvaluator


class DiversityEvaluator(BaseEvaluator):
    """多样性评估器"""
    
    def __init__(self, movie_features: np.ndarray = None, 
                 movie_ids: List[int] = None):
        super().__init__("DiversityEvaluator")
        self.movie_features = movie_features
        self.movie_ids = movie_ids or []
        self.idx_to_movie = {i: mid for i, mid in enumerate(movie_ids)}
    
    def evaluate(self, recommendations: List[List[int]], 
                all_items: List[int]) -> Dict:
        """评估推荐结果的多样性"""
        results = {}
        results['coverage'] = self.compute_coverage(recommendations, all_items)
        results['diversity'] = self.compute_diversity(recommendations)
        return results
    
    def compute_coverage(self, recommendations: List[List[int]], 
                        all_items: List[int]) -> float:
        """计算覆盖率"""
        recommended_items = set()
        for rec_list in recommendations:
            recommended_items.update(rec_list)
        
        if len(all_items) == 0:
            return 0.0
        
        return len(recommended_items) / len(all_items)
    
    def compute_diversity(self, recommendations: List[List[int]]) -> float:
        """计算推荐列表的多样性（平均 dissimilarity）"""
        if len(recommendations) == 0 or self.movie_features is None:
            return 0.0
        
        total_diversity = 0.0
        count = 0
        
        for rec_list in recommendations:
            if len(rec_list) < 2:
                continue
            
            dissimilarity = 0.0
            pairs = 0
            
            for i in range(len(rec_list)):
                for j in range(i + 1, len(rec_list)):
                    movie_i = rec_list[i]
                    movie_j = rec_list[j]
                    
                    idx_i = self.movie_ids.index(movie_i) if movie_i in self.movie_ids else -1
                    idx_j = self.movie_ids.index(movie_j) if movie_j in self.movie_ids else -1
                    
                    if idx_i >= 0 and idx_j >= 0:
                        feat_i = self.movie_features[idx_i]
                        feat_j = self.movie_features[idx_j]
                        
                        similarity = np.dot(feat_i, feat_j) / (
                            np.linalg.norm(feat_i) * np.linalg.norm(feat_j) + 1e-10
                        )
                        dissimilarity += (1 - similarity)
                        pairs += 1
            
            if pairs > 0:
                total_diversity += dissimilarity / pairs
                count += 1
        
        if count == 0:
            return 0.0
        
        return total_diversity / count
    
    def compute_recall_at_k(self, recommendations: List[List[int]], 
                           ground_truth: List[List[int]], 
                           k: int) -> float:
        """计算Recall@K"""
        total_recall = 0.0
        
        for rec_list, truth_list in zip(recommendations, ground_truth):
            rec_set = set(rec_list[:k])
            truth_set = set(truth_list)
            
            if len(truth_set) == 0:
                continue
            
            overlap = len(rec_set & truth_set)
            total_recall += overlap / len(truth_set)
        
        return total_recall / len(recommendations)
    
    def compute_precision_at_k(self, recommendations: List[List[int]], 
                              ground_truth: List[List[int]], 
                              k: int) -> float:
        """计算Precision@K"""
        total_precision = 0.0
        
        for rec_list, truth_list in zip(recommendations, ground_truth):
            rec_set = set(rec_list[:k])
            truth_set = set(truth_list)
            
            if len(rec_set) == 0:
                continue
            
            overlap = len(rec_set & truth_set)
            total_precision += overlap / k
        
        return total_precision / len(recommendations)
    
    def get_metric_name(self) -> str:
        return "Diversity Metrics"
