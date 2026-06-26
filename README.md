# CAN Vehicle Health Monitoring

A simple Python project that simulates CAN vehicle data, decodes it using a DBC file, monitors vehicle health conditions, and displays alerts in a dashboard.

## Project Overview

This project includes:
- `simulator/simulator.py`: generates simulated CAN frames and writes them to `data/vehicle_log.csv`.
- `decoder/decoder.py`: reads the CAN log, decodes messages with `dbc/vehicle.dbc`, and prints health warnings.
- `dashboard/dashboard.py`: shows live vehicle values, health status, and diagnostic trouble codes (DTCs) in a GUI.
- `main.py`: provides a menu interface to start the simulator, run the decoder, or open the dashboard.

## Requirements

- Python 3.8 or newer
- `cantools` package

Install the required package with:

```bash
pip install cantools
```

## Setup and Execution

1. Open a terminal in the project root folder:
   `C:\Users\Admin\OneDrive\can based project\CAN_Vehicle_Health_Monitoring`

2. Start the CAN simulator first in this terminal:

```bash
python simulator/simulator.py
```

3. Open a second terminal in the same project root and start the main menu while the simulator is running:

```bash
python main.py
```

4. From the main menu:
   - `1` - Start CAN Simulator: begins generating simulated vehicle CAN data into `data/vehicle_log.csv`.
   - `2` - Decode CAN Log: reads the saved CAN log and prints decoded vehicle values and warning alerts.
   - `3` - Open Dashboard: opens the Tkinter dashboard for live vehicle status and alerts.
   - `4` - Exit

5. Use the menu to open the dashboard while the simulator is running so it can read live generated data.

## Vehicle Health Monitoring and Alerts

The system monitors key vehicle values and shows alerts when thresholds are exceeded:

- Engine temperature above 100°C → `High Engine Temperature`
- Fuel below 10% → `Low Fuel Level`
- Battery voltage below 11.5 V → `Low Battery Voltage`
- RPM above 6000 → `High Engine RPM`

### Alerts in Dashboard

When the dashboard runs, it reads the latest data from `data/vehicle_log.csv`, decodes it using `dbc/vehicle.dbc`, and updates:

- Speed
- RPM
- Temperature
- Fuel
- Battery voltage
- Vehicle status: `HEALTHY` or `WARNING`
- Diagnostic Trouble Codes (DTCs) when warnings are active

## Recommended Run Flow

1. Start the simulator (`1` in the main menu).
2. Open the dashboard (`3` in the main menu) to view live status and alerts.
3. Optionally decode the log (`2` in the main menu) to see command-line output of health warnings.

## Notes

- The dashboard updates every second from the CSV log.
- The decoder prints warnings and health status based on the decoded CAN data.
- If you want external notifications (email, SMS, etc.), add an alerting layer that sends messages when the dashboard or decoder detects warning conditions.
