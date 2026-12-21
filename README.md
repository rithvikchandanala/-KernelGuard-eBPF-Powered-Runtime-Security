# -KernelGuard-eBPF-Powered-Runtime-Security

1. Project Overview

KernelGuard is a Python-based runtime security monitoring project designed to monitor system activities, observe running processes, and identify potentially suspicious behavior.

The project aims to use eBPF (Extended Berkeley Packet Filter) technology to monitor selected activities at the Linux kernel level and Python to process events, apply security rules, maintain logs, and display security information through a web dashboard.

The main goal is to develop a runtime security monitoring system that helps understand and detect unusual system activities.

2. Project Objectives

- Monitor running system processes.
- Capture selected runtime events using eBPF.
- Monitor selected file-related activities.
- Identify potentially suspicious activities.
- Develop a rule-based threat detection engine.
- Store security events in an SQLite database.
- Maintain security logs.
- Develop a web-based security dashboard.
- Test and document all project modules.

3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main application development |
| C | eBPF program development |
| eBPF | Linux kernel event monitoring |
| BCC | Python and eBPF integration |
| Flask | Web dashboard development |
| HTML | Dashboard structure |
| CSS |
