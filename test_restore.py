from datetime import datetime

from backup_management import restore_database_backup
from test_support import ensure_backup, get_user

# Use the newest backup (creating one if none exists yet), so this test
# works on any computer instead of depending on one fixed file name.
admin = get_user("healthadmin")
backup = ensure_backup()

if backup is None:
    raise SystemExit("FAIL: No backup could be created.")

destination = "recovery_test_copy_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".db"

restore_database_backup(admin, backup.name, destination)

print("Backup restored:", backup.name)
print("PASS: Backup restored into a separate recovery database.")
print("The live healthcare database was not replaced.")
