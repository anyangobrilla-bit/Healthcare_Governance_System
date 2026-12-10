"""Run every test and verification script in a sensible order.

Usage:  python run_all_tests.py

Prepares the database, encryption key and test accounts first, so it
works on a fresh clone. Each script runs in its own process; the summary
at the end lists any script that failed.
"""
import subprocess
import sys
from pathlib import Path

from test_support import ensure_test_accounts

BASE_DIR = Path(__file__).resolve().parent

# Backup scripts run in this order because each uses the previous result.
BACKUP_ORDER = [
    "test_restore.py",
    "verify_encrypted_backup.py",
    "verify_restoration.py",
    "verify_restored_encryption.py",
]


def main():
    ensure_test_accounts()

    scripts = sorted(
        p.name for p in BASE_DIR.glob("test_*.py")
        if p.name not in BACKUP_ORDER and p.name != "test_support.py"
    )
    scripts += sorted(
        p.name for p in BASE_DIR.glob("verify_*.py") if p.name not in BACKUP_ORDER
    )
    scripts += BACKUP_ORDER

    failed = []
    for name in scripts:
        result = subprocess.run(
            [sys.executable, name], cwd=BASE_DIR,
            capture_output=True, text=True, stdin=subprocess.DEVNULL,
        )
        output = result.stdout + result.stderr
        bad = (
            result.returncode != 0
            or "FAIL:" in output
            or "Traceback" in output
            or "WARNING:" in output
        )
        print(f"{'FAIL' if bad else 'PASS'}  {name}")
        if bad:
            failed.append((name, output.strip().splitlines()[-5:]))

    print(f"\n{len(scripts) - len(failed)} of {len(scripts)} scripts passed.")
    for name, tail in failed:
        print(f"\n--- {name} ---")
        print("\n".join(tail))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
