# Phase 3: Performance and Power Simulation Using gem5

## Project Overview
Low-power microprocessor simulation using gem5 v25.1.0.0 on AWS EC2.
Evaluates performance and power trade-offs across DVFS operating points
using a MinorCPU in-order pipeline model.

## Experiments
- 3 frequencies: 500 MHz, 1 GHz, 1.5 GHz
- 2 L2 cache sizes: 256 KB, 512 KB
- Workload: 128×128 integer matrix multiplication

## Files
- `run_sim.py` — gem5 configuration script
- `matmul_med.c` — benchmark source (128×128 matrix multiply)
- `matmul.c` — original 64×64 benchmark
- `extract_stats.sh` — stats extraction script
- `sim_results/` — gem5 output statistics for all 6 configurations
- `m5out/` — default gem5 output from initial test runs

## How to Run
```bash
GEM5=~/gem5/build/X86/gem5.opt
BINARY=~/phase3/matmul_med

$GEM5 --outdir=sim_results/500mhz_256kb run_sim.py \
  --cpu-freq=500MHz --l2-size=256kB --binary=$BINARY
```

## Author
Fortunato Hernández — University of the Cumberlands, Computer Architecture
