
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
GRAPHS_DIR = PROJECT_DIR / "graphs"
REPORTS_DIR = PROJECT_DIR / "reports"

GRAPHS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# Original CPU measurements
cpu_data = [
    # High Sierra: samples taken 1 second apart
    {"OS": "High Sierra", "Sample": 1, "User": 11.11, "System": 18.51, "Idle": 70.37},
    {"OS": "High Sierra", "Sample": 2, "User": 0.95, "System": 1.42, "Idle": 97.62},

    # Monterey: samples taken 2 seconds apart
    {"OS": "Monterey", "Sample": 1, "User": 7.14, "System": 21.42, "Idle": 71.42},
    {"OS": "Monterey", "Sample": 2, "User": 2.90, "System": 3.10, "Idle": 94.88},
    {"OS": "Monterey", "Sample": 3, "User": 0.37, "System": 0.49, "Idle": 99.13},
    {"OS": "Monterey", "Sample": 4, "User": 0.85, "System": 1.34, "Idle": 97.79},
    {"OS": "Monterey", "Sample": 5, "User": 0.49, "System": 0.61, "Idle": 98.89},
]

df = pd.DataFrame(cpu_data)

df["CPU_Usage"] = df["User"] + df["System"]
print("iMac CPU Performance Data")
print(df.to_string(index=False))

csv_path = REPORTS_DIR / "cpu_comparison.csv"
df.to_csv(csv_path, index=False)

print("\nCPU data saved to:", csv_path)

plt.figure(figsize=(9, 5))

for system in df["OS"].unique():
    system_data = df[df["OS"] == system]

    plt.plot(
        system_data["Sample"],
        system_data["CPU_Usage"],
        marker="o",
        label=system
    )

plt.title("CPU Usage: High Sierra vs Monterey")
plt.xlabel("Sample Number")
plt.ylabel("CPU Usage (%)")
plt.legend()
plt.grid(True)

plt.savefig(GRAPHS_DIR / "cpu_comparison.png", dpi=300)
plt.show()

# Storage performance comparison
storage_data = [
    {
        "OS": "High Sierra",
        "Test Size": "1 GB",
        "Write Time": 5.654,
        "Read Time": 0.101
    },
    {
        "OS": "Monterey",
        "Test Size": "1 GiB",
        "Write Time": 1.541240,
        "Read Time": 0.100359
    }
]

storage_df = pd.DataFrame(storage_data)

print("\nStorage Performance Data")
print(storage_df.to_string(index=False))

# Save storage data
storage_df.to_csv(
    REPORTS_DIR / "storage_comparison.csv",
    index=False
)

# Create storage comparison charts
fig, axes = plt.subplots(1, 2, figsize=(11, 5))

# Write performance
axes[0].bar(storage_df["OS"], storage_df["Write Time"])
axes[0].set_title("Storage Write Time")
axes[0].set_ylabel("Time (seconds)")
axes[0].grid(axis="y")

# Read performance
axes[1].bar(storage_df["OS"], storage_df["Read Time"])
axes[1].set_title("Storage Read Time")
axes[1].set_ylabel("Time (seconds)")
axes[1].grid(axis="y")

fig.suptitle("iMac Storage Performance: High Sierra vs Monterey")
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "storage_comparison.png", dpi=300)
plt.show()

print("\nStorage data and graph saved successfully.")

# Startup time comparison
startup_data = [
    {"OS": "High Sierra", "Startup Time": 21},
    {"OS": "Monterey", "Startup Time": 32}
]

startup_df = pd.DataFrame(startup_data)

print("\nStartup Time Data")
print(startup_df.to_string(index=False))

# Save startup data
startup_df.to_csv(
    REPORTS_DIR / "startup_comparison.csv",
    index=False
)

# Create startup comparison graph
plt.figure(figsize=(8, 5))

plt.bar(startup_df["OS"], startup_df["Startup Time"])

plt.title("Observed Startup Time: High Sierra vs Monterey")
plt.xlabel("Operating System")
plt.ylabel("Approximate Time (seconds)")
plt.grid(axis="y")

plt.savefig(GRAPHS_DIR / "startup_comparison.png", dpi=300)
plt.show()

print("\nStartup data and graph saved successfully.")