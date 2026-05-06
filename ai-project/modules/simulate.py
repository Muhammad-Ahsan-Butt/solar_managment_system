from .utils import load_config, clear_screen, is_peak_hour

def menu():
    cfg = load_config()
    clear_screen()
    print("🔄 FULL DAY SIMULATION (Rule-Based Agent)")
    
    bat_charge = cfg['battery']['current_charge_kwh']
    cap = cfg['battery']['usable_capacity_kwh']
    
    print("Hour | Solar | Load | Batt% | WAPDA | Source")
    print("-" * 50)
    
    total_solar, total_wapda = 0, 0
    for h in range(24):
        solar = 2.0 if 8 <= h <= 16 else 0.0
        load = 1.0 # Static test load
        wapda = 0.0
        
        if solar >= load:
            source = "☀️ Solar"
            bat_charge = min(cap, bat_charge + (solar - load))
        else:
            deficit = load - solar
            if bat_charge > deficit and not is_peak_hour(h, cfg['wapda']['peak_hours']):
                source = "🔋 Battery"
                bat_charge -= deficit
            else:
                source = "📡 WAPDA"
                wapda = deficit
                
        pct = (bat_charge / cap) * 100
        total_solar += solar
        total_wapda += wapda
        print(f"{h:02d}   | {solar:.1f}   | {load:.1f}  | {pct:03.0f}% | {wapda:.1f}   | {source}")

    print(f"\n→ Total Solar: {total_solar:.1f} kWh")
    print(f"→ WAPDA Used: {total_wapda:.1f} kWh")
    input("\nPress Enter to return...")
