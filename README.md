
# CTRL ALT
## Single-Core and Multicore CPU Performance

New Mexico State University
EE 562/462 - Computer Systems Architecture
Fall 2026

## Project Overview

The purpose of this project is to compare
single-thread, single-core, and multicore
CPU performance.

I tested how increasing the number of CPU
threads affects performance, temperature,
power consumption, and efficiency.

## Hardware Specifications

- AMD Ryzen 7 3700X
- 8 physical cores
- 16 logical threads
- 3.6 GHz base clock
- 4.4 GHz maximum boost clock
- 32 MB L3 cache
- Windows 11
- Ubuntu using WSL

## Required Software and Dependencies

- Cinebench 2026.1.3
- HWiNFO64 8.60
- Sysbench 1.0.20
- Python 3
- Bash
- Ubuntu / WSL


## Installation and Setup

Install Sysbench and Python in Ubuntu:

```bash
sudo apt update
sudo apt install sysbench python3 -y
```

Download the other required programs:

- Cinebench: https://www.maxon.net/en/downloads/cinebench-downloads
- HWiNFO64: https://www.hwinfo.com/download/
- Sysbench: https://github.com/akopytov/sysbench

## How to Run the Code

### Run the CPU benchmarks

```bash
bash scripts/run_benchmarks.sh
```

This script tests 1, 2, 4, 8, and 16 threads.
Each configuration is tested three times.

Each test runs for 30 seconds using a prime
number limit of 20000.

New results are saved in a separate folder
to protect the original experimental data.

### Analyze the original results

```bash
python3 scripts/analyze_results.py
```

This program reads the 15 original Sysbench
result files and calculates:

- Average events per second
- Performance speedup
- Thread scaling efficiency
- Average latency

The final results are saved in:

results/sysbench_summary.csv

## Cinebench and HWiNFO64 Testing

1. Open Cinebench and HWiNFO64.
2. Open the HWiNFO64 Sensors window.
3. Reset the sensor statistics.
4. Run the selected Cinebench CPU benchmark.
5. Record the performance score.
6. Record temperature, power, and CPU usage.
7. Repeat for the remaining configurations.

## Repository Contents

- scripts/run_benchmarks.sh:
  Runs the automated Sysbench experiments.

- scripts/analyze_results.py:
  Calculates average performance, speedup,
  efficiency, and latency.

- results/:
  Contains the original benchmark results
  and CSV summary files.

- screenshots/:
  Contains screenshots of the experiments.

- presentation/:
  Contains the final project presentation.

- README.md:
  Explains the project and how to run it.

## Experimental Results

A total of 21 benchmark runs were completed.

- 6 Cinebench experiments
- 15 Sysbench experiments
- 3 Cinebench runs monitored with HWiNFO64

### Cinebench Results

| Configuration | Average Score |
|---|---:|
| Single Thread | 281 |
| Single Core | 384 |
| Multiple Threads | 2410.5 |

Average multithread speedup: 8.58x

### Sysbench Results

| Threads | Events/sec | Speedup | Efficiency |
|---:|---:|---:|---:|
| 1 | 724.42 | 1.00x | 100% |
| 2 | 1344.48 | 1.86x | 92.80% |
| 4 | 2606.85 | 3.60x | 89.96% |
| 8 | 4553.21 | 6.29x | 78.57% |
| 16 | 5842.39 | 8.06x | 50.41% |

### Temperature and Power Results

| Configuration | Avg Temp | Avg Power |
|---|---:|---:|
| Single Thread | 66.7 C | 48.754 W |
| Single Core | 72.8 C | 48.895 W |
| Multiple Threads | 82.1 C | 86.001 W |

Maximum recorded temperature: 85 C.

No thermal throttling was detected during
the monitored Cinebench experiments.

## Conclusion

The results show that using more CPU threads
significantly improves overall performance.

However, doubling the number of threads does
not always double the performance.

Using multiple threads also increases CPU
temperature and power consumption.

## Limitations

- Only one processor was tested.
- Sysbench was executed using WSL.
- Thread placement was not explicitly controlled.
- Hardware sensors were recorded during one
  Cinebench trial per configuration.

## Future Work

- Test different processors.
- Compare additional workloads.
- Test SMT enabled and disabled.
- Perform more temperature and power tests.
- Investigate total energy consumption.
