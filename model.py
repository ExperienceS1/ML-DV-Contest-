import pandas as pd
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import RobustScaler

model = HistGradientBoostingRegressor()
    for col in X.columns:
            X[col] = pd.to_numeric(X[col])
    X['is_weekend'] = pd.to_numeric(df['is_weekend'])
    if is_train:
            for col in X.columns:
                self.medians[col] = X[col].median()
    for col in X.columns:
            X[col] = X[col].fillna(self.medians[col])
   
    X = extract_features(X_train, True)
    y = pd.to_numeric(y_train)
    valid = y.notna() & (y > 0) & (y < 2500)
    X = X[valid]
    y = y[valid]
    pipeline.model.fit(X, y)
    
    X = model.extract_features(X_test)
    predictions = model.model.predict(X)
    
