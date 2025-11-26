import json
import feature

# Memuat data atau membuat data baru
try:       
    with open(r"data_barang.json", "r") as file:
        items_data = json.load(file)      
except FileNotFoundError:
    items_data = {}

while True:
    try:
        print("""
Pilih menu yang tersedia dibawah ini:
1. Tambah data barang baru
2. Cari data barang
3. Perbarui stok
4. Tampilkan semua data barang
5. Data stok barang yang habis
6. Hapus data
7. Keluar tanpa simpan
8. Keluar dan simpan data
""")
        user_choice = input()

        if user_choice == "1":
            feature.clear_screen()
            items_data = feature.insert_item(items_data)
            feature.clear_screen()
            pass

        elif user_choice == "2":
            feature.clear_screen()
            feature.find_item(items_data)
            pass

        elif user_choice == "3":
            feature.clear_screen()
            items_data = feature.update_stock(items_data)
            pass

        elif user_choice == "4":
            feature.clear_screen()
            feature.show_items(items_data)
            pass

        elif user_choice == "5":
            feature.clear_screen()
            feature.show_empty_items(items_data)
            pass

        elif user_choice == "6":
            break

        elif user_choice == "7":
            break

        elif user_choice == "8":
            feature.clear_screen()
            try:
                with open(r"data_barang.json", "w") as file:
                    json.dump(items_data, file, indent=4)
            except Exception as e:
                print(f">>> Terjadi masalah dalam menyimpan data {e} <<<")
            else:
                print("Data berhasil disimpan")
                break

        else:
            feature.clear_screen()
            print(">>> Mohon pilih menu yang tersedia <<<")
    
    except Exception as e:
        print(f">>> Terjadi Error: {e} <<<")