import csv
import cantools

# Load DBC file
db = cantools.database.load_file("dbc/vehicle.dbc")

filename = "data/vehicle_log.csv"

print("=" * 60)
print("      CAN VEHICLE HEALTH DECODER USING DBC")
print("=" * 60)

with open(filename, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # CAN ID from CSV
        can_id = int(row["CAN_ID"], 16)

        # Convert "65 196 9 90..." into bytes
        data = bytes(map(int, row["Data"].split()))

        # Decode using DBC
        decoded = db.decode_message(can_id, data)

        speed = decoded["Speed"]
        rpm = decoded["RPM"]
        temperature = decoded["Temperature"]
        fuel = decoded["Fuel"]
        battery = decoded["Battery"]

        # Vehicle Health Monitoring
        warnings = []

        if temperature > 100:
            warnings.append("High Engine Temperature")

        if fuel < 10:
            warnings.append("Low Fuel Level")

        if battery < 11.5:
            warnings.append("Low Battery Voltage")

        if rpm > 6000:
            warnings.append("High Engine RPM")

        print("\n" + "-" * 60)
        print("Timestamp :", row["Timestamp"])
        print("CAN ID    :", row["CAN_ID"])
        print("Speed     :", speed, "km/h")
        print("RPM       :", rpm)
        print("Temp      :", temperature, "°C")
        print("Fuel      :", fuel, "%")
        print("Battery   :", battery, "V")

        print("\nVehicle Status")

        if len(warnings) == 0:
            print("HEALTHY")
        else:
            print("WARNING")
            for warning in warnings:
                print("->", warning)

print("\n" + "=" * 60)
print("Decoding Completed Successfully")
print("=" * 60)