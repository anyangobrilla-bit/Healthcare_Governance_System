import sqlite3
import sys
from pathlib import Path

from test_support import latest_restored_copy

# Compare the live database with the newest restored copy
# (run test_restore.py first to create one).
restored = latest_restored_copy()
if restored is None:
    sys.exit("No restored copy found. Run test_restore.py first.")

files = [
    Path(__file__).resolve().parent / "healthcare.db",
    restored
]

for file in files:
    connection = sqlite3.connect(file)

    integrity = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    patient_count = connection.execute(
        "SELECT COUNT(*) FROM patients"
    ).fetchone()[0]

    print("\nDatabase:", file)
    print("Integrity:", integrity)
    print("Patient records:", patient_count)

    connection.close()