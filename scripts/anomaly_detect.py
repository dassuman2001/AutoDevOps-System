# scripts/anomaly_detect.py
import sqlite3
import os
import pandas as pd
from sklearn.ensemble import IsolationForest

ROOT = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(ROOT, 'metrics.db')

def load_durations():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql('SELECT id, event, duration, ts FROM logs WHERE duration IS NOT NULL', conn)
    conn.close()
    return df

def detect():
    df = load_durations()
    if df.shape[0] < 10:
        print("Not enough records for anomaly detection (need >=10).")
        return []
    X = df[['duration']].values
    iso = IsolationForest(contamination=0.05, random_state=42)
    labels = iso.fit_predict(X)
    df['anomaly'] = labels == -1
    anomalies = df[df['anomaly']]
    if anomalies.empty:
        print("No anomalies detected.")
    else:
        print("Anomalies:")
        print(anomalies.to_dict(orient='records'))
    return anomalies

if __name__ == '__main__':
    detect()
