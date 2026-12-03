#!/bin/bash

set -euo pipefail

cd "$(dirname "$0")/.."

output="results/repeated_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$output"

echo "CTRL ALT CPU Benchmark"

for trial in 1 2 3; do
    for threads in 1 2 4 8 16; do

        echo "Running $threads threads - Trial $trial"

        sysbench cpu \
        --cpu-max-prime=20000 \
        --threads="$threads" \
        --time=30 run | tee "$output/threads_${threads}_trial_${trial}.txt"

        sleep 30

    done
done

echo "All benchmarks completed."
