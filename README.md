# IT Helpdesk Toolkit

A CLI-based IT diagnostic tool that simulates real helpdesk first-response checks.

## Features

| Option | Feature |
|---|---|
| 1 | System Health Report — OS, CPU, RAM, Disk |
| 2 | Ping Monitor — check if hosts are online |
| 3 | Log Analyzer — scan log files for errors and warnings |
| 4 | Disk Warning — alert if disk usage is high |
| 5 | Export Report — save report as .txt file |

## Setup

```bash
pip install psutil
python toolkit.py
```

## Tech Stack

- Python 3
- psutil — system stats
- os, socket, platform, datetime — standard Python libraries

## Author

Mahmoud Zangri — [github.com/mahmoudz2000](https://github.com/mahmoudz2000)