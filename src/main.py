"""
电影推荐系统主程序
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))

from data import DataFactory, DataLoader, DataProcessor
from models import ModelFactory, BaseModel
from recommenders import RecommenderFactory, BaseRecommender
from evaluator import EvaluatorFactory
from utils import Logger, Timer


class MovieRecommenderSystem:
    """电影推荐系统主类"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.logger = Logger()
        self.data_loader = None
        self.data_processor = None
        self.models = {}
        self.recommender = None
        self.evaluator = None
        
        self._init_components()
    
    def _init_components(self):
        """初始化组件"""
        self.data_loader = DataFactory.create_loader(
            self.config['dataset'],
            self.config['data_path']
        )
        
        self.data_processor = DataFactory.create_processor('ratings')
    
    def load_data(self) -> Dict:
        """加载数据"""
        self.logger.info("Loading data...")
        
        users = self.data_loader.load_users()
        movies = self.data_loader.load_movies()
        ratings = self.data_loader.load_ratings()
        posters = self.data_loader.load_posters()
        
        self.logger.info(f"Loaded {len(users)} users, {len(movies)} movies, "
                        f"{len(ratings)} ratings, {len(posters)} posters")
        
        return {
            'users': users,
            'movies': movies,
            'ratings': ratings,
            'posters': posters
        }
    
    def preprocess_data(self, data: Dict) -> Dict:
        """数据预处理"""
        self.logger.info("Preprocessing data...")
        
        ratings = self.data_processor.clean_data(data['ratings'])
        
        user_stats, movie_stats = self.data_processor.extract_features(ratings)
        
        rating_matrix = self.data_processor.transform_format(ratings)
        
        return {
            'ratings': ratings,
            'rating_matrix': rating_matrix,
            'user_stats': user_stats,
            'movie_stats': movie_stats
        }
    
    def train_models(self, train_data: pd.DataFrame) -> None:
        """训练推荐模型"""
        self.logger.info("Training models...")
        
        with Timer() as timer:
            popularity_model = ModelFactory.create_model('popularity')
            popularity_model.fit(train_data)
            self.models['popularity'] = popularity_model
            
            newest_model = ModelFactory.create_model('newest')
            newest_model.fit(train_data)
            self.models['newest'] = newest_model
            
            personalized_model = ModelFactory.create_model('user_cf', n_neighbors=50)
            personalized_model.fit(train_data)
            self.models['personalized'] = personalized_model
        
        self.logger.info(f"Model training completed in {timer.get_elapsed_time():.2f} seconds")
    
    def setup_recommender(self) -> None:
        """设置推荐器"""
        self.logger.info("Setting up recommender...")
        
        self.recommender = RecommenderFactory.create_recommender(
            'hybrid',
            popularity_weight=0.2,
            newest_weight=0.3,
            personalized_weight=0.5
        )
        
        self.recommender.set_recommenders(
            self.models['popularity'],
            self.models['newest'],
            self.models['personalized']
        )
    
    def recommend(self, user_id: Optional[int], n: int = 10) -> List[Dict]:
        """获取推荐结果"""
        if self.recommender is None:
            raise ValueError("Recommender not initialized")
        
        return self.recommender.get_recommendations(user_id, n)
    
    def evaluate(self, test_data: pd.DataFrame) -> Dict:
        """评估推荐系统"""
        self.logger.info("Evaluating model...")
        
        accuracy_evaluator = EvaluatorFactory.create_evaluator('accuracy')
        
        predictions = []
        ground_truth = []
        
        for _, row in test_data.iterrows():
            pred = self.models['personalized'].predict(row['UserID'], row['MovieID'])
            predictions.append(pred)
            ground_truth.append(row['Rating'])
        
        predictions = np.array(predictions)
        ground_truth = np.array(ground_truth)
        
        results = accuracy_evaluator.evaluate(predictions, ground_truth)
        
        return results
    
    def run(self) -> Dict:
        """运行完整的推荐系统流程"""
        self.logger.info("Starting Movie Recommender System...")
        
        raw_data = self.load_data()
        
        processed_data = self.preprocess_data(raw_data)
        
        self.train_models(processed_data['ratings'])
        
        self.setup_recommender()
        
        recommendations = self.recommend(user_id=1, n=10)
        
        self.logger.info("Movie Recommender System completed!")
        
        return {
            'recommendations': recommendations,
        }


def main():
    """主函数"""
    config = {
        'dataset': 'ml-1m',
        'data_path': 'data/ml-1m',
        'model_path': 'models/saved',
    }
    
    system = MovieRecommenderSystem(config)
    results = system.run()
    
    print("\nRecommendations for user 1:")
    for rec in results['recommendations']:
        print(f"  Movie ID: {rec['movie_id']}, Source: {rec['source']}")


if __name__ == "__main__":
    main()
