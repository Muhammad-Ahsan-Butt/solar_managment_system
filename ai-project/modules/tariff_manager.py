from .utils import load_config, save_config, clear_screen, is_peak_hour

def menu():
    cfg = load_config()
    clear_screen()
    print("💡 WAPDA TARIFF SCHEDULE")
    
    print("Hour |", " ".join([f"{h:02d}" for h in range(24)]))
    modes = []
    costs = []
    for h in range(24):
        if is_peak_hour(h, cfg['wapda']['peak_hours']):
            modes.append("⚡")
            costs.append("HI")
        elif 6 <= h <= 17:
            modes.append("☀️")
            costs.append("MD")
        else:
            modes.append("💤")
            costs.append("LO")
            
    print("Mode |", " ".join(modes))
    print("Cost |", " ".join(costs))
    print(f"\nUnit Cost: PKR {cfg['wapda']['unit_cost_pkr']} | Net Metering Export: PKR {cfg['wapda']['net_metering_rate_pkr']}")
    
    input("\nPress Enter to return...")
