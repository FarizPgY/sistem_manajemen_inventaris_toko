import os

# clear_screen = lambda:os.system("cls") if os.name == "nt" else os.system("clear")
def clear_screen():
    """
        Fungsi untuk membersihkan layar terminal
    """
    return os.system("cls") if os.name == "nt" else os.system("clear")

clear_screen2 = lambda:os.system("cls") if os.name == "nt" else os.system("clear")
"""
    Fungsi untuk membersihkan layar terminal

    def clear_screen():
        return os.system("cls") if os.name == "nt" else os.system("clear")
"""


def insert_item(data:dict):
    """
    Fungsi untuk menambahkan data barang baru:

    1. Meminta user memasukkan nama, harga (angka), stok(angka), dan kategori.
    2. jika terjadi error maka user harus memasukkan datanya kembali.
    3. User akan mengonfirmasi barang yang ditambahkan sudah cukup atau belum.
    """
    try:
        name     = input("Masukkan nama barang: ").strip()
        price    = float(input("Masukkan harga(Rp) dalam angka: "))
        stock    = int(input("Masukkan jumlah stok yang tersedia dalam angka: "))
        category = input("Masukkan kategori barang: ").lower().strip()
        data[name] = { "harga"   :price,
                        "stok"    :stock, 
                        "kategori":category}
        
    except ValueError:
        print(f">>> Mohon untuk harga dan stok diisi dalam angka murni <<<")

    except Exception as e:
            print(f">>> Terjadi error dalam menginput data mohon coba lagi <<<")

    else:
        confirmation = input("Apakah sudah selesai? [y/n]")
        if confirmation.lower() == "y":
            return data

def find_item(data:dict):
    """
    Fungsi untuk mencari barang tertentu:

    1. User memasukkan nama barang yang ingin dicari.
    2. Nama tersebut akan dicocokan dengan data barang di database.
    3. Jika nama barang ketemu, maka akan ditampilkan beserta harga, stok, dan kategorinya.
    """
    name = input("Masukkan nama barang: ").strip()
    print(f"{name} = {data[name]}" if name in data else "barang tidak ada")

def update_stock(data:dict):
    """
    Fungsi untuk memperbarui jumlah stok barang:

    1. Setiap key ditampung ke dalam list
    2. Menampilkan 1 per 1 nama barang (key) dan datanya (value)
    3. Meminta user memasukkan input pilihan barang dengan angka
    4. Meminta user memasukkan jumlah stok terbaru
    5. Jika user memasukkan jumlah stok selain angka akan terjadi error dan kembali ke menu utama
    """
    try:
        list_data = list(data.keys())
        print("Pilih stok barang yang akan diperbarui")
        for item in range(len(list_data)):
            print(f"{item+1}. {list_data[item]}")         
        choice = input()
        update = int(input("Masukkan stok barang yang baru dalam angka: "))
        if choice.isdigit():
            choice = int(choice)
            data[list_data[choice-1]]["stok"] = update
            print("Stok barang berhasil diperbarui")
        else:
            print("Barang tidak ada")

    except ValueError:
        print(">>> Mohon stok barang diisi dalam angka murni <<<")
    
    except TypeError as e:
        print(f">>> Mohon masukkan nomornya saja: <<<")

    except Exception as e:
        print(f">>> Terjadi kesalahan: {e} <<<")
    return data

def show_items(data:dict):
    """
    Fungsi untuk menampilkan seluruh data barang:

    1. Menampung nama barang(key) ke dalam list
    2. Mengiterasikan dan menampilkan setiap nama barang beserta data harga, stok, dan kategori
    """
    list_data = list(data.keys())
    for item in range(len(list_data)):
        print(f"{list_data[item]}: {data[list_data[item]]}")

def show_empty_items(data:dict):
    """
    Fungsi untuk menampilkan barang yang stoknya habis:

    1. Sistem akan membaca satu per satu nama barang dan mengecek jumlah stoknya.
    2. Jika stok barang bernilai nol maka nama barang akan ditampilkan.
    3. Jika stok barang tidak bernilai nol maka diabaikan.
    """
    # print("Daftar barang yang stoknya habis:")
    list_data = list(data.keys())
    empty_stock = []
    for item in list_data:
        if data[item]["stok"] == 0:
            empty_stock.append(item)
    if empty_stock:
        print("Berikut stok barang yang habis:")
        for empty_item in range(len(empty_stock)):
            print(f"{empty_item+1} {empty_stock[empty_item]}")
    else:
        print("Tidak ada stok barang yang habis")
    
def delete_item(data:dict):
    """
    Fungsi untuk menghapus salah satu data barang
    """
    print("Pilih nama barang yang akan dihapus:")
    try:
        list_data = list(data.keys())
        for indeks_item in range(len(list_data)):
            print(f"{indeks_item+1}. {list_data[indeks_item]}")
        choice = int(input())
        confirmation = input("Apakah anda yakin ingin menghapus barang ini [y/n]?")
        if confirmation.lower() == "y":
            if choice in [i+1 for i in range(len(list_data))]:
                del data[list_data[choice-1]]
                print("data berhasil terhapus")
            return data
        
        else:
            print("data barang batal dihapus")
    
    except Exception as e:
        print(f">>> terjadi kesalahan {e} <<<")



# Debug fungsi
if __name__ == "__main__":
    dictionary ={"palu": {"harga":14000,
                           "stok":0,
                           "kategori":"alat"},
                "gergaji": {"harga":25000,
                            "stok":0,
                            "kategori":"alat"}}
    dictionary = delete_item(dictionary)
    print(dictionary)