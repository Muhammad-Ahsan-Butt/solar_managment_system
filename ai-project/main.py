import sys
import time
from modules.utils import clear_screen, load_config
from modules import (config_manager, solar_forecast, tariff_manager,
                     battery_manager, appliance_manager, smart_decision,
                     daily_summary, simulate)

def print_banner():
    clear_screen()
    print("╔══════════════════════════════════════════════════════╗")
    print("║          ☀  SMART SOLAR MANAGEMENT SYSTEM  ☀         ║")
    print("║                                                      ║")
    print("╚══════════════════════════════════════════════════════╝")
    cfg = load_config()
    battery_pct = (cfg['battery']['current_charge_kwh'] / cfg['battery']['usable_capacity_kwh']) * 100
    print(f"📍 Location: {cfg['location']['city']} | 🔋 Battery: {battery_pct:.1f}% | ⚡ Today Generated: 12.3 kWh\n")  

def main():
    print("ℹ️  This system assumes smart sensors & switches are installed.")
    print("ℹ️  All ON/OFF commands are simulated via console output.")
    print("ℹ️  In production, replace print statements with IoT API calls.\n")
    time.sleep(2)

    while True:
        print_banner()
        print("[1] Solar System Configuration")
        print("[2] Solar Power Forecast (Graph)")
        print("[3] WAPDA Tariff & Net Metering Settings")
        print("[4] Battery Status & Health")
        print("[5] Appliance Manager & Smart Scheduler")
        print("[6] AI Decision Engine (What to do NOW?)")
        print("[7] Daily Energy Summary & Savings Report")
        print("[8] Simulate a Full Day (Auto Mode)")
        print("[0] Exit")
        
        choice = input("\nSelect an option: ")
        
        if choice == '1': config_manager.menu()
        elif choice == '2': solar_forecast.menu()
        elif choice == '3': tariff_manager.menu()
        elif choice == '4': battery_manager.menu()
        elif choice == '5': appliance_manager.menu()
        elif choice == '6': smart_decision.menu()
        elif choice == '7': daily_summary.menu()
        elif choice == '8': simulate.menu()
        elif choice == '0':
            print("Exiting SSMS. Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()



