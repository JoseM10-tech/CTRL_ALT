
import csv
import re
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent.parent
results = root / "results"

threads_list = [1, 2, 4, 8, 16]
averages = {}
trials = {}
latencies = {}

# Read all 15 original benchmark files
for threads in threads_list:
    scores = []
    latency_values = []

    for trial in range(1, 4):
        filename = results / (
            f"threads_{threads}_trial_{trial}.txt"
        )

        text = filename.read_text()

        score = re.search(
            r"events per second:\s*([\d.]+)",
            text
        )

        latency = re.search(
            r"^\s*avg:\s*([\d.]+)",
            text,
            re.MULTILINE
        )

        scores.append(float(score.group(1)))
        latency_values.append(float(latency.group(1)))

    trials[threads] = scores
    averages[threads] = mean(scores)
    latencies[threads] = mean(latency_values)

# Single-thread baseline
baseline = averages[1]

# Create CSV results file
with open(
    results / "sysbench_summary.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Threads",
        "Trial 1",
        "Trial 2",
        "Trial 3",
        "Average Events/sec",
        "Speedup",
        "Efficiency (%)",
        "Average Latency (ms)"
    ])

    for threads in threads_list:
        speedup = averages[threads] / baseline
        efficiency = speedup / threads * 100

        writer.writerow([
            threads,
            *trials[threads],
            round(averages[threads], 2),
            round(speedup, 2),
            round(efficiency, 2),
            round(latencies[threads], 2)
        ])

        print(
            f"{threads} threads: "
            f"{averages[threads]:.2f} events/sec, "
            f"{speedup:.2f}x speedup, "
            f"{efficiency:.2f}% efficiency"
        )

print("Results saved to sysbench_summary.csv")
