"""
模型参数配置
"""

USER_CF_PARAMS = {
    "n_neighbors": 50,
    "similarity": "cosine",
    "min_similarity": 0.0,
}

ITEM_CF_PARAMS = {
    "n_neighbors": 50,
    "similarity": "cosine",
    "min_similarity": 0.0,
}

POPULARITY_PARAMS = {
    "time_decay_factor": 0.1,
    "log_scale": True,
}

NEWEST_PARAMS = {
    "recent_years": 5,
    "min_ratings": 5,
}

HYBRID_PARAMS = {
    "popularity_weight": 0.2,
    "newest_weight": 0.3,
    "personalized_weight": 0.5,
    "use_adaptive_weights": False,
}

COLD_START_PARAMS = {
    "default_count": 10,
    "demographic_weight": 0.3,
    "popularity_weight": 0.7,
}

ACCURACY_PARAMS = {
    "metrics": ["accuracy", "mae", "rmse"],
    "rating_scale": (1, 5),
}

DIVERSITY_PARAMS = {
    "similarity_threshold": 0.5,
    "coverage_k": [5, 10, 20],
}

PARAMS = {
    "user_cf": USER_CF_PARAMS,
    "item_cf": ITEM_CF_PARAMS,
    "popularity": POPULARITY_PARAMS,
    "newest": NEWEST_PARAMS,
    "hybrid": HYBRID_PARAMS,
    "cold_start": COLD_START_PARAMS,
    "accuracy": ACCURACY_PARAMS,
    "diversity": DIVERSITY_PARAMS,
}


def get_model_params(model_type: str) -> dict:
    """获取模型参数"""
    return PARAMS.get(model_type, {})
