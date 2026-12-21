
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# Project directories
EBPF_DIR = BASE_DIR / "ebpf"
MONITORS_DIR = BASE_DIR / "monitors"
DETECTION_DIR = BASE_DIR / "detection"
DATABASE_DIR = BASE_DIR / "database"
LOGS_DIR = BASE_DIR / "logs"

# Database configuration
DATABASE_PATH = DATABASE_DIR / "kernelguard.db"

# Log configuration
LOG_FILE = LOGS_DIR / "security.log"

# Dashboard configuration
HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# Security configuration
MAX_EVENTS = 1000

# Ensure required directories exist
for directory in [
    EBPF_DIR,
    MONITORS_DIR,
    DETECTION_DIR,
    DATABASE_DIR,
    LOGS_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)

print("KernelGuard configuration loaded successfully!")
print(f"Project directory: {BASE_DIR}")
print(f"Database location: {DATABASE_PATH}")
print(f"Log location: {LOG_FILE}")
