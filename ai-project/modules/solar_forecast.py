import joblib
import os
import matplotlib.pyplot as plt
from .utils import load_config, clear_screen
from .weather_api import fetch_and_prepare

def menu():
    cfg = load_config()
    clear_screen()
    print("📈 SOLAR POWER FORECAST")
    days = int(input("Enter forecast period (1=24h, 3=3 days, 7=7 days): ") or 1)
    
    df = fetch_and_prepare(cfg['api']['visual_crossing_key'], cfg['location']['latitude'], cfg['location']['longitude'], days)
    if df is None:
        print(" API Error. Check network or key.")
        input("Press Enter...")
        return

    try:
        model = joblib.load('models/solar_model.pkl')
        features = ['temperature', 'humidity', 'cloud_cover', 'hour', 'month', 'day_of_year',
                    'sin_hour', 'cos_hour', 'sin_month', 'cos_month', 'is_daytime']
        preds_wh_m2 = model.predict(df[features])
        preds_wh_m2 = [max(0, p) for p in preds_wh_m2] 
    except FileNotFoundError:
        print("⚠️ Model not found! Falling back to cloud-cover heuristic for simulation.")
        preds_wh_m2 = [800 * (1 - c/100) if d else 0 for c, d in zip(df['cloud_cover'], df['is_daytime'])]

    # Convert Wh/m² to kWh
    sol = cfg['solar']
    area = sol['panel_count'] * sol['panel_area_m2']
    eff = sol['panel_efficiency'] * sol['system_efficiency']
    df['predicted_kwh'] = [ (p * area * eff) / 1000 for p in preds_wh_m2 ]
    
    print("\nDate       | Hour | Temp°C | Cloud% | Predicted kWh | Status")
    print("-" * 65)
    best_hour, max_kwh = "", 0
    total_kwh = 0
    
    for dt, row in df.head(24).iterrows():
        kwh = row['predicted_kwh']
        total_kwh += kwh
        status = "☀️ Good" if kwh > 1.0 else ("☁️ Low" if row['is_daytime'] else "🌙 Night")
        print(f"{dt.strftime('%Y-%m-%d')} | {dt.hour:02d}   | {row['temperature']:04.1f}   | {row['cloud_cover']:02.0f}%    | {kwh:04.2f}          | {status}")
        if kwh > max_kwh:
            max_kwh, best_hour = kwh, f"{dt.hour}:00"

    print("\n📊 SUMMARY")
    print(f"→ Total expected generation: {total_kwh:.2f} kWh")
    print(f"→ Peak generation hour: {best_hour} ({max_kwh:.2f} kWh)")
    print(f"→ Estimated savings vs WAPDA: PKR {total_kwh * cfg['wapda']['unit_cost_pkr']:.0f}")

    # Plot
    fig, ax1 = plt.subplots(figsize=(10,5))
    ax1.bar(df.index[:24], df['predicted_kwh'][:24], color='green', label='Solar (kWh)')
    ax1.set_ylabel('kWh', color='green')
    ax2 = ax1.twinx()
    ax2.plot(df.index[:24], df['temperature'][:24], color='orange', label='Temp (°C)')
    ax2.set_ylabel('Temp °C', color='orange')
    plt.title(f"Solar Forecast — {cfg['location']['city']} — Next 24 Hours")
    plt.tight_layout()
    plt.savefig('forecast.png')
    print("\nChart saved as forecast.png")
    input("Press Enter to continue...")
