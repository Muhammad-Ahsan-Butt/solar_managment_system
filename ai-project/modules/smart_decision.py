import time
from datetime import datetime
from .utils import load_config, clear_screen, is_peak_hour

def menu():
    cfg = load_config()
    try:
        while True:
            clear_screen()
            now = datetime.now()
            hour = now.hour
            bat_pct = (cfg['battery']['current_charge_kwh'] / cfg['battery']['usable_capacity_kwh']) * 100
            
            # Simulated current state
            solar_now = 2.1 if 8 <= hour <= 16 else 0.0
            load_now = sum([a['power_w'] for a in cfg['appliances'] if a['is_on']]) / 1000
            is_peak = is_peak_hour(hour, cfg['wapda']['peak_hours'])
            
            #  Rule  Engine  Logic 
            exporting = 0.0
            source = "☀️ SOLAR"
            if solar_now > load_now:
                source = "☀️ SOLAR"
                exporting = solar_now - load_now
            elif solar_now > 0:
                source = "☀️ SOLAR + 🔋 BATT"
            elif bat_pct > 30 and is_peak:
                source = "🔋 BATTERY"
            else:
                source = "📡 WAPDA"

            print(f"╔══════════════════════════════════════════════════════════╗")
            print(f"║  🤖 AI DECISION ENGINE — {now.strftime('%H:%M:%S')} PKT                   ║")
            print(f"╠══════════════════════════════════════════════════════════╣")
            print(f"║  ☀️ Solar Now : {solar_now:.1f} kW    🔋 Battery: {bat_pct:.0f}%              ║")
            print(f"║  🏠 Home Load : {load_now:.1f} kW    📡 WAPDA Peak: {is_peak}           ║")
            print(f"║  📤 Exporting : {exporting:.1f} kW                                  ║")
            print(f"╠══════════════════════════════════════════════════════════╣")
            print(f"║  ⚡ CURRENT SOURCE: {source:<32} ║")
            print(f"╠══════════════════════════════════════════════════════════╣")
            print(f"║  🤖 DECISIONS:                                           ║")
            if exporting > 0: print("║ Exporting excess to grid (Earning PKR)               ║")
            if is_peak: print("║  ⚠️ PEAK HOURS: Minimizing load, using battery!          ║")
            print(f"╚══════════════════════════════════════════════════════════╝")
            
            print("\nPress Ctrl+C to exit dashboard loop.")
            time.sleep(5) # Set to 5 for demo, 30 in production
    except KeyboardInterrupt:
        pass
