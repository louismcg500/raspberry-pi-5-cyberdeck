# Raspberry Pi 5 Cyberdeck

## Project Overview

This project involves building a portable cyberdeck using a Raspberry Pi 5. The aim is to create a compact, custom-built computer with a touchscreen display, wireless keyboard and a custom Python monitoring dashboard.

The project combines hardware modification, Linux configuration and Python programming.

## Hardware

| Component | Specification |
|---|---|
| Main computer | Raspberry Pi 5 |
| Display | MHS 3.45-inch IPS touchscreen |
| Keyboard | Rii Mini X1 with integrated touchpad |
| Storage | SanDisk Extreme Pro 64GB microSD |
| Cooling | Official Raspberry Pi 5 Active Cooler |
| Power | Raspberry Pi power supply |
| Enclosure | Fishing tackle box (planned conversion) |

## Software

- Raspberry Pi OS
- Python 3
- Tkinter graphical interface
- SSH for remote access
- SCP for transferring files

## Python Monitoring Dashboard

A custom Python monitoring dashboard has been developed for the cyberdeck.

The dashboard uses Tkinter to provide a graphical interface for displaying Raspberry Pi system information.

The script is located in:

`scripts/cyberdeck_monitor.py`

Further development and testing are planned.

## Repository Structure

```text
raspberry-pi-5-cyberdeck/
│
├── README.md
│
├── docs/
│   ├── hardware.md
│   ├── software.md
│   └── troubleshooting.md
│
└── scripts/
    └── cyberdeck_monitor.py
```

## Current Progress

- [x] Raspberry Pi 5 configured
- [x] Touchscreen installed and tested
- [x] Keyboard and touchpad configured
- [x] SSH remote access established
- [x] Python monitoring dashboard created
- [x] Project documentation added to GitHub
- [ ] Custom enclosure construction
- [ ] Portable battery power
- [ ] Further dashboard development
- [ ] Automatic dashboard startup

## Future Plans

The next stages of the project will focus on designing and constructing the physical enclosure, improving portability and expanding the monitoring dashboard.

The long-term goal is to create a fully portable and functional Raspberry Pi 5 cyberdeck.
