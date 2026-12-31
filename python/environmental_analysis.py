import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser(description="Plot and summarize environmental CSV")
parser.add_argument("--input", required=True)
parser.add_argument("--output", default="figures/run")
args = parser.parse_args()
frame = pd.read_csv(args.input)
needed = ["Time_s", "Temperature_C", "Humidity_percent"]
if not all(c in frame.columns for c in needed):
    raise ValueError(f"CSV must contain {needed}")
frame = frame[needed].apply(pd.to_numeric, errors="coerce").dropna().sort_values("Time_s")
if frame.empty:
    raise ValueError("No valid measurements in CSV")
base = Path(args.output)
base.parent.mkdir(parents=True, exist_ok=True)
for col, label, color, suffix in [
    ("Temperature_C", "Temperature (C)", "red", "temperature"),
    ("Humidity_percent", "Relative humidity (%)", "blue", "humidity")]:
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(frame.Time_s, frame[col], color=color)
    ax.set(xlabel="Time (seconds)", ylabel=label, title=f"{label} vs Time")
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(f"{base}_{suffix}.png", dpi=200)
    plt.close(fig)
fig, left = plt.subplots(figsize=(9, 5))
right = left.twinx()
left.plot(frame.Time_s, frame.Temperature_C, color="red")
right.plot(frame.Time_s, frame.Humidity_percent, color="blue")
left.set(xlabel="Time (seconds)", ylabel="Temperature (C)", title="Environmental Monitoring")
right.set_ylabel("Relative humidity (%)")
fig.tight_layout()
fig.savefig(f"{base}_combined.png", dpi=200)
plt.close(fig)
stats = frame[["Temperature_C", "Humidity_percent"]].agg(["mean", "min", "max"])
stats.to_csv(f"{base}_statistics.csv")
print(stats.round(2).to_string())
