
                     
                     
# Smart Solar Management System (SSMS)

An intelligent, AI-powered Command Line Interface (CLI) application designed to optimize solar energy generation, manage battery storage, and automate home appliances to minimize WAPDA grid costs. 

Powered by an XGBoost machine learning model, SSMS uses real-time weather forecasting to make smart energy routing decisions.

            How to run :

1. downlaod the project folder 
2. run the command "pip download -r requirements.txt"
3. run the app by "python main.py

## Features

*   **AI Solar Forecasting:** Predicts hourly solar generation (kWh) using an XGBoost model trained on historical NASA weather data.
*   **Smart Appliance Scheduler:** Simulated automation for shifting non-essential loads (like washing machines) to peak solar hours.
*   **Rule-Based Decision Engine:** Real-time routing between Solar, Battery, and WAPDA grid to maximize net metering and minimize peak-hour costs.
*   **Battery Health Monitoring:** Tracks LiFePO4 battery cycles and estimates remaining hours under current load.
*   **WAPDA Tariff Integration:** Calculates dynamic costs based on peak/off-peak hours and net metering export rates.
---

## Project Structure
```text
ssms/
├── main.py                  # Main entry point for the CLI dashboard
├── config.json              # System configuration (panels, battery, API keys)
├── daily_log.json           # Auto-saved energy generation and consumption logs
├── requirements.txt         # Python dependencies
├── README.md                # Documentation
├── data/                    
│   └── solar_data.csv      
├── models/
│   └── solar_model.pkl      # REQUIRED: Pre-trained XGBoost model 
└── modules/
    ├── config_manager.py    # Handles user settings
    ├── solar_forecast.py    # Predicts generation and plots graphs
    ├── tariff_manager.py    # WAPDA pricing logic
    ├── battery_manager.py   # Battery simulation
    ├── appliance_manager.py # Smart load scheduling
    ├── smart_decision.py    # Core AI routing logic
    ├── daily_summary.py     # Savings and reporting
    ├── weather_api.py       # Visual Crossing API pipeline
    └── utils.py             # Shared helpers
