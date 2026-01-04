"""
系统配置参数
"""

DATA_CONFIG = {
    "ml-1m": {
        "data_path": "data/ml-1m",
        "users_file": "users.dat",
        "movies_file": "movies.dat",
        "ratings_file": "ratings.dat",
        "posters_dir": "posters",
    }
}

MODEL_CONFIG = {
    "user_cf": {
        "n_neighbors": 50,
        "similarity": "cosine",
    },
    "item_cf": {
        "n_neighbors": 50,
        "similarity": "cosine",
    },
    "popularity": {
        "time_decay_factor": 0.1,
    },
    "newest": {
        "recent_years": 5,
    },
}

RECOMMENDER_CONFIG = {
    "hybrid": {
        "popularity_weight": 0.2,
        "newest_weight": 0.3,
        "personalized_weight": 0.5,
    }
}

EVALUATOR_CONFIG = {
    "accuracy": {
        "metrics": ["accuracy", "mae", "rmse"],
    },
    "diversity": {
        "metrics": ["coverage", "diversity"],
    },
}

SYSTEM_CONFIG = {
    "random_seed": 42,
    "log_level": "INFO",
    "log_file": "logs/recommender.log",
}
