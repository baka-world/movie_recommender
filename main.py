"""
电影推荐系统主程序入口
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from main import MovieRecommenderSystem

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
