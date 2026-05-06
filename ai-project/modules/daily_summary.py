import json
from .utils import clear_screen

def menu():
    clear_screen()
    try:
        with open('daily_log.json', 'r') as f:
            logs = json.load(f)
            today = logs[-1]
            
        print(f"📊 DAILY ENERGY REPORT — {today['date']}")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"☀️  Solar Generated     : {today['solar_generated_kwh']} kWh")
        print(f"🏠  Home Consumed       : {today['home_consumed_kwh']} kWh")
        print(f"🔋  Battery Charged     : {today['battery_charged_kwh']} kWh")
        print(f"📤  Exported to Grid    : {today['exported_kwh']} kWh")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        savings = (today['home_consumed_kwh'] * 27) + (today['exported_kwh'] * 19)
        print(f"💵  Total Benefit Today : PKR {savings:.2f}")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        input("Press Enter to return...")
    except FileNotFoundError:
        print("No log data available yet.")
        input("Press Enter...")
