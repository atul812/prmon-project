import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = "data/high_memory.txt"
df = pd.read_csv(file_path, delim_whitespace=True)
df = df[df["Time"] != "Time"]
df["pss"] = pd.to_numeric(df["pss"], errors="coerce")

df = df.dropna()

df = df.reset_index(drop=True)

mean_pss = df["pss"].mean()
std_pss = df["pss"].std()

df["zscore"] = (df["pss"] - mean_pss) / std_pss

df["anomaly"] = df["zscore"].abs() > 2

print("Total anomalies detected:", df["anomaly"].sum())

plt.figure(figsize=(10,5))
plt.plot(df["pss"], label="PSS")
plt.scatter(df[df["anomaly"]].index,
            df[df["anomaly"]]["pss"],
            color="red",
            label="Anomaly")

plt.xlabel("Time")
plt.ylabel("PSS")
plt.title("Memory Usage with Detected Anomalies")
plt.legend()

plt.savefig("pss_anomalies.png")
plt.show()
