# Movie Recommender System

A modular movie recommendation system built with Python, supporting multiple recommendation strategies including popularity-based, newest-based, and personalized collaborative filtering approaches.

## Features

- **Multiple Recommendation Strategies**: Popularity-based, newest-based, and personalized recommendations
- **Hybrid Recommender**: Combines multiple recommendation strategies with configurable weights
- **Cold Start Support**: Handles new users with demographic-based recommendations
- **Comprehensive Evaluation**: Accuracy metrics (MAE, RMSE, Accuracy) and diversity metrics (Coverage, Diversity)
- **Factory Pattern Architecture**: Modular design for easy extension and testing
- **Data Processing Pipeline**: Efficient data loading, cleaning, and feature extraction
- **Poster Processing**: Image feature extraction for movie posters

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd movie_recommender

# Install dependencies
pip install -r requirements.txt
```

## Requirements

- pandas >= 1.3.0
- numpy >= 1.20.0
- scikit-learn >= 0.24.0
- Pillow >= 8.0.0
- opencv-python >= 4.5.0

## Quick Start

```bash
python main.py
```

## Project Structure

```
movie_recommender/
├── config/                          # Configuration module
│   ├── settings.py                  # System configuration
│   └── model_configs.py             # Model parameters
│
├── data/                            # Data processing module
│   ├── base.py                      # Data base classes
│   ├── loader.py                    # Data loader implementations
│   ├── processor.py                 # Data processors
│   ├── poster_processor.py          # Movie poster processor
│   └── data_factory.py              # Data factory class
│
├── models/                          # Recommendation models
│   ├── base.py                      # Model base class
│   ├── user_cf.py                   # User-based Collaborative Filtering
│   ├── item_cf.py                   # Item-based Collaborative Filtering
│   ├── popularity.py                # Popularity-based model
│   ├── newest.py                    # Newest movies model
│   └── model_factory.py             # Model factory class
│
├── recommenders/                    # Recommender modules
│   ├── base.py                      # Recommender base class
│   ├── hybrid.py                    # Hybrid recommender
│   ├── cold_start.py                # Cold start recommender
│   └── recommender_factory.py       # Recommender factory class
│
├── evaluator/                       # Evaluation module
│   ├── base.py                      # Evaluator base class
│   ├── accuracy.py                  # Accuracy metrics
│   ├── diversity.py                 # Diversity metrics
│   └── evaluator_factory.py         # Evaluator factory class
│
├── utils/                           # Utility modules
│   ├── logger.py                    # Logging utility
│   ├── timer.py                     # Timing utility
│   └── serialization.py             # Serialization utility
│
├── main.py                          # Main program entry
├── requirements.txt                 # Python dependencies
└── README.md                        # Project documentation
```

## Architecture

### Factory Pattern

The system uses factory patterns for component creation:

1. **DataFactory**: Creates data loaders and processors
2. **ModelFactory**: Creates recommendation models
3. **RecommenderFactory**: Creates recommender instances
4. **EvaluatorFactory**: Creates evaluation metrics

### Component Flow

```
Raw Data → DataLoader → DataProcessor → Model → Recommender → Results
                                              ↓
                                         Evaluator
```

## Usage

### Basic Usage

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from main import MovieRecommenderSystem

config = {
    'dataset': 'ml-1m',
    'data_path': 'data/ml-1m',
    'model_path': 'models/saved',
}

system = MovieRecommenderSystem(config)
results = system.run()

for rec in results['recommendations']:
    print(f"Movie ID: {rec['movie_id']}, Source: {rec['source']}")
```

### Using Individual Components

```python
from data import DataFactory, DataProcessor
from models import ModelFactory
from recommenders import RecommenderFactory
from evaluator import EvaluatorFactory

# Create components
loader = DataFactory.create_loader('ml-1m', 'data_path')
processor = DataFactory.create_processor('ratings')
model = ModelFactory.create_model('user_cf', n_neighbors=50)
recommender = RecommenderFactory.create_recommender('hybrid')
evaluator = EvaluatorFactory.create_evaluator('accuracy')
```

## API Reference

### Data Module

```python
from data import DataLoader, DataProcessor, DataFactory

# Load data
loader = DataFactory.create_loader('ml-1m', 'data_path')
users = loader.load_users()
movies = loader.load_movies()
ratings = loader.load_ratings()
posters = loader.load_posters()

# Process data
processor = DataFactory.create_processor('ratings')
cleaned_data = processor.clean_data(data)
user_stats, movie_stats = processor.extract_features(data)
```

### Models Module

```python
from models import ModelFactory, UserCFModel, ItemCFModel, PopularityModel, NewestModel

# Create and train models
user_cf = ModelFactory.create_model('user_cf', n_neighbors=50)
user_cf.fit(train_data)

# Get predictions and recommendations
prediction = user_cf.predict(user_id, movie_id)
recommendations = user_cf.recommend(user_id, n=10)

# Save and load models
user_cf.save('model.pkl')
user_cf.load('model.pkl')
```

### Recommenders Module

```python
from recommenders import RecommenderFactory, HybridRecommender, ColdStartRecommender

# Create hybrid recommender
hybrid = RecommenderFactory.create_recommender('hybrid',
    popularity_weight=0.2,
    newest_weight=0.3,
    personalized_weight=0.5)

# Set sub-recommenders
hybrid.set_recommenders(popularity_model, newest_model, personalized_model)

# Get recommendations
results = hybrid.get_recommendations(user_id=1, n=10)
```

### Evaluator Module

```python
from evaluator import EvaluatorFactory, AccuracyEvaluator, DiversityEvaluator

# Create evaluator
accuracy_eval = EvaluatorFactory.create_evaluator('accuracy')

# Evaluate predictions
metrics = accuracy_eval.evaluate(predictions, ground_truth)
# Returns: {'accuracy': 0.xx, 'mae': 0.xx, 'rmse': 0.xx}
```

## Configuration

### Model Parameters

Edit `config/model_configs.py` to adjust model parameters:

```python
USER_CF_PARAMS = {
    'n_neighbors': 50,
    'similarity': 'cosine',
}

POPULARITY_PARAMS = {
    'time_decay_factor': 0.1,
}
```

### Hybrid Recommender Weights

```python
HYBRID_PARAMS = {
    'popularity_weight': 0.2,
    'newest_weight': 0.3,
    'personalized_weight': 0.5,
}
```

## Testing

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_models.py -v
```

## Data Format

The system expects MovieLens 1M format:

- **Users**: `UserID::Gender::Age::Occupation::Zip-code`
- **Movies**: `MovieID::Title::Genres`
- **Ratings**: `UserID::MovieID::Rating::Timestamp`

## License

This project is for educational purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request
