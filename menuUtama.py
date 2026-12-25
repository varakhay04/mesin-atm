from atm import save_atm_rates
from mesinAtm import register_user, login, reset_password

if __name__ == "__main__":
    save_atm_rates()  
    # Pastikan file tarif ATM disimpan saat pertama kali program berjalan

    while True:
        print("\n=== MESIN ATM ===")
        print("1. Daftar User Baru")
        print("2. Login")
        print("3. Atur Ulang Kata Sandi")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            register_user()
        elif pilihan == "2":
            current_user = login()
            if current_user:
                # Import bagian menu transaksi jika user berhasil login
                from transaksi import handle_user_menu
                handle_user_menu(current_user)
        elif pilihan == "3":
            reset_password()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan mesin ATM!")
            break
        else:
            print("Pilihan tidak valid!")
