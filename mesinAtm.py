from atm import load_data, save_data

# Fungsi untuk mendaftarkan user baru
def register_user():
    data = load_data()
    username = input("Masukkan username: ")
    if username in data:
        print("Username sudah terdaftar!")
        return

    password = input("Masukkan password: ")
    rekening = input("Masukkan nomor rekening: ")
    pin = input("Masukkan PIN (4 digit): ")
    if len(pin) != 4 or not pin.isdigit():
        print("PIN harus berupa 4 digit angka!")
        return

    print("Pilih jenis ATM Anda:")
    print("1. BCA")
    print("2. BRI")
    print("3. Mandiri")
    print("4. Visa")
    jenis_atm = input("Masukkan pilihan (1-4): ")

    jenis_atm_mapping = {
        "1": "BCA",
        "2": "BRI",
        "3": "Mandiri",
        "4": "Visa"
    }

    if jenis_atm not in jenis_atm_mapping:
        print("Pilihan jenis ATM tidak valid!")
        return

    jenis_atm = jenis_atm_mapping[jenis_atm]

    data[username] = {
        "password": password,
        "rekening": rekening,
        "pin": pin,
        "saldo": 20000,
        "jenis_atm": jenis_atm,
        "is_blocked": False
    }
    save_data(data)
    print(f"User {username} berhasil terdaftar dengan saldo awal Rp20.000 dan jenis ATM {jenis_atm}!")

# Fungsi untuk login user
def login():
    data = load_data()
    rekening = input("Masukkan nomor rekening: ")

    # Cek apakah rekening ada dalam data
    user = next((u for u, d in data.items() if d["rekening"] == rekening), None)
    if user is None:
        print("Rekening tidak ditemukan!")
        return None

    # Cek apakah akun diblokir
    if data[user].get("is_blocked", False):
        print("Akun Anda telah diblokir! Silakan hubungi layanan pelanggan.")
        return None

    attempts = 3 
    failed_attempts = 0  

    while attempts > 0:
        pin = input("Masukkan PIN: ") 
        if data[user]["pin"] == pin:
            print(f"Selamat datang, {user} ({data[user]['jenis_atm']})!")
            return user
        else:
            failed_attempts += 1
            if failed_attempts <= 3:
                print("Rekening atau PIN salah!")
            else:
                attempts -= 1
                print(f"Rekening atau PIN salah! Kesempatan tersisa: {attempts}")

            if failed_attempts == 6:
                data[user]["is_blocked"] = True  
                save_data(data)
                print("Kartu ATM Anda telah diblokir karena terlalu banyak percobaan gagal.")
                return None

    return None

# Fungsi untuk reset password
def reset_password():
    data = load_data()
    rekening = input("Masukkan nomor rekening: ")
    if rekening not in [d["rekening"] for d in data.values()]:
        print("Rekening tidak ditemukan!")
        return

    user = next((u for u, d in data.items() if d["rekening"] == rekening), None)
    attempts = 3

    while attempts > 0:
        password = input("Masukkan password lama: ")
        if data[user]["password"] == password:
            new_password = input("Masukkan password baru: ")
            data[user]["password"] = new_password
            save_data(data)
            print("Password berhasil diatur ulang!")
            return
        else:
            attempts -= 1
            print(f"Password salah! Kesempatan tersisa: {attempts}")

    data[user]["is_blocked"] = True
    save_data(data)
    print("Kartu ATM Anda telah diblokir karena terlalu banyak percobaan gagal.")
