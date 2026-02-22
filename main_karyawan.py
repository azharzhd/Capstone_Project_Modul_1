# 1. Penyimpanan Data (Collection)
daftar_karyawan = [
    {'id': 'K01', 'nama': 'Budi', 'jabatan': 'Staff', 'divisi': 'HR', 'gaji': 5000000},
    {'id': 'K02', 'nama': 'Santi', 'jabatan': 'Manager', 'divisi': 'IT', 'gaji': 9000000}
]

# 2. Fitur READ
def menu_read():
    while True:
        print("\n--- Menu Tampilkan Karyawan ---")
        print("1. Tampilkan Semua Karyawan")
        print("2. Cari Karyawan Berdasarkan ID")
        print("3. Kembali ke Menu Utama")
        pilihan = input("Pilih (1-3): ")
        
        if pilihan == '1':
            if not daftar_karyawan:
                print("Data tidak ada.")
            else:
                for k in daftar_karyawan:
                    print(f"ID: {k['id']}, Nama: {k['nama']}, Jabatan: {k['jabatan']}, Divisi: {k['divisi']}, Gaji: {k['gaji']}")
        elif pilihan == '2':
            cari_id = input("Masukkan ID Karyawan: ")
            ditemukan = False
            for k in daftar_karyawan:
                if k['id'].upper() == cari_id.upper(): # .upper() supaya k01 atau K01 sama saja
                    print(f"Ditemukan -> Nama: {k['nama']}, Jabatan: {k['jabatan']}")
                    ditemukan = True
                    break
            if not ditemukan:
                print("Data tidak ada.")
        elif pilihan == '3':
            break

# 3. Fitur CREATE
def menu_create():
    id_baru = input("Masukkan ID Karyawan Baru: ")
    for k in daftar_karyawan:
        if k['id'].upper() == id_baru.upper():
            print("Data sudah ada!")
            return
    
    nama = input("Masukkan Nama: ")
    jabatan = input("Masukkan Jabatan: ")
    divisi = input("Masukkan Divisi: ")
    gaji = int(input("Masukkan Gaji: "))
    
    konfirmasi = input("Simpan data? (y/n): ")
    if konfirmasi.lower() == 'y':
        daftar_karyawan.append({'id': id_baru.upper(), 'nama': nama, 'jabatan': jabatan, 'divisi': divisi, 'gaji': gaji})
        print("Data berhasil disimpan.")

# 4. Fitur UPDATE
def menu_update():
    id_update = input("Masukkan ID Karyawan yang ingin diubah: ")
    for k in daftar_karyawan:
        if k['id'].upper() == id_update.upper():
            print(f"Data saat ini: {k}")
            k['jabatan'] = input("Masukkan Jabatan Baru: ")
            k['gaji'] = int(input("Masukkan Gaji Baru: "))
            print("Data berhasil diperbarui.")
            return
    print("Data tidak ditemukan.")

# 5. Fitur DELETE
def menu_delete():
    id_hapus = input("Masukkan ID Karyawan yang ingin dihapus: ")
    for i in range(len(daftar_karyawan)):
        if daftar_karyawan[i]['id'].upper() == id_hapus.upper():
            del daftar_karyawan[i]
            print("Data berhasil dihapus.")
            return
    print("Data tidak ditemukan.")

# --- PROGRAM UTAMA (MAIN MENU) ---
def main_menu():
    while True:
        print("\n===== APLIKASI DATA KARYAWAN =====")
        print("1. Lihat Data")
        print("2. Tambah Data")
        print("3. Ubah Data")
        print("4. Hapus Data")
        print("5. Keluar")
        
        pilih = input("Pilih menu (1-5): ")
        if pilih == '1': menu_read()
        elif pilih == '2': menu_create()
        elif pilih == '3': menu_update()
        elif pilih == '4': menu_delete()
        elif pilih == '5': 
            print("Program Berakhir.")
            break
        else:
            print("Pilihan tidak valid!")

# Jalankan Program
main_menu()