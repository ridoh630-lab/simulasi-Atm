from services import bersihkan_layar, format_rp, jeda
import controller

def jalankan_atm(user_data):
    nama = user_data["nama"]
    saldo = user_data["saldo"]
    
    while True:
        bersihkan_layar()
        print(f"No Rekening: ")
        print(f"Nama: {nama}\n")
        print("MENU ATM")
        print("1. Cek Saldo")
        print("2. Tarik Tunai")
        print("3. Setor Tunai")
        print("4. Ganti Rekening")
        print("5. Keluar")
        
        pilih = input("Pilih menu: ")

        if pilih == '1':
            print(f"\nSaldo Anda: {format_rp(saldo)}")
            jeda()
        elif pilih == '2':
            try:
                nominal = int(input("Nominal tarik: "))
                saldo, sukses = controller.tarik_tunai(saldo, nominal)
                print("Berhasil!" if sukses else "Saldo tidak cukup!")
            except: print("Input salah!")
            jeda()
        elif pilih == '3':
            try:
                nominal = int(input("Nominal setor: "))
                saldo = controller.setor_tunai(saldo, nominal)
                print("Setoran berhasil!")
            except: print("Input salah!")
            jeda()
        elif pilih == '4':
            return "GANTI" 
        elif pilih == '5':
            return "KELUAR"
