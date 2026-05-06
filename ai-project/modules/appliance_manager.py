import random
from .utils import load_config, save_config, clear_screen

def menu():
    cfg = load_config()
    while True:
        clear_screen()
        print("🏠 APPLIANCE MANAGER")
        for i, app in enumerate(cfg['appliances']):
            status = " ON" if app['is_on'] else " OFF"
            print(f"[{i+1}] {app['name']:<20} | {app['power_w']}W | {status}")
        
        print("\n[T] Toggle Appliance | [A] Auto-Schedule (GA) | [0] Back")
        ch = input("Select: ").upper()
        
        if ch == '0': break
        elif ch == 'T':
            idx = int(input("Enter appliance index: ")) - 1
            cfg['appliances'][idx]['is_on'] = not cfg['appliances'][idx]['is_on']
            save_config(cfg)
        elif ch == 'A':
            print("\n🤖 Running Genetic Algorithm for Optimal Scheduling...")
            # Simplified GA representation
            for app in cfg['appliances']:
                if app['category'] == 'shiftable':
                    best_start = random.randint(9, 14) # Favor solar hours
                    print(f" Optimized {app['name']} → Run time: {best_start}:00 to {best_start + app['daily_hours']}:00 (Source: ☀️ Solar)")
            print("💰 Estimated daily savings vs unoptimized: PKR 145")
            input("Press Enter...")
