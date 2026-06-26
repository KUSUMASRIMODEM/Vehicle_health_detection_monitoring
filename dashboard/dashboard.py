import tkinter as tk
import csv
import cantools

# -----------------------------
# Load DBC File
# -----------------------------
db = cantools.database.load_file("dbc/vehicle.dbc")

# -----------------------------
# Create Window
# -----------------------------
window = tk.Tk()
window.title("CAN Vehicle Health Dashboard")
window.geometry("650x550")
window.configure(bg="white")

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    window,
    text="CAN VEHICLE HEALTH DASHBOARD",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="navy"
)
title.pack(pady=15)

# -----------------------------
# Vehicle Data Labels
# -----------------------------
speed_label = tk.Label(window, font=("Arial", 14), bg="white")
rpm_label = tk.Label(window, font=("Arial", 14), bg="white")
temp_label = tk.Label(window, font=("Arial", 14), bg="white")
fuel_label = tk.Label(window, font=("Arial", 14), bg="white")
battery_label = tk.Label(window, font=("Arial", 14), bg="white")

speed_label.pack(pady=4)
rpm_label.pack(pady=4)
temp_label.pack(pady=4)
fuel_label.pack(pady=4)
battery_label.pack(pady=4)

# -----------------------------
# Vehicle Status
# -----------------------------
status_label = tk.Label(
    window,
    font=("Arial", 18, "bold"),
    bg="white"
)
status_label.pack(pady=15)

# -----------------------------
# DTC Heading
# -----------------------------
dtc_title = tk.Label(
    window,
    text="Diagnostic Trouble Codes",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="darkred"
)
dtc_title.pack()

# -----------------------------
# DTC Label
# -----------------------------
dtc_label = tk.Label(
    window,
    font=("Arial", 12),
    justify="left",
    bg="white",
    fg="red"
)
dtc_label.pack(pady=10)


# -----------------------------
# Update Dashboard
# -----------------------------
def update_dashboard():

    with open("data/vehicle_log.csv", "r") as file:

        rows = list(csv.DictReader(file))

        if len(rows) == 0:
            window.after(1000, update_dashboard)
            return

        latest = rows[-1]

        can_id = int(latest["CAN_ID"], 16)

        data = bytes(map(int, latest["Data"].split()))

        decoded = db.decode_message(can_id, data)

        speed = decoded["Speed"]
        rpm = decoded["RPM"]
        temp = decoded["Temperature"]
        fuel = decoded["Fuel"]
        battery = decoded["Battery"]

        # -----------------------------
        # Display Vehicle Values
        # -----------------------------
        speed_label.config(text=f"🚗 Speed            : {speed} km/h")
        rpm_label.config(text=f"⚙ RPM              : {rpm}")
        temp_label.config(text=f"🌡 Temperature      : {temp} °C")
        fuel_label.config(text=f"⛽ Fuel             : {fuel} %")
        battery_label.config(text=f"🔋 Battery          : {battery:.1f} V")

        # -----------------------------
        # Vehicle Health Check
        # -----------------------------
        warnings = []
        dtcs = []

        if temp > 100:
            warnings.append("High Engine Temperature")
            dtcs.append("P0217 - Engine Over Temperature")

        if fuel < 10:
            warnings.append("Low Fuel Level")
            dtcs.append("P0462 - Fuel Level Low")

        if battery < 11.5:
            warnings.append("Low Battery Voltage")
            dtcs.append("P0562 - System Voltage Low")

        if rpm > 6000:
            warnings.append("High Engine RPM")
            dtcs.append("P0219 - Engine Overspeed")

        # -----------------------------
        # Vehicle Status
        # -----------------------------
        if len(dtcs) == 0:

            status_label.config(
                text="🟢 VEHICLE STATUS : HEALTHY",
                fg="green"
            )

            dtc_label.config(
                text="No Diagnostic Trouble Codes"
            )

        else:

            status_label.config(
                text="🔴 VEHICLE STATUS : WARNING",
                fg="red"
            )

            dtc_label.config(
                text="\n".join(dtcs)
            )

    window.after(1000, update_dashboard)


# -----------------------------
# Start Dashboard
# -----------------------------
update_dashboard()

window.mainloop()