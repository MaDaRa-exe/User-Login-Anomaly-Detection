from sklearn.ensemble import IsolationForest
import numpy as np

class LoginTimeAnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.15, random_state=42)
        self.trained = False

    def train(self, hours):
        X = np.array(hours).reshape(-1, 1)
        self.model.fit(X)
        self.trained = True

    def is_anomalous(self, hour):
        if not self.trained:
            return False
        return self.model.predict([[hour]])[0] == -1
