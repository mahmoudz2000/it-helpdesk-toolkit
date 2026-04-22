import platform
import datetime
import psutil
import socket
import os

def main_menu():
    print("=" * 30)
    print("     IT HELPDESK TOOLKIT")
    print("=" * 30)
    print("1. System Health Report")
    print("2. Ping Monitor")
    print("3. Log Analyzer")
    print("4. Disk Warning")
    print("5. Export Report to File")
    print("0. Exit")
    print("=" * 30)
    choice = input("Choose an option: ")
    return choice

def system_health():
    print("=" * 30)
    print("     SYSTEM HEALTH REPORT")
    print("=" * 30)
    print("OS      :", platform.system(), platform.release())
    print("Host    :", platform.node())
    print("Time    :", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("-" * 30)
    print("CPU Usage  :", psutil.cpu_percent(interval=1), "%")
    print("CPU Cores  :", psutil.cpu_count())
    print("-" * 30)
    ram = psutil.virtual_memory()
    print("RAM Total  :", round(ram.total / (1024**3), 2), "GB")
    print("RAM Used   :", round(ram.used / (1024**3), 2), "GB")
    print("RAM Usage  :", ram.percent, "%")
    print("-" * 30)
    disk = psutil.disk_usage("/")
    print("Disk Total :", round(disk.total / (1024**3), 2), "GB")
    print("Disk Free  :", round(disk.free / (1024**3), 2), "GB")
    print("Disk Usage :", disk.percent, "%")

def ping_monitor():
    print("=" * 30)
    print("     PING MONITOR")
    print("=" * 30)
    hosts = ["google.com", "github.com", "8.8.8.8"]
    for host in hosts:
        response = os.system("ping -n 1 " + host + " > nul 2>&1")
        if response == 0:
            print(host, ": ONLINE ✅")
        else:
            print(host, ": OFFLINE ❌")


def log_analyzer():
    print("=" * 30)
    print("     LOG ANALYZER")
    print("=" * 30)
    filename = input("Enter log file path: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    errors = 0
    warnings = 0
    with open(filename, "r") as f:
        for line in f:
            if "ERROR" in line.upper():
                errors += 1
                print(" ERROR :", line.strip())
            elif "WARNING" in line.upper():
                warnings += 1
                print(" WARNING :", line.strip())
    print("-" * 30)
    print("Total Errors   :", errors)
    print("Total Warnings :", warnings)


def disk_warning():
    print("=" * 30)
    print("     DISK WARNING")
    print("=" * 30)
    disk = psutil.disk_usage("/")
    percent = disk.percent
    free_gb = round(disk.free / (1024**3), 2)
    print("Disk Usage :", percent, "%")
    print("Free Space :", free_gb, "GB")
    if percent >= 90:
        print("CRITICAL: Disk almost full!")
    elif percent >= 70:
        print("WARNING: Disk usage is high!")
    else:
        print("OK: Disk is healthy")

def export_report():
    filename = "report_" + datetime.datetime.now().strftime("%d-%m-%Y_%H-%M-%S") + ".txt"
    with open(filename, "w") as f:
        f.write("SYSTEM HEALTH REPORT\n")
        f.write("=" * 30 + "\n")
        f.write("OS      : " + platform.system() + " " + platform.release() + "\n")
        f.write("Host    : " + platform.node() + "\n")
        f.write("Time    : " + datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S") + "\n")
        ram = psutil.virtual_memory()
        f.write("RAM Usage : " + str(ram.percent) + "%\n")
        disk = psutil.disk_usage("/")
        f.write("Disk Usage: " + str(disk.percent) + "%\n")
    print("Report saved as:", filename)


while True:
    option = main_menu()
    if option == "0":
        print("Goodbye!")
        break
    elif option == "1":
        system_health()
    elif option == "2":
        ping_monitor()
    elif option == "3":
        log_analyzer()
    elif option == "4":
        disk_warning()
    elif option == "5":
        export_report()
    else:
        print("Coming soon...")

