#!/usr/bin/env python3
"""
Parses [num]mbBinSerial.txt and [num]mbBinThreads=[threads].txt benchmark logs
for AES-128 encryption and computes Time, Speedup, Efficiency, Cost, and Throughput.
"""

import csv
import os
import re
import statistics
import sys
from collections import defaultdict

SERIAL_FILE_RE = re.compile(r"^(\d+)mbBinSerial\.txt$", re.IGNORECASE)
THREAD_FILE_RE = re.compile(r"^(\d+)mbBinThreads=(\d+)\.txt$", re.IGNORECASE)
THREADS_RE = re.compile(r"Threads\s*=\s*(\d+)", re.IGNORECASE)
RESULT_RE = re.compile(
    r"Encrypted\s+(\d+)\s+bytes\s+\((\d+)\s+blocks\)\s+in\s+([0-9]*\.?[0-9]+(?:[eE][-+]?\d+)?)\s*s"
)


def parse_directory(target_dir: str):
    # grouped[mb_tag][mode_key] -> list of run dicts
    # mode_key is 0 for "Serial", or int thread count p >= 1 for OpenMP runs
    grouped = defaultdict(lambda: defaultdict(list))

    for fname in sorted(os.listdir(target_dir)):
        fpath = os.path.join(target_dir, fname)
        if not os.path.isfile(fpath):
            continue

        s_match = SERIAL_FILE_RE.match(fname)
        t_match = THREAD_FILE_RE.match(fname)

        if s_match:
            mb_tag = int(s_match.group(1))
            mode_key = 0  # 0 represents the pure Serial executable
        elif t_match:
            mb_tag = int(t_match.group(1))
            file_threads = int(t_match.group(2))
            mode_key = file_threads
        else:
            continue

        with open(fpath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()

        if t_match:
            in_file_threads = THREADS_RE.search(content)
            if in_file_threads:
                mode_key = int(in_file_threads.group(1))

        matches = RESULT_RE.findall(content)
        if not matches:
            print(f"[Warning] No timing lines matched in {fname}", file=sys.stderr)
            continue

        for byte_str, block_str, time_str in matches:
            grouped[mb_tag][mode_key].append(
                {
                    "bytes": int(byte_str),
                    "blocks": int(block_str),
                    "time": float(time_str),
                }
            )

    return grouped


def format_size_label(mb_tag: int) -> str:
    if mb_tag >= 1024 and mb_tag % 1024 == 0:
        return f"{mb_tag // 1024} GB ({mb_tag} MB)"
    return f"{mb_tag} MB"


def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(target_dir):
        print(f"Error: Directory '{target_dir}' not found.", file=sys.stderr)
        sys.exit(1)

    grouped = parse_directory(target_dir)
    if not grouped:
        print(
            f"No '[num]mbBinSerial.txt' or '[num]mbBinThreads=[threads].txt' files found in '{target_dir}'."
        )
        sys.exit(1)

    rows = []
    for mb_tag in sorted(grouped.keys()):
        mode_map = grouped[mb_tag]

        # Prefer pure Serial file (key 0) as baseline; fall back to OMP Threads=1 (key 1)
        if 0 in mode_map:
            baseline_time = statistics.mean(r["time"] for r in mode_map[0])
            baseline_src = "Serial"
        elif 1 in mode_map:
            baseline_time = statistics.mean(r["time"] for r in mode_map[1])
            baseline_src = "OMP p=1"
        else:
            baseline_time = None
            baseline_src = "None"

        for mode_key in sorted(mode_map.keys()):
            trials = mode_map[mode_key]
            times = [r["time"] for r in trials]
            total_bytes = trials[0]["bytes"]
            total_blocks = trials[0]["blocks"]

            is_serial = mode_key == 0
            p = 1 if is_serial else mode_key
            mode_label = "Serial" if is_serial else f"OMP ({p})"

            tp_mean = statistics.mean(times)
            tp_std = statistics.stdev(times) if len(times) > 1 else 0.0
            cost = p * tp_mean
            throughput_mb_s = total_bytes / (tp_mean * 1e6)       # Decimal MB/s (10^6 B)
            throughput_mib_s = total_bytes / (tp_mean * (1 << 20))  # Binary MiB/s (2^20 B)

            if baseline_time is not None:
                speedup = baseline_time / tp_mean
                efficiency = (speedup / p) * 100.0
            else:
                speedup = None
                efficiency = None

            rows.append(
                {
                    "dataset": format_size_label(mb_tag),
                    "mb_tag": mb_tag,
                    "mode": mode_label,
                    "threads": p,
                    "baseline_source": baseline_src,
                    "bytes": total_bytes,
                    "blocks": total_blocks,
                    "runs": len(times),
                    "time_s": tp_mean,
                    "std_s": tp_std,
                    "speedup": speedup,
                    "efficiency_pct": efficiency,
                    "cost_s": cost,
                    "throughput_mb_s": throughput_mb_s,
                    "throughput_mib_s": throughput_mib_s,
                }
            )

    # 1. Print formatted console summary table
    header = (
        f"{'Dataset':<18} | {'Mode':<8} | {'Runs':>4} | {'Mean Tp (s)':>11} | "
        f"{'Speedup':>8} | {'Eff (%)':>8} | {'Cost Cp (s)':>11} | "
        f"{'MB/s (10^6)':>11} | {'MiB/s (2^20)':>12}"
    )
    print(header)
    print("-" * len(header))
    for r in rows:
        sp_str = f"{r['speedup']:.2f}x" if r["speedup"] is not None else "N/A"
        ef_str = f"{r['efficiency_pct']:.1f}%" if r["efficiency_pct"] is not None else "N/A"
        print(
            f"{r['dataset']:<18} | {r['mode']:<8} | {r['runs']:>4} | "
            f"{r['time_s']:>11.5f} | {sp_str:>8} | {ef_str:>8} | "
            f"{r['cost_s']:>11.5f} | {r['throughput_mb_s']:>11.2f} | "
            f"{r['throughput_mib_s']:>12.2f}"
        )

    # 2. Export CSV
    csv_path = os.path.join(target_dir, "benchmark_summary.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as cf:
        writer = csv.DictWriter(cf, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved CSV summary to: {csv_path}")

    # 3. Print ready-to-paste LaTeX rows for Table I
    print("\n=== Ready-to-Paste LaTeX Table Rows ===")
    for r in rows:
        sp_tex = f"{r['speedup']:.2f}x" if r["speedup"] is not None else "--"
        ef_tex = f"{r['efficiency_pct']:.1f}\\%" if r["efficiency_pct"] is not None else "--"
        thread_col = "1 (Serial)" if r["mode"] == "Serial" else str(r["threads"])
        print(
            f"\\textbf{{{r['dataset']}}} & {thread_col} & {r['time_s']:.4f} & "
            f"{sp_tex} & {ef_tex} & {r['cost_s']:.4f} & {r['throughput_mb_s']:.2f} \\\\"
        )


if __name__ == "__main__":
    main()