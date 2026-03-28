import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report


def train_baseline(df: pd.DataFrame, target_column: str) -> str:
    """Train a basic RandomForest baseline and return a metrics report."""
    features = df.drop(columns=[target_column])
    labels = df[target_column]

    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.2, random_state=42, stratify=labels
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    return classification_report(y_test, predictions)
