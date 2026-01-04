# 电影推荐系统

一个基于Python的模块化电影推荐系统，支持多种推荐策略，包括基于热度的推荐、基于新品的推荐以及个性化协同过滤推荐。

## 功能特性

- **多种推荐策略**：基于热度、基于新品、个性化推荐
- **混合推荐器**：可配置权重的多策略融合推荐
- **冷启动支持**：基于用户特征的冷启动推荐
- **全面评估体系**：准确性指标（MAE、RMSE、准确率）和多样性指标（覆盖率、多样性）
- **工厂模式架构**：模块化设计，易于扩展和测试
- **数据处理管道**：高效的数据加载、清洗和特征提取
- **海报处理**：电影海报图像特征提取

## 安装

```bash
# 克隆仓库
git clone <仓库地址>
cd movie_recommender

# 安装依赖
pip install -r requirements.txt
```

## 环境要求

- pandas >= 1.3.0
- numpy >= 1.20.0
- scikit-learn >= 0.24.0
- Pillow >= 8.0.0
- opencv-python >= 4.5.0

## 快速开始

```bash
python main.py
```

## 项目结构

```
movie_recommender/
├── config/                          # 配置模块
│   ├── settings.py                  # 系统配置
│   └── model_configs.py             # 模型参数
│
├── data/                            # 数据处理模块
│   ├── base.py                      # 数据基类
│   ├── loader.py                    # 数据加载器实现
│   ├── processor.py                 # 数据处理器
│   ├── poster_processor.py          # 电影海报处理器
│   └── data_factory.py              # 数据工厂类
│
├── models/                          # 推荐模型
│   ├── base.py                      # 模型基类
│   ├── user_cf.py                   # 基于用户的协同过滤
│   ├── item_cf.py                   # 基于物品的协同过滤
│   ├── popularity.py                # 热度推荐模型
│   ├── newest.py                    # 新品推荐模型
│   └── model_factory.py             # 模型工厂类
│
├── recommenders/                    # 推荐器模块
│   ├── base.py                      # 推荐器基类
│   ├── hybrid.py                    # 混合推荐器
│   ├── cold_start.py                # 冷启动推荐器
│   └── recommender_factory.py       # 推荐器工厂类
│
├── evaluator/                       # 评估模块
│   ├── base.py                      # 评估器基类
│   ├── accuracy.py                  # 准确性指标
│   ├── diversity.py                 # 多样性指标
│   └── evaluator_factory.py         # 评估器工厂类
│
├── utils/                           # 工具模块
│   ├── logger.py                    # 日志工具
│   ├── timer.py                     # 计时工具
│   └── serialization.py             # 序列化工具
│
├── main.py                          # 主程序入口
├── requirements.txt                 # Python依赖
├── README.md                        # 英文文档
└── README_CN.md                     # 中文文档
```

## 架构设计

### 工厂模式

系统使用工厂模式进行组件创建：

1. **DataFactory**：创建数据加载器和处理器
2. **ModelFactory**：创建推荐模型
3. **RecommenderFactory**：创建推荐器实例
4. **EvaluatorFactory**：创建评估指标

### 组件流程

```
原始数据 → DataLoader → DataProcessor → Model → Recommender → 推荐结果
                                              ↓
                                         Evaluator（评估）
```

## 使用方法

### 基础用法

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
    print(f"电影ID: {rec['movie_id']}, 来源: {rec['source']}")
```

### 使用独立组件

```python
from data import DataFactory, DataProcessor
from models import ModelFactory
from recommenders import RecommenderFactory
from evaluator import EvaluatorFactory

# 创建组件
loader = DataFactory.create_loader('ml-1m', 'data_path')
processor = DataFactory.create_processor('ratings')
model = ModelFactory.create_model('user_cf', n_neighbors=50)
recommender = RecommenderFactory.create_recommender('hybrid')
evaluator = EvaluatorFactory.create_evaluator('accuracy')
```

## API参考

### 数据模块

```python
from data import DataLoader, DataProcessor, DataFactory

# 加载数据
loader = DataFactory.create_loader('ml-1m', 'data_path')
users = loader.load_users()
movies = loader.load_movies()
ratings = loader.load_ratings()
posters = loader.load_posters()

# 处理数据
processor = DataFactory.create_processor('ratings')
cleaned_data = processor.clean_data(data)
user_stats, movie_stats = processor.extract_features(data)
```

### 模型模块

```python
from models import ModelFactory, UserCFModel, ItemCFModel, PopularityModel, NewestModel

# 创建并训练模型
user_cf = ModelFactory.create_model('user_cf', n_neighbors=50)
user_cf.fit(train_data)

# 获取预测和推荐
prediction = user_cf.predict(user_id, movie_id)
recommendations = user_cf.recommend(user_id, n=10)

# 保存和加载模型
user_cf.save('model.pkl')
user_cf.load('model.pkl')
```

### 推荐器模块

```python
from recommenders import RecommenderFactory, HybridRecommender, ColdStartRecommender

# 创建混合推荐器
hybrid = RecommenderFactory.create_recommender('hybrid',
    popularity_weight=0.2,
    newest_weight=0.3,
    personalized_weight=0.5)

# 设置子推荐器
hybrid.set_recommenders(popularity_model, newest_model, personalized_model)

# 获取推荐结果
results = hybrid.get_recommendations(user_id=1, n=10)
```

### 评估器模块

```python
from evaluator import EvaluatorFactory, AccuracyEvaluator, DiversityEvaluator

# 创建评估器
accuracy_eval = EvaluatorFactory.create_evaluator('accuracy')

# 评估预测结果
metrics = accuracy_eval.evaluate(predictions, ground_truth)
# 返回: {'accuracy': 0.xx, 'mae': 0.xx, 'rmse': 0.xx}
```

## 配置说明

### 模型参数

编辑 `config/model_configs.py` 调整模型参数：

```python
USER_CF_PARAMS = {
    'n_neighbors': 50,
    'similarity': 'cosine',
}

POPULARITY_PARAMS = {
    'time_decay_factor': 0.1,
}
```

### 混合推荐权重

```python
HYBRID_PARAMS = {
    'popularity_weight': 0.2,      # 热度推荐权重
    'newest_weight': 0.3,          # 新品推荐权重
    'personalized_weight': 0.5,    # 个性化推荐权重
}
```

## 测试

```bash
# 运行所有测试
python -m pytest tests/

# 运行特定测试
python -m pytest tests/test_models.py -v
```

## 数据格式

系统使用MovieLens 1M格式：

- **用户数据**：`UserID::Gender::Age::Occupation::Zip-code`
- **电影数据**：`MovieID::Title::Genres`
- **评分数据**：`UserID::MovieID::Rating::Timestamp`

## 支持的模型类型

| 模型类型 | 说明 |
|---------|------|
| `user_cf` | 基于用户的协同过滤 |
| `item_cf` | 基于物品的协同过滤 |
| `popularity` | 热度推荐 |
| `newest` | 新品推荐 |

## 支持的推荐器类型

| 推荐器类型 | 说明 |
|-----------|------|
| `hybrid` | 混合推荐器 |
| `cold_start` | 冷启动推荐器 |

## 支持的评估器类型

| 评估器类型 | 说明 |
|-----------|------|
| `accuracy` | 准确性评估 |
| `diversity` | 多样性评估 |

## 许可证

本项目仅供学习研究使用。

## 贡献

1. Fork 本仓库
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request
