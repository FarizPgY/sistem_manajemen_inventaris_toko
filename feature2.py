class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def jual(self, jumlah):
        if self.stok >= jumlah:
            self.stok -= jumlah
        else:
            print("Maaf stok tidak mencukupi")

    def restok(self, jumlah):
        self.stok += jumlah

    def tampilkan_info(self):
        print(f"Nama Produk: {self.nama}")
        print(f"Harga: {self.harga}")
        print(f"Jumlah stok: {self.stok}")

def pembatas_besar(string:str):
    print("="*len(string))
    print(string)
    print("="*len(string))

if __name__=="__main__":
    pembatas_besar("selamat datang")