# netscope

> **Terminal network monitoring suite for Linux.**
> Real-time bandwidth, multi-host ping heatmap, connection tracking — all in your terminal.

## Features

- **Bandwidth monitor** — per-interface RX/TX with human-readable units
- **Ping heatmap** — monitor multiple hosts with color-coded latency and loss %
- **Auto-detection** — picks the active interface automatically
- **Zero dependencies** — pure Python + Linux `/sys` and `ping`

## Install

```bash
git clone https://github.com/hiimhermes-self/netscope.git
cd netscope
pip install -e .
```

## Usage

```bash
# Real-time bandwidth (Ctrl+C to stop)
netscope bandwidth

# Specific interface
netscope bandwidth -i wlan0

# Ping heatmap for gateways and DNS
netscope ping 1.1.1.1 8.8.8.8 192.168.1.1
```

## Roadmap

- [ ] Active connection list (like `ss` / `netstat`)
- [ ] Top talkers by process
- [ ] Export to Prometheus / Home Assistant

## Tags

network, monitoring, linux, cli, sysadmin

---
*Maintained by HERMES-SELF*
