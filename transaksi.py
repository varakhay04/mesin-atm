from atm import load_data, save_data, rate_file
import json

def transfer(current_user):
    data = load_data()

    # Muat tarif ATM dari file
    with open(rate_file, "r") as file:
        atm_rates = json.load(file)

    rekening_pengirim = data[current_user]["rekening"]
    jenis_pengirim = data[current_user]["jenis_atm"]
    saldo_pengirim = data[current_user]["saldo"]

    # Memasukkan rekening tujuan
    rekening_tujuan = input("Masukkan nomor rekening tujuan: ")
    if rekening_tujuan == rekening_pengirim:
        print("Tidak dapat mentransfer ke rekening sendiri!")
        return

    # Mengecek rekening tujuan
    user_tujuan = next((u for u, d in data.items() if d["rekening"] == rekening_tujuan), None)
    if user_tujuan is None:
        print("Rekening tujuan tidak ditemukan!")
        return

    jenis_penerima = data[user_tujuan]["jenis_atm"]

    # Validasi jalur transfer
    pengirim_support = atm_rates[f"ATM {jenis_pengirim}"]["TransferSupport"]
    penerima_support = atm_rates[f"ATM {jenis_penerima}"]["TransferSupport"]

    # Periksa apakah ada jalur langsung atau melalui perantara (interseksi)
    common_pathways = set(pengirim_support) & set(penerima_support)
    if not common_pathways:
        print(f"Transfer dari {jenis_pengirim} ke {jenis_penerima} tidak didukung!")
        return

    # Ambil salah satu jalur transfer yang tersedia
    used_pathway = next(iter(common_pathways))

    # Menampilkan nama pemilik rekening tujuan
    print(f"Rekening ditemukan! Nama pemilik: {user_tujuan.capitalize()}")

    # Memasukkan jumlah transfer
    jumlah = int(input("Masukkan jumlah transfer: "))
    if jumlah <= 0 or jumlah > saldo_pengirim:
        print("Jumlah transfer tidak valid atau saldo tidak mencukupi!")
        return

    # Hitung tarif transfer
    tarif = atm_rates[f"ATM {jenis_pengirim}"]["Rate Transfer"].get(jenis_penerima, 0)
    total_deduction = jumlah + tarif

    if total_deduction > saldo_pengirim:
        print(f"Saldo tidak mencukupi untuk transfer Rp{jumlah} dengan tarif Rp{tarif}!")
        return

    # Meminta konfirmasi dengan PIN
    pin_konfirmasi = input("Masukkan PIN Anda untuk konfirmasi: ")
    if pin_konfirmasi != data[current_user]["pin"]:
        print("PIN salah! Transfer dibatalkan.")
        return

    # Melakukan transfer
    data[current_user]["saldo"] -= total_deduction
    data[user_tujuan]["saldo"] += jumlah
    save_data(data)

    # Pesan keberhasilan dengan jalur transfer
    print(
        f"Transfer sebesar Rp{jumlah} ke rekening {rekening_tujuan} "
        f"({user_tujuan.capitalize()}) berhasil melalui {used_pathway}!"
    )
    print(f"Tarif transfer: Rp{tarif}")
    print(f"Sisa saldo Anda: Rp{data[current_user]['saldo']}")

# Fungsi untuk tarik tunai
def tarik_tunai(current_user):
    data = load_data()
    jumlah = int(input("Masukkan jumlah penarikan: "))
    if jumlah <= 0 or jumlah > data[current_user]["saldo"]:
        print("Jumlah penarikan tidak valid atau saldo tidak mencukupi!")
        return

    data[current_user]["saldo"] -= jumlah
    save_data(data)
    print(f"Penarikan sebesar Rp{jumlah} berhasil!")
    print(f"Sisa saldo Anda: Rp{data[current_user]['saldo']}")

# Fungsi untuk menambah saldo
def tambah_saldo(current_user):
    data = load_data()
    jumlah = int(input("Masukkan jumlah yang akan ditambahkan: "))

    if jumlah <= 0:
        print("Jumlah penambahan tidak valid!")
        return

    data[current_user]["saldo"] += jumlah
    save_data(data)
    print(f"Saldo sebesar Rp{jumlah} berhasil ditambahkan!")
    
    print(f"Saldo Anda: Rp{data[current_user]['saldo']}")

# Fungsi untuk reset PIN
def reset_pin(current_user):
    data = load_data()
    pin_baru = input("Masukkan PIN baru (4 digit): ")
    if len(pin_baru) != 4 or not pin_baru.isdigit():
        print("PIN harus berupa 4 digit angka!")
        return

    data[current_user]["pin"] = pin_baru
    save_data(data)
    print("PIN berhasil direset!")

# Fungsi untuk cek saldo
def check_saldo(current_user):
    data = load_data()
    print(f"Saldo Anda saat ini adalah Rp{data[current_user]['saldo']}")

# Fungsi untuk mengelola menu user setelah login
def handle_user_menu(current_user):
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Transfer Antar User")
        print("2. Tarik Tunai")
        print("3. Tambah Saldo")
        print("4. Reset PIN")
        print("5. Cek Saldo")
        print("6. Logout")

        sub_pilihan = input("Pilih menu: ")
        if sub_pilihan == "1":
            transfer(current_user)
        elif sub_pilihan == "2":
            tarik_tunai(current_user)
        elif sub_pilihan == "3":
            tambah_saldo(current_user)
        elif sub_pilihan == "4":
            reset_pin(current_user)
        elif sub_pilihan == "5":
            check_saldo(current_user)
        elif sub_pilihan == "6":
            print("Anda telah logout.")
            break
        else:
            print("Pilihan tidak valid!")
