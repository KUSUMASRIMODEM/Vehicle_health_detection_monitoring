import subprocess
import sys

def menu():
    while True:
        print("\n" + "=" * 50)
        print("   CAN VEHICLE HEALTH MONITORING SYSTEM")
        print("=" * 50)
        print("1. Start CAN Simulator")
        print("2. Decode CAN Log")
        print("3. Open Dashboard")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            print("\nStarting CAN Simulator...\n")
            subprocess.run([sys.executable, "simulator/simulator.py"])

        elif choice == "2":
            print("\nStarting Decoder...\n")
            subprocess.run([sys.executable, "decoder/decoder.py"])

        elif choice == "3":
            print("\nOpening Dashboard...\n")
            subprocess.run([sys.executable, "dashboard/dashboard.py"])

        elif choice == "4":
            print("\nThank you for using the CAN Vehicle Health Monitoring System.")
            break

        else:
            print("\nInvalid choice! Please enter 1 to 4.")

if __name__ == "__main__":
    menu()