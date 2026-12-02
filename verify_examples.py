from pathlib import Path
import argparse
import subprocess
import sys

# Each check runs from its original data directory.
CHECKS = {
    'sums': ('circular-window-range/multisets', ['audit_sparse.py']),
    'steiner': ('steiner-sequencings', ['verify_21.py']),
    'tori': ('prime-power-tori', ['verify_compression.py']),
    'partitions': ('power-partitions', ['verify_cubic_table.py']),
    'races': ('penney-word-races', ['verify.py']),
    'zero-sums': ('signed-zero-sums/small-orders', ['verify_table.py']),
    'difference-bases': ('dihedral-difference-basis/table-correction', ['verify_table.py']),
    'covering': ('binary-covering-sequences', ['check_near_half.py']),
    'queens': ('hypercube-queens/side-three', ['check_witness.py']),
    'tilings': ('reid-tromino-parity', ['reid_certificate.py', '10']),
    'words': ('cyclic-abelian-powers', ['verify_cyclic_fourths.py']),
}

def main():
    parser = argparse.ArgumentParser(description="Run example verifiers on the bundled mathematical data.")
    parser.add_argument("topic", nargs="?", choices=sorted(CHECKS), help="Run a single topic. The default runs all eleven.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent / "materials"
    selected = [args.topic] if args.topic else CHECKS
    for topic in selected:
        directory, command = CHECKS[topic]
        print(f"[{topic}]", flush=True)
        subprocess.run([sys.executable, "-B", *command], cwd=root / directory, check=True)

if __name__ == "__main__":
    main()
