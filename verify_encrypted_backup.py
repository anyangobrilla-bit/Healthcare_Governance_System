import sqlite3
from pathlib import Path

from encryption import ENCRYPTION_PREFIX, decrypt_value

from test_support import ensure_backup

# Check the newest backup (creating one if none exists yet).
BACKUP_PATH = ensure_backup()

print("ENCRYPTED BACKUP VERIFICATION")
print("--------------------------------")

if BACKUP_PATH is None or not BACKUP_PATH.exists():
    raise FileNotFoundError("Backup file not found.")

print("Backup file:", BACKUP_PATH.name)

# Current backups (.db.enc) are encrypted as a whole file. A readable
# SQLite file always starts with this header, so an encrypted backup
# must not.
if BACKUP_PATH.name.endswith(".db.enc"):
    header = BACKUP_PATH.read_bytes()[:16]
    if header == b"SQLite format 3\x00":
        raise SystemExit("FAIL: Backup is readable as plain SQLite.")
    print("Whole-file encryption: PASS (not readable as SQLite)")
    print("Run test_restore.py and verify_restored_encryption.py to check")
    print("that the backup decrypts and its patient fields stay encrypted.")
    raise SystemExit(0)

connection = sqlite3.connect(BACKUP_PATH)

try:
    integrity = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    rows = connection.execute("""
        SELECT full_name, date_of_birth, gender,
               phone_number, medical_history, care_notes
        FROM patients
    """).fetchall()

    encrypted = 0
    plaintext = 0
    verified = 0

    for row in rows:
        for value in row:
            if value is None or value == "":
                continue

            if value.startswith(ENCRYPTION_PREFIX):
                encrypted += 1
                decrypt_value(value)
                verified += 1
            else:
                plaintext += 1

    print("Backup exists: True")
    print("Integrity:", integrity)
    print("Patient records:", len(rows))
    print("Encrypted fields:", encrypted)
    print("Plaintext fields:", plaintext)
    print("Successful decryption checks:", verified)

    if integrity == "ok" and plaintext == 0 and encrypted == verified:
        print("\nPASS: Encrypted backup verified successfully.")
    else:
        print("\nWARNING: Backup verification requires investigation.")

finally:
    connection.close()