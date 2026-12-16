"""
RUL prediction and anomaly detection on the NASA IMS Bearing Dataset.

Companion code for:
  Pathan et al. (2026), "Remaining Useful Life Prediction and Anomaly
  Detection for Predictive Maintenance Using Machine Learning on the
  NASA IMS Bearing Dataset", International Journal of Advanced Research.
  https://ijournalar.com/site/index.php/ijar/article/view/1988

Pipeline:
  1. Extract time-domain vibration features from each recording.
  2. Build a smoothed health indicator from the feature trend.
  3. Flag anomalies with an Isolation Forest.
  4. Fit a regression model that maps the health indicator to
     remaining useful life (time steps until end of the run).

Usage:
    python bearing_rul.py --data-dir /path/to/1st_test --channel 0
"""

import argparse
import os

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, skew
from sklearn.ensemble import IsolationForest, RandomForestRegressor
from sklearn.metrics import mean_absolute_error


def extract_features(signal: np.ndarray) -> dict:
    """Time-domain features for one vibration recording."""
    rms = float(np.sqrt(np.mean(signal**2)))
    peak = float(np.max(np.abs(signal)))
    return {
        "rms": rms,
        "std": float(np.std(signal)),
        "kurtosis": float(kurtosis(signal)),
        "skewness": float(skew(signal)),
        "crest_factor": peak / rms if rms > 0 else 0.0,
        "peak_to_peak": float(np.max(signal) - np.min(signal)),
    }


def load_run(data_dir: str, channel: int) -> pd.DataFrame:
    """Read every file of one run-to-failure test in time order."""
    rows = []
    for name in sorted(os.listdir(data_dir)):
        path = os.path.join(data_dir, name)
        if not os.path.isfile(path):
            continue
        try:
            data = np.loadtxt(path)
        except ValueError:
            continue  # skip non-data files
        if data.ndim == 1:
            data = data.reshape(-1, 1)
        if channel >= data.shape[1]:
            raise ValueError(f"Channel {channel} not present in {name}")
        feats = extract_features(data[:, channel])
        feats["file"] = name
        rows.append(feats)
    if not rows:
        raise ValueError(f"No readable recordings found in {data_dir}")
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", required=True, help="Folder of one IMS test run")
    parser.add_argument("--channel", type=int, default=0, help="Vibration channel index")
    args = parser.parse_args()

    df = load_run(args.data_dir, args.channel)
    feature_cols = ["rms", "std", "kurtosis", "skewness", "crest_factor", "peak_to_peak"]

    # Health indicator: smoothed RMS trend, a standard degradation proxy.
    df["health"] = df["rms"].rolling(window=20, min_periods=1).mean()

    # Remaining useful life: steps remaining until the end of the run.
    df["rul"] = np.arange(len(df) - 1, -1, -1)

    # Anomaly detection against the feature space.
    detector = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = detector.fit_predict(df[feature_cols]) == -1

    # RUL regression from features + health indicator.
    X = df[feature_cols + ["health"]]
    y = df["rul"]
    split = int(len(df) * 0.7)
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X.iloc[:split], y.iloc[:split])
    pred = model.predict(X.iloc[split:])
    mae = mean_absolute_error(y.iloc[split:], pred)

    first_anomaly = df.index[df["anomaly"]].min()
    print(f"Recordings processed: {len(df)}")
    print(f"Anomalies flagged:    {int(df['anomaly'].sum())} "
          f"(first at step {first_anomaly} of {len(df) - 1})")
    print(f"RUL model MAE (held-out last 30%): {mae:.1f} time steps")
    print("\nDegradation summary (RMS by life quartile):")
    print(df.groupby(pd.qcut(df['rul'], 4, duplicates='drop'))['rms'].mean())


if __name__ == "__main__":
    main()
