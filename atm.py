import os
import json

data_file = "data_user.txt"
rate_file = "atm_rates.txt"

# Fungsi untuk memuat data dari file
def load_data():
    if not os.path.exists(data_file):
        return {}
    with open(data_file, "r") as file:
        return json.load(file)

# Fungsi untuk menyimpan data ke file
def save_data(data):
    with open(data_file, "w") as file:
        json.dump(data, file, indent=4)

# Fungsi untuk menyimpan informasi detail jenis ATM ke file
def save_atm_rates():
    atm_rates = {
        "ATM BCA": {
            "TransferSupport": ["GPN", "VISA"],
            "Rate Transfer": {
                "BCA": 0,
                "BRI": 2500,
                "Mandiri": 1500,
                "VISA": 0
            }
        },
        "ATM BRI": {
            "TransferSupport": ["ATM Bersama", "GPN"],
            "Rate Transfer": {
                "BRI": 0,
                "BCA": 3500,
                "Mandiri": 2500
            }
        },
        "ATM Mandiri": {
            "TransferSupport": ["ATM Bersama", "VISA"],
            "Rate Transfer": {
                "Mandiri": 0,
                "BRI": 2000,
                "BCA": 4500,
                "VISA": 1000
            }
        },
        "ATM Visa": {
            "TransferSupport": ["VISA"],
            "Rate Transfer": {
                "BCA": 1000,
                "Mandiri": 1000,
                "VISA": 0
            }
        }
    }
    with open(rate_file, "w") as file:
        json.dump(atm_rates, file, indent=4)
