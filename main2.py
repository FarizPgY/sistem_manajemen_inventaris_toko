from feature2 import Produk, pembatas_besar
from feature import clear_screen
clear_screen()
pembatas_besar("Sistem Inventaris Toko")

daftar_produk = []
while True:
    print("""
Pilih menu yang tersedia:
1. Mencatat produk baru
2. Menjual produk
3. Menambah stok
4. Menampilkan semua produk
5. Keluar
6. Keluar dan simpan""")
    pilihan_user = input()
    if pilihan_user == "1":
        data_produk = Produk(nama=input("masukkan nama produk: "),
                            harga=input("Masukkan harga produk: "),
                            stok=input("Masukkan jumlah stok: "))
        daftar_produk.append(data_produk)
    elif pilihan_user == "2":
        pass
    elif pilihan_user == "3":
        pass
    elif pilihan_user == "4":
        print(daftar_produk)

    elif pilihan_user == "5":
        break
    elif pilihan_user == "6":
        break
    else:
        print(">>> Mohon pilih menu yang tersedia <<<")
