"""
数据加载器实现
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
from pathlib import Path
from PIL import Image
from .base import DataLoader


class ML1mDataLoader(DataLoader):
    """MovieLens 1M 数据加载器"""
    
    def __init__(self, data_path: str):
        self.data_path = Path(data_path)
        self.users_file = self.data_path / 'users.dat'
        self.movies_file = self.data_path / 'movies.dat'
        self.ratings_file = self.data_path / 'ratings.dat'
        self.posters_dir = self.data_path / 'posters'
    
    def load_users(self) -> pd.DataFrame:
        """加载用户数据，格式：UserID::Gender::Age::Occupation::Zip-code"""
        columns = ['UserID', 'Gender', 'Age', 'Occupation', 'Zip-code']
        users = pd.read_csv(self.users_file, sep='::', header=None, 
                          names=columns, engine='python', encoding='latin-1')
        return users
    
    def load_movies(self) -> pd.DataFrame:
        """加载电影数据，格式：MovieID::Title::Genres"""
        columns = ['MovieID', 'Title', 'Genres']
        movies = pd.read_csv(self.movies_file, sep='::', header=None,
                           names=columns, engine='python', encoding='latin-1')
        movies['Year'] = movies['Title'].str.extract(r'\((\d{4})\)')
        return movies
    
    def load_ratings(self) -> pd.DataFrame:
        """加载评分数据，格式：UserID::MovieID::Rating::Timestamp"""
        columns = ['UserID', 'MovieID', 'Rating', 'Timestamp']
        ratings = pd.read_csv(self.ratings_file, sep='::', header=None,
                            names=columns, engine='python', encoding='latin-1')
        ratings['Date'] = pd.to_datetime(ratings['Timestamp'], unit='s')
        return ratings
    
    def load_posters(self) -> Dict[int, np.ndarray]:
        """加载电影海报数据"""
        posters = {}
        if self.posters_dir.exists():
            for poster_file in self.posters_dir.glob('*.jpg'):
                movie_id = int(poster_file.stem)
                posters[movie_id] = np.array(Image.open(poster_file))
        return posters
