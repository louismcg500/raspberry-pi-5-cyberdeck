import tkinter as tk
import subprocess
import psutil
import re
import glob
import os

BG = "#151923"
CARD = "#222a38"
WHITE = "#ffffff"
MUTED = "#aab4c5"
GREEN = "#55df9a"
ORANGE = "#ffb454"
RED = "#ff6262"

root = tk.Tk()
root.title("Cyberdeck Monitor")
root.configure(bg=BG)
root.attributes("-fullscreen", True)
root.bind("<Escape>", lambda event: root.destroy())

def get_command(command):
    try:
        return subprocess.check_output(
            command, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return "Unavailable"

def get_temperature():
    result = get_command(["vcgencmd", "measure_temp"])
    match = re.search(r"temp=([\d.]+)", result)
    return f"{match.group(1)} °C" if match else "Unavailable"

def get_clock():
    result = get_command(["vcgencmd", "measure_clock", "arm"])
    match = re.search(r"=(\d+)", result)
    return f"{int(match.group(1)) / 1000000:.0f} MHz" if match else "Unavailable"

def get_fan():
    for path in glob.glob("/sys/class/thermal/cooling_device*"):
        try:
            with open(path + "/type") as f:
                if "pwm-fan" in f.read().lower():
                    with open(path + "/cur_state") as f:
                        return "ON" if int(f.read()) > 0 else "OFF"
        except Exception:
            pass
    return "Unavailable"

def make_card(parent, title, variable, colour):
    frame = tk.Frame(parent, bg=CARD, padx=12, pady=8)
    tk.Label(frame, text=title, bg=CARD, fg=MUTED,
             font=("Arial", 10, "bold")).pack(anchor="w")
    tk.Label(frame, textvariable=variable, bg=CARD, fg=colour,
             font=("Arial", 23, "bold")).pack(anchor="w")
    return frame

tk.Label(root, text="CYBERDECK  /  SYSTEM MONITOR",
         bg=BG, fg=WHITE, font=("Arial", 15, "bold")).pack(pady=8)

temperature = tk.StringVar(value="-- °C")
clock = tk.StringVar(value="-- MHz")
cpu = tk.StringVar(value="-- %")
memory = tk.StringVar(value="-- %")
fan = tk.StringVar(value="--")

grid = tk.Frame(root, bg=BG)
grid.pack(fill="both", expand=True, padx=10, pady=4)

make_card(grid, "CPU TEMPERATURE", temperature, GREEN).grid(
    row=0, column=0, sticky="nsew", padx=4, pady=4)
make_card(grid, "CPU CLOCK SPEED", clock, WHITE).grid(
    row=0, column=1, sticky="nsew", padx=4, pady=4)
make_card(grid, "CPU USAGE", cpu, ORANGE).grid(
    row=1, column=0, sticky="nsew", padx=4, pady=4)
make_card(grid, "MEMORY USAGE", memory, WHITE).grid(
    row=1, column=1, sticky="nsew", padx=4, pady=4)

grid.columnconfigure(0, weight=1)
grid.columnconfigure(1, weight=1)
grid.rowconfigure(0, weight=1)
grid.rowconfigure(1, weight=1)

fan_label = tk.Label(root, textvariable=fan, bg=BG, fg=GREEN,
                     font=("Arial", 11, "bold"))
fan_label.pack(pady=5)

def update():
    temp_text = get_temperature()
    temperature.set(temp_text)

    if "Unavailable" not in temp_text:
        temp = float(temp_text.split()[0])
        temperature_colour = GREEN if temp < 60 else ORANGE if temp < 75 else RED
        # Update the temperature display colour.
        for widget in grid.winfo_children():
            if widget.winfo_children()[0].cget("text") == "CPU TEMPERATURE":
                widget.winfo_children()[1].config(fg=temperature_colour)

    clock.set(get_clock())
    cpu.set(f"{psutil.cpu_percent()} %")
    memory.set(f"{psutil.virtual_memory().percent:.0f} %")
    fan.set("COOLING FAN: " + get_fan())

    root.after(1500, update)

update()
root.mainloop()
