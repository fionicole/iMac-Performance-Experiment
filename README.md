# iMac Performance Analysis: High Sierra vs Monterey

## Project Overview

This project investigates the performance of a 2015 iMac before and after upgrading its operating system from **macOS High Sierra 10.13.6** to **macOS Monterey 12.7.6**.

The goal is to collect, organize, analyze, and visualize system performance measurements using Python.

The experiment focuses on four areas:

- CPU activity
- Memory usage and swap behavior
- Storage read and write performance
- Startup time

Python, Pandas, and Matplotlib are used to process the collected measurements and generate visual comparisons.

## Hardware Configuration

| Component | Specification |
|---|---|
| Model | iMac Retina 5K, 27-inch, Late 2015 |
| Processor | Intel Core i5, 3.3 GHz, quad-core |
| Memory | 16 GB DDR3 |
| Graphics | AMD Radeon R9 M395, 2 GB |
| Storage | Fusion Drive, approximately 2.1 TB |

## Operating Systems

| Version | macOS | Build |
|---|---|---|
| Original system | High Sierra 10.13.6 | 17G7024 |
| Upgraded system | Monterey 12.7.6 | 21H1320 |

## Project Structure

```text
iMac-Performance-Analysis/
│
├── README.md
├── main.py
│
├── data/
│   ├── High_Sierra/
│   └── Monterey/
│
├── scripts/
│   └── inspect_reports.py
│
├── graphs/
│   ├── cpu_comparison.png
│   ├── storage_comparison.png
│   └── startup_comparison.png
│
└── reports/
    ├── cpu_comparison.csv
    ├── storage_comparison.csv
    ├── startup_comparison.csv
    ├── cpu_analysis.txt
    ├── memory_analysis.txt
    ├── storage_analysis.txt
    ├── startup_analysis.txt
    └── final_summary.txt
```

## Analysis and Results

### 1. CPU Performance

CPU usage was calculated using:

```python
CPU Usage = User + System
```

Recorded CPU usage:

| Sample | High Sierra | Monterey |
|---|---:|---:|
| 1 | 29.62% | 28.56% |
| 2 | 2.37% | 6.00% |
| 3 | — | 0.86% |
| 4 | — | 2.19% |
| 5 | — | 1.10% |

Both operating systems showed relatively high CPU activity in the first sample, followed by lower activity in subsequent samples.

![CPU Comparison](graphs/cpu_comparison.png)

### 2. Memory Performance

Both operating systems were running on hardware with 16 GB of physical RAM.

**High Sierra:**
- Memory used: 3.14 GB
- Cached files: 1.79 GB
- Compressed memory: approximately 304.6 MB
- Memory pressure: Green
- Swap used: 12.0 GB

**Monterey:**
- Memory used: approximately 11 GB
- Unused memory: approximately 5.2 GB
- Wired memory: approximately 1.68 GB
- Swap allocation: 0 MB
- Swap-ins and swap-outs: 0

The two operating systems were measured using different system tools and memory categories. Therefore, these values should not be treated as directly comparable measurements of memory efficiency.

### 3. Storage Performance

Recorded storage test results:

| Measurement | High Sierra | Monterey |
|---|---:|---:|
| Write time | 5.654 seconds | 1.541240 seconds |
| Read time | 0.101 seconds | 0.100359 seconds |
| Test size | 1 GB | 1 GiB |

![Storage Comparison](graphs/storage_comparison.png)

The recorded write times differed, while the read times were very similar.

Read results were influenced by memory caching. The test sizes and conditions were also not identical, so these measurements do not establish sustained physical disk performance.

### 4. Startup Time

Approximate observed startup times:

| Operating System | Startup Time |
|---|---:|
| High Sierra | 21 seconds |
| Monterey | 32 seconds |

![Startup Comparison](graphs/startup_comparison.png)

Monterey had a longer recorded startup time in this experiment. However, the startup conditions were not standardized and the measurements were not repeated controlled benchmarks.

## Technologies

- **Python** — Data processing and analysis
- **Pandas** — Data organization and calculations
- **Matplotlib** — Data visualization
- **macOS Terminal** — System diagnostics and performance measurements
- **PyCharm** — Python development environment
- **Git and GitHub** — Version control and project documentation

## How to Run

Clone or download the repository.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install pandas matplotlib
```

Run the main analysis:

```bash
python main.py
```

The program processes the recorded measurements, exports CSV files, and generates comparison graphs.

## Experimental Limitations

This experiment was conducted on the same physical computer, but the measurement conditions were not fully standardized.

Important limitations include:

- Different numbers of CPU samples and sampling intervals.
- Different tools and measurement categories for memory.
- Different storage test sizes and possible caching effects.
- Approximate startup observations without repeated controlled trials.
- Potential background processes affecting system measurements.

These limitations are important when interpreting the results.

## Conclusion

This project demonstrates a practical approach to investigating computer performance using system diagnostics and Python-based data analysis.

The collected measurements document differences between macOS High Sierra and Monterey in CPU activity, memory reporting, storage test results, and observed startup time.

However, the available data does not establish that either operating system provides better overall performance.

Future improvements could include standardized benchmark conditions, repeated measurements, automated data collection, and statistical analysis.

---

**Project Focus:** Computer Performance Analysis | Python | Data Science | macOS | System Diagnostics






