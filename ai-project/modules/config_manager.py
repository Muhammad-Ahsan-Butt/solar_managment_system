from .utils import load_config, save_config, clear_screen

def menu():
    while True:
        cfg = load_config()
        sol = cfg['solar']
        clear_screen()
        print("⚙️  SOLAR SYSTEM CONFIGURATION")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"[1] Panels: {sol['panel_count']} | Area: {sol['panel_area_m2']} m²")
        print(f"[2] Panel Efficiency: {sol['panel_efficiency']*100}%")
        print(f"[3] System Efficiency: {sol['system_efficiency']*100}%")
        print(f"[4] Inverter: {sol['inverter_capacity_kw']} kW")
        print("[0] Back")
        
        choice = input("\nSelect to edit (or 0 to go back): ")
        if choice == '0': break
        elif choice == '1':
            sol['panel_count'] = int(input("Enter new panel count: "))
            sol['panel_area_m2'] = float(input("Enter new area per panel (m²): "))
        elif choice == '2':
            sol['panel_efficiency'] = float(input("Enter panel efficiency (0.0 to 1.0): "))
        elif choice == '3':
            sol['system_efficiency'] = float(input("Enter system efficiency (0.0 to 1.0): "))
            
        save_config(cfg)
        
        # Calculate theoretical peak
        peak_kwh = sol['panel_count'] * sol['panel_area_m2'] * 1000 * sol['panel_efficiency'] * sol['system_efficiency'] * 5 / 1000
        print(f"\nSaved! Estimated peak daily output: {peak_kwh:.2f} kWh (clear day)")
        print(f"Estimated monthly output: {peak_kwh * 30:.1f} kWh")
        input("Press Enter to continue...")
