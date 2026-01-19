import os

def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')

def format_rp(angka):
    return f"Rp{angka:,}"

def jeda():
    input("\n")
