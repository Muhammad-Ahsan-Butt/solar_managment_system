import os
import json
import platform

CONFIG_FILE = 'config.json'

def clear_screen():
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def load_config():
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)

def save_config(config):
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

def is_peak_hour(hour, peak_hours):
    for p in peak_hours:
        if p[0] <= hour <= p[1]:
            return True
    return False


# panel efficiency =   (P(max) )/           X 100   {how much sunlight is successfully converted into electricity by a specific surface area}
#                     (area m^2 X 1000)  



# system effiency = (total power generated )/( theoritical max power)  * 100   e.g power losses  converting dc to ac ,Resistance in the wires etc 
