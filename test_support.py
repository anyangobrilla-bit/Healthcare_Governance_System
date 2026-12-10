"""Shared helpers so the test scripts work on any computer.

Several tests check the permissions of specific staff accounts, and the
backup tests need a real backup to work with. On the original development
machine those accounts and backups already existed. These helpers create
them when they are missing, so a fresh clone can run every test.
"""
import secrets
from pathlib import Path

from auth import create_user
from database import get_connection, initialize_database

BASE_DIR = Path(__file__).resolve().parent
BACKUP_DIR = BASE_DIR / "backups"
RESTORE_DIR = BACKUP_DIR / "restored_copies"

# username, full name, role
TEST_ACCOUNTS = [
    ("healthadmin", "Test Administrator", "Admin"),
    ("doctor_test", "Test Doctor", "Doctor"),
    ("nursetest", "Test Nurse", "Nurse"),
    ("receptiontest", "Test Receptionist", "Receptionist"),
    ("ittest", "Test IT Officer", "IT Officer"),
    ("inactive_security_test", "Inactive Test Account", "Nurse"),
]
TEST_BRANCH = "Nairobi Main Branch"


def ensure_test_accounts():
    """Create the standard test accounts if they do not exist yet."""
    initialize_database()
    from encryption import KEY_FILE, generate_key
    from mfa import prepare_mfa_table
    from patient_records import prepare_patient_table
    from auth import prepare_login_attempts_table
    prepare_patient_table()
    prepare_mfa_table()
    prepare_login_attempts_table()
    with get_connection() as connection:
        user_count = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    # Only create a key for a brand-new database; never replace a lost key
    # for existing encrypted data.
    if user_count == 0 and not KEY_FILE.exists():
        generate_key()
    with get_connection() as connection:
        existing = {
            row["username"]
            for row in connection.execute("SELECT username FROM users")
        }
    for username, full_name, role in TEST_ACCOUNTS:
        if username not in existing:
            # Random password: these tests never log in with it.
            create_user(full_name, username, secrets.token_urlsafe(16), role, TEST_BRANCH)
    with get_connection() as connection:
        connection.execute(
            "UPDATE users SET is_active = 0 WHERE username = 'inactive_security_test'"
        )


def get_user(username):
    """Return a test account as the user dictionary the app expects."""
    ensure_test_accounts()
    with get_connection() as connection:
        row = connection.execute(
            """SELECT user_id, full_name, username, role, branch
               FROM users WHERE username = ?""",
            (username,),
        ).fetchone()
    return dict(row) if row else None


def latest_backup():
    """Newest backup file, or None if there is none."""
    files = sorted(
        list(BACKUP_DIR.glob("healthcare_backup_*.db.enc"))
        + list(BACKUP_DIR.glob("healthcare_backup_*.db")),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    return files[0] if files else None


def ensure_backup():
    """Return the newest backup, creating one first if none exists."""
    from backup_management import create_database_backup

    backup = latest_backup()
    if backup is None:
        create_database_backup(get_user("healthadmin"))
        backup = latest_backup()
    return backup


def latest_restored_copy():
    """Newest database restored into backups/restored_copies, or None."""
    files = sorted(
        RESTORE_DIR.glob("*.db"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    return files[0] if files else None
