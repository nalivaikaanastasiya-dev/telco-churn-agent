# src/modeling/trainer.py

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier


class ModelTrainer:
    def __init__(self, X, y, feature_names=None, random_state=42):
        self.X = X
        self.y = y
        self.feature_names = feature_names
        self.random_state = random_state

    def train_and_select(self) -> dict:
        X_train, X_test, y_train, y_test = train_test_split(
            self.X,
            self.y,
            test_size=0.2,
            random_state=self.random_state,
            stratify=self.y
        )

        results = []

        # ---------------- Logistic Regression ----------------
        lr = LogisticRegression(
            max_iter=1000,
            solver="lbfgs"
        )
        lr.fit(X_train, y_train)

        lr_auc = roc_auc_score(
            y_test,
            lr.predict_proba(X_test)[:, 1]
        )

        results.append({
            "name": "LogisticRegression",
            "model": lr,
            "roc_auc": lr_auc,
            "feature_importance": self._lr_importance(lr)
        })

        # ---------------- Random Forest ----------------
        rf = RandomForestClassifier(
            n_estimators=200,
            max_depth=None,
            random_state=self.random_state,
            n_jobs=-1
        )
        rf.fit(X_train, y_train)

        rf_auc = roc_auc_score(
            y_test,
            rf.predict_proba(X_test)[:, 1]
        )

        results.append({
            "name": "RandomForest",
            "model": rf,
            "roc_auc": rf_auc,
            "feature_importance": self._rf_importance(rf)
        })

        # ---------------- Select Best ----------------
        best = max(results, key=lambda x: x["roc_auc"])

        return {
            "best_model_name": best["name"],
            "model": best["model"],
            "roc_auc": float(best["roc_auc"]),
            "all_models": [
                {
                    "name": r["name"],
                    "roc_auc": float(r["roc_auc"])
                } for r in results
            ],
            "feature_importance": best["feature_importance"]
        }

    # -------- Feature importance helpers --------

    def _lr_importance(self, model):
        if self.feature_names is None:
            return None

        coefs = model.coef_[0]
        importance = sorted(
            zip(self.feature_names, coefs),
            key=lambda x: abs(x[1]),
            reverse=True
        )

        return [
            {
                "feature": f,
                "coefficient": float(c)
            }
            for f, c in importance[:15]
        ]

    def _rf_importance(self, model):
        if self.feature_names is None:
            return None

        importances = model.feature_importances_
        importance = sorted(
            zip(self.feature_names, importances),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            {
                "feature": f,
                "importance": float(i)
            }
            for f, i in importance[:15]
        ]
