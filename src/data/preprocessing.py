# src/data/preprocessing.py

import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


class Preprocessor:
    def __init__(self, df: pd.DataFrame, target_col: str = "Churn"):
        self.df = df.copy()
        self.target_col = target_col

    def transform(self):
        # Split target
        y = self.df[self.target_col]
        X = self.df.drop(columns=[self.target_col])

        # Identify feature types
        numeric_features = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
        categorical_features = X.select_dtypes(include=["object", "category"]).columns.tolist()

        # Pipelines
        numeric_pipeline = Pipeline(
            steps=[
                ("scaler", StandardScaler())
            ]
        )

        categorical_pipeline = Pipeline(
            steps=[
                ("onehot", OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False
                ))
            ]
        )

        # Column transformer
        preprocessor = ColumnTransformer(
            transformers=[
                ("num", numeric_pipeline, numeric_features),
                ("cat", categorical_pipeline, categorical_features)
            ]
        )

        # Fit & transform
        X_processed = preprocessor.fit_transform(X)

        # Build feature names (IMPORTANT)
        feature_names = []

        if numeric_features:
            feature_names.extend(numeric_features)

        if categorical_features:
            ohe = preprocessor.named_transformers_["cat"]["onehot"]
            ohe_features = ohe.get_feature_names_out(categorical_features).tolist()
            feature_names.extend(ohe_features)

        feature_info = {
            "numeric_features": numeric_features,
            "categorical_features": categorical_features,
            "expanded_features": feature_names,
            "n_features_total": len(feature_names)
        }

        return X_processed, y, feature_info
