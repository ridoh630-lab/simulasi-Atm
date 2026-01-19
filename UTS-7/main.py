from constants import DATA_USER
from services import bersihkan_layar
import dispatcher

def main():
    while True:
        bersihkan_layar()
        print("=== LOGIN ATM ===")
        no_rek = input("No Rekening: ")

        if no_rek in DATA_USER:
            status = dispatcher.jalankan_atm(DATA_USER[no_rek])
            if status == "KELUAR":
                print("Terima kasih!")
                break
        else:
            print("Rekening tidak ditemukan!")
         

if __name__ == "__main__":
    main()
