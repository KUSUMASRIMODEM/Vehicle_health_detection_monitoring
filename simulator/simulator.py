import csv
import random
import time
from datetime import datetime

from pathlib import Path

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)

filename = data_folder / "vehicle_log.csv"

# Create CSV file
with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "CAN_ID", "Data"])

print("======================================")
print("     CAN ECU Simulator Started")
print("======================================")

while True:

    # Generate vehicle values
    speed = random.randint(0, 180)
    rpm = random.randint(700, 6000)
    temperature = random.randint(70, 120)
    fuel = random.randint(0, 100)
    battery = random.randint(115, 145)

    # Convert RPM into two bytes
    rpm_low = rpm & 0xFF
    rpm_high = (rpm >> 8) & 0xFF

    # Create 8-byte CAN frame
    can_data = [
        speed,
        rpm_low,
        rpm_high,
        temperature,
        fuel,
        battery,
        0,
        0
    ]

    timestamp = datetime.now().strftime("%H:%M:%S")

    # Show ECU transmission
    print("\n--------------------------------------")
    print("Timestamp :", timestamp)
    print("CAN ID    : 0x100")
    print("CAN Data  :", can_data)

    # Save CAN frame
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            "0x100",
            " ".join(map(str, can_data))
        ])

    time.sleep(1)