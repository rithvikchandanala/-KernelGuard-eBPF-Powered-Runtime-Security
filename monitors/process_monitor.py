
import time
import psutil

from monitors.event_collector import collect_event


def get_running_processes():
    """Get information about currently running processes."""

    processes = {}

    for process in psutil.process_iter(
        ["pid", "ppid", "name", "username"]
    ):
        try:
            info = process.info

            processes[info["pid"]] = {
                "pid": info["pid"],
                "ppid": info["ppid"],
                "name": info["name"] or "Unknown",
                "username": info["username"] or "Unknown"
            }

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    return processes


def monitor_processes(interval=2):
    """Detect newly appearing processes."""

    print("===================================")
    print("       KERNELGUARD MONITOR")
    print("===================================")
    print("Process monitoring started...")
    print("Press Ctrl+C to stop.\n")

    known_processes = get_running_processes()

    try:
        while True:
            current_processes = get_running_processes()

            new_pids = current_processes.keys() - known_processes.keys()

            for pid in new_pids:
                process_data = current_processes[pid]

                event = {
                    "event_type": "PROCESS_STARTED",
                    **process_data
                }

                collect_event(event)

            known_processes = current_processes

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nProcess monitoring stopped.")


if __name__ == "__main__":
    monitor_processes()

