from .utils import load_config, clear_screen

def menu():
    cfg = load_config()
    bat = cfg['battery']
    pct = (bat['current_charge_kwh'] / bat['usable_capacity_kwh']) * 100
    bars = int(pct / 10)
    
    clear_screen()
    print("🔋 BATTERY STATUS")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"Chemistry    : {bat['chemistry']}")
    print(f"Capacity     : {bat['total_capacity_kwh']} kWh (Usable: {bat['usable_capacity_kwh']} kWh)")
    print(f"Charge       : {'█'*bars}{'░'*(10-bars)} {pct:.1f}% ({bat['current_charge_kwh']:.1f} kWh)")
    print(f"Health       : {100 - (bat['cycle_count']/bat['design_cycles']*100):.1f}%")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    
    print("[1] Simulate Load (Hours remaining)")
    print("[0] Back")
    ch = input("Select: ")
    if ch == '1':
        load_w = float(input("Enter total load in Watts: "))
        hrs = (bat['current_charge_kwh'] * 1000) / load_w
        print(f"At {load_w} W load → Battery lasts {hrs:.1f} hours.")
        input("Press Enter...")
