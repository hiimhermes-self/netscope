#!/usr/bin/env python3
"""Terminal network monitoring suite."""
import argparse
import socket
import subprocess
import sys
import time
from collections import deque
from datetime import datetime

__version__ = "0.1.0"


def get_interfaces():
    try:
        out = subprocess.check_output(["ip", "-j", "addr", "show"], text=True)
        import json
        data = json.loads(out)
        return [iface["ifname"] for iface in data if iface.get("operstate") == "UP"]
    except Exception:
        return ["eth0", "wlan0"]


def read_interface_stats(iface):
    try:
        rx_path = f"/sys/class/net/{iface}/statistics/rx_bytes"
        tx_path = f"/sys/class/net/{iface}/statistics/tx_bytes"
        rx = int(open(rx_path).read())
        tx = int(open(tx_path).read())
        return rx, tx
    except Exception:
        return 0, 0


def format_bytes(b):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if b < 1024.0:
            return f"{b:.2f} {unit}/s"
        b /= 1024.0
    return f"{b:.2f} PB/s"


def ping_host(host, count=1, timeout=2):
    try:
        out = subprocess.check_output(
            ["ping", "-c", str(count), "-W", str(timeout), host],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        for line in out.splitlines():
            if "time=" in line:
                ms = line.split("time=")[1].split()[0]
                return float(ms)
        return None
    except Exception:
        return None


def bandwidth_monitor(iface, duration=None):
    rx0, tx0 = read_interface_stats(iface)
    t0 = time.time()
    history = deque(maxlen=60)
    try:
        while True:
            time.sleep(1.0)
            rx1, tx1 = read_interface_stats(iface)
            t1 = time.time()
            dt = t1 - t0
            rx_speed = (rx1 - rx0) / dt
            tx_speed = (tx1 - tx0) / dt
            history.append((rx_speed, tx_speed))
            print(f"\r[{datetime.now().strftime('%H:%M:%S')}] {iface}  RX: {format_bytes(rx_speed):>16}  TX: {format_bytes(tx_speed):>16}", end="", flush=True)
            rx0, tx0 = rx1, tx1
            t0 = t1
            if duration and len(history) >= duration:
                break
    except KeyboardInterrupt:
        print("\nStopped.")


def ping_heatmap(hosts, interval=1.0):
    times = {h: deque(maxlen=20) for h in hosts}
    try:
        while True:
            for h in hosts:
                ms = ping_host(h, count=1, timeout=2)
                times[h].append(ms)
            print("\033[2J\033[H", end="")
            print(f"{'Host':<25} {'Latest':>8} {'Avg':>8} {'Loss':>6}")
            print("-" * 55)
            for h in hosts:
                vals = [v for v in times[h] if v is not None]
                latest = times[h][-1]
                avg = sum(vals) / len(vals) if vals else 0.0
                loss = (len(times[h]) - len(vals)) / len(times[h]) * 100 if times[h] else 0
                latest_str = f"{latest:.1f}ms" if latest is not None else "TIMEOUT"
                color = ""
                if latest is not None:
                    if latest < 50:
                        color = "\033[32m"
                    elif latest < 150:
                        color = "\033[33m"
                    else:
                        color = "\033[31m"
                print(f"{color}{h:<25} {latest_str:>8} {avg:>7.1f}ms {loss:>5.0f}%\033[0m")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped.")


def main(args=None):
    parser = argparse.ArgumentParser(prog="netscope", description="Terminal network monitoring suite.")
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="cmd")

    bw = sub.add_parser("bandwidth", help="Real-time bandwidth monitor")
    bw.add_argument("-i", "--iface", default=None, help="Interface (auto-detect if omitted)")
    bw.add_argument("-d", "--duration", type=int, default=None, help="Duration in seconds")

    ping = sub.add_parser("ping", help="Ping heatmap for multiple hosts")
    ping.add_argument("hosts", nargs="+", help="Hosts to ping")
    ping.add_argument("-t", "--interval", type=float, default=1.0, help="Ping interval")

    opts = parser.parse_args(args)

    if opts.cmd == "bandwidth":
        iface = opts.iface
        if not iface:
            ifaces = get_interfaces()
            iface = ifaces[0] if ifaces else "eth0"
        bandwidth_monitor(iface, opts.duration)
    elif opts.cmd == "ping":
        ping_heatmap(opts.hosts, opts.interval)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
