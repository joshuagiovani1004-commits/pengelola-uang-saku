import json
import os
from datetime import datetime

DATA_FILE = "data.json"


def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            saldo = float(data.get("saldo", 0))
            transactions = data.get("transactions", [])
            return saldo, transactions
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        return 0.0, []


def save_data(saldo, transactions):
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"saldo": saldo, "transactions": transactions}, f, indent=2, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, DATA_FILE)


def format_rupiah(amount):
    formatted = f"{amount:,.2f}"
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"Rp{formatted}"


saldo, transactions = load_data()


def tambah_pemasukan():
    global saldo, transactions
    try:
        jumlah = float(input("Masukkan jumlah pemasukan: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
        saldo += jumlah
        transactions.append({"type": "pemasukan", "amount": jumlah, "time": datetime.now().isoformat()})
        save_data(saldo, transactions)
        print(f"Pemasukan sebesar {format_rupiah(jumlah)} berhasil ditambahkan.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")


def tambah_pengeluaran():
    global saldo, transactions
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
        if saldo < jumlah:
            print("Saldo tidak cukup.")
            return
        saldo -= jumlah
        transactions.append({"type": "pengeluaran", "amount": jumlah, "time": datetime.now().isoformat()})
        save_data(saldo, transactions)
        print(f"Pengeluaran sebesar {format_rupiah(jumlah)} berhasil dikurangi dari saldo.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")


def lihat_saldo():
    print("=== Saldo Saat Ini ===")
    print(format_rupiah(saldo))

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Laporan")
    print("5. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        laporan()
    elif pilihan == "5":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")

def laporan():
    print("=== Laporan Pemasukan & Pengeluaran ===")
    total_pemasukan = sum(t['amount'] for t in transactions if t.get('type') == 'pemasukan')
    total_pengeluaran = sum(t['amount'] for t in transactions if t.get('type') == 'pengeluaran')
    print(f"Total pemasukan   : {format_rupiah(total_pemasukan)}")
    print(f"Total pengeluaran : {format_rupiah(total_pengeluaran)}")
    print(f"Sisa saldo         : {format_rupiah(saldo)}")
    print("\nDaftar transaksi:")
    if not transactions:
        print("Belum ada transaksi.")
    else:
        for t in transactions:
            time = t.get('time', '')
            tipe = t.get('type', '')
            amount = format_rupiah(t.get('amount', 0))
            print(f"- {time} | {tipe} | {amount}")