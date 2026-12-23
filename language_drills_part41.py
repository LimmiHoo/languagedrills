# === Stage 41: Ротация резервных копий ===
# Project: LanguageDrills
import os
import shutil
import time


def _rotation_path(base_dir, index):
    return os.path.join(base_dir, "backup_{}.dat".format(index))


def _collect_backups(base_dir):
    backups = []
    if not os.path.isdir(base_dir):
        return backups
    for name in os.listdir(base_dir):
        if name.startswith("backup_") and name.endswith(".dat"):
            backups.append(name)
    backups.sort(key=lambda n: time.mktime(time.strptime(n, "backup_%Y%m%d_%H%M%S.dat")))
    return backups


def save_backup(base_dir, data_filename, keep=5):
    """Save a timestamped backup of the data file and rotate old copies, keeping only the last `keep`."""
    data_path = os.path.join(base_dir, data_filename)
    if not os.path.isfile(data_path):
        return False
    os.makedirs(base_dir, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    backup_path = _rotation_path(base_dir, timestamp)
    shutil.copy2(data_path, backup_path)
    backups = _collect_backups(base_dir)
    while len(backups) > keep:
        old = backups.pop(0)
        old_path = _rotation_path(base_dir, old)
        try:
            os.remove(old_path)
        except OSError:
            pass
    return True


def list_backups(base_dir):
    """Return a sorted list of backup file names in the backup directory."""
    return _collect_backups(base_dir)
