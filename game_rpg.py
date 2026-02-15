# =============================================================================
# MODUL AJAR OOP PYTHON - KELAS XI
# File: Solusi Lengkap Tugas Analisis & Proyek Integrasi (FIXED VERSION)
# =============================================================================

import sys
from abc import ABC, abstractmethod

# Fungsi bantuan untuk memformat angka ke format Rupiah
def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

# =============================================================================
# BAGIAN 1: TUGAS ANALISIS 1 & 2 (Dasar Class & Interaksi Objek)
# =============================================================================

print("=" * 80)
print("BAGIAN 1: TUGAS ANALISIS 1 & 2")
print("=" * 80)

class HeroDasar:
    # Constructor: Dijalankan saat Hero baru dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name      # Attribute Nama
        self.hp = hp          # Attribute HP
        self.attack_power = attack_power # Attribute Power

    # Method untuk menampilkan info hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

# --- TUGAS ANALISIS 1: Manipulasi Atribut ---
print("\n--- Tugas Analisis 1: Mengubah Atribut ---")
hero1 = HeroDasar("Layla", 100, 15)
print(f"HP Awal: {hero1.hp}")

# Siswa diminta mengubah hero1.hp menjadi 500
hero1.hp = 500 
print(f"HP Setelah Diubah: {hero1.hp}")
print("Kesimpulan: Atribut public bisa diubah langsung dari luar class.")

# --- Modifikasi untuk Analisis 2 (Menambahkan Method) ---
print("\n--- Modifikasi Code untuk Analisis 2 (Interaksi Objek) ---")

# Kita ulangi definisi class dengan tambahan method serang/diserang
# (Dalam praktek nyata, class ini akan didefinisikan sekali di awal)
class HeroInteraksi(HeroDasar):
    # Method menyerang: Objek ini (self) menyerang objek lain (lawan)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method diserang: Menerima damage
    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")

# --- TUGAS ANALISIS 2: Parameter Objek ---
print("\n--- Tugas Analisis 2: Parameter Objek ---")
hero_a = HeroInteraksi("Layla", 100, 15)
hero_b = HeroInteraksi("Zilong", 120, 20)

hero_a.serang(hero_b)

# Jawaban Analisis 2:
print("Jawaban Analisis 2:")
print("Parameter 'lawan' menerima objek utuh, bukan string. Ini penting agar")
print("kita bisa mengakses atribut dan method milik objek tersebut (seperti lawan.name")
print("atau lawan.diserang()) secara langsung di dalam class penyerang.")


# =============================================================================
# BAGIAN 2: TUGAS ANALISIS 3 (Inheritance & Super)
# =============================================================================

print("\n" + "=" * 80)
print("BAGIAN 2: TUGAS ANALISIS 3 (Inheritance)")
print("=" * 80)

class HeroParent:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

# Skenario Error: Class tanpa super()
class MageError(HeroParent):
    def __init__(self, name, hp, mana):
        # super().__init__(name, hp) -> BARIS INI SENGJAJA DIHAPUS UNTUK UJI COBA
        self.mana = mana
        
    def info(self):
        # Ini akan error karena 'name' dan 'hp' tidak pernah dibuat di objek ini
        return f"{self.name} [Mage] HP: {self.hp} Mana: {self.mana}"

print("\n--- Simulasi Error Tanpa super() ---")
try:
    mage_gagal = MageError("Eudora", 80, 100)
    print(mage_gagal.info())
except AttributeError as e:
    print(f"TERJADI ERROR: {e}")
    print("Kesimpulan: Tanpa super(), atribut parent tidak diinisialisasi.")

# Skenario Benar: Class dengan super()
class MageBenar(HeroParent):
    def __init__(self, name, hp, mana):
        # Memanggil constructor milik Parent (HeroParent)
        super().__init__(name, hp) 
        self.mana = mana

    def info(self):
        return f"{self.name} [Mage] HP: {self.hp} Mana: {self.mana}"

print("\n--- Implementasi Benar dengan super() ---")
mage_sukses = MageBenar("Eudora", 80, 100)
print(mage_sukses.info())
print("Jawaban Analisis 3: Fungsi super() menghubungkan constructor anak ke induk,")
print("memastikan inisialisasi atribut induk (name, hp) dilakukan pada objek anak.")


# =============================================================================
# BAGIAN 3: TUGAS ANALISIS 4 (Encapsulation)
# =============================================================================

print("\n" + "=" * 80)
print("BAGIAN 3: TUGAS ANALISIS 4 (Encapsulation)")
print("=" * 80)

class HeroAman:
    def __init__(self, nama, hp_awal):
        self.nama = nama
        # Enkapsulasi: HP bersifat Private (gunakan __)
        self.__hp = hp_awal 

    # GETTER: Cara resmi melihat HP
    def get_hp(self):
        return self.__hp

    # SETTER: Cara resmi mengubah HP dengan validasi
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            print("  [Validasi] HP tidak boleh negatif! Diset ke 0.")
            self.__hp = 0
        elif nilai_baru > 1000:
            print("  [Validasi] Cheat terdeteksi! HP dimaksimalkan ke 1000.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

# --- TUGAS ANALISIS 4: Hacking & Validasi ---
print("\n--- 1. Percobaan Hacking (Name Mangling) ---")
aman = HeroAman("Layla", 100)
print(f"HP Aman via Getter: {aman.get_hp()}")

# Mencoba akses paksa
print(f"Akses Paksa _HeroAman__hp: {aman._HeroAman__hp}")
print("Jawaban: Python masih mengizinkan akses ini (Name Mangling), namun ini")
print("melanggar aturan enkapsulasi yang baik dan tidak disarankan.")

print("\n--- 2. Uji Validasi Setter ---")
aman.set_hp(-50) # Mencoba set negatif
print(f"HP setelah diset -50: {aman.get_hp()}")
print("Jawaban: Tanpa setter, data bisa rusak (-50). Setter menjaga integritas data.")


# =============================================================================
# BAGIAN 4: TUGAS ANALISIS 5 (Abstraction & Interface)
# =============================================================================

print("\n" + "=" * 80)
print("BAGIAN 4: TUGAS ANALISIS 5 (Abstraction)")
print("=" * 80)

class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

class HeroKonkret(GameUnit):
    def serang(self, target):
        print(f"Hero menyerang {target}!")

# --- TUGAS ANALISIS 5: Melanggar Kontrak & Instansiasi ---
print("\n--- 1. Melanggar Kontrak (Method Abstract Hilang) ---")
class PahlawanSalah(GameUnit):
    # Method serang sengaja tidak dibuat / dihapus
    pass

try:
    p = PahlawanSalah() # Error saat buat objek karena method abstract tidak ada
except TypeError as e:
    print(f"ERROR: {e}")
    print("Kesimpulan: Class wajib mengimplementasikan semua method abstract.")

print("\n--- 2. Mencetak Cetakan (Instansiasi Abstract Class) ---")
try:
    unit = GameUnit() # Error karena class abstrak tidak bisa jadi objek
except TypeError as e:
    print(f"ERROR: {e}")
    print("Kesimpulan: Abstract Class hanyalah blueprint/cetakan, tidak bisa jadi objek nyata.")


# =============================================================================
# BAGIAN 5: TUGAS ANALISIS 6 (Polymorphism)
# =============================================================================

print("\n" + "=" * 80)
print("BAGIAN 5: TUGAS ANALISIS 6 (Polymorphism)")
print("=" * 80)

class HeroPoly:
    def __init__(self, nama):
        self.nama = nama
    def serang(self):
        print("Hero menyerang.")

class MagePoly(HeroPoly):
    def serang(self):
        print(f"{self.nama} (Mage) melempar bola api!")

class Healer(HeroPoly):
    def serang(self):
        print(f"{self.nama} (Healer) menyembuhkan teman!")

# --- TUGAS ANALISIS 6: Skalabilitas ---
print("\n--- 1. Uji Skalabilitas (Menambah Healer) ---")
pasukan = [MagePoly("Eudora"), Healer("Angela")]

print("Looping pasukan tanpa mengubah kode loop:")
for p in pasukan:
    p.serang()
print("Kesimpulan: Polimorfisme memudahkan penambahan fitur baru tanpa")
print("merusak kode yang sudah ada (Open/Closed Principle).")

print("\n--- 2. Konsistensi Penamaan (Simulasi Error) ---")
print("Jika method Archer diganti nama jadi 'tembak_panah' tapi loop memanggil 'serang':")
print("Maka akan muncul AttributeError: 'Archer' object has no attribute 'serang'")
print("Kesimpulan: Nama method harus konsisten (sama) antar Parent dan Child")


# =============================================================================
# BAGIAN 6: PROYEK INTEGRASI (TECHMASTER INVENTORY SYSTEM)
# =============================================================================
# PERBAIKAN LOGIC ERROR:
# Menambahkan Getter untuk harga_dasar di Parent Class agar Child Class 
# bisa mengaksesnya dengan aman tanpa error AttributeError.
# =============================================================================

print("\n" + "=" * 80)
print("BAGIAN 6: PROYEK INTEGRASI - SISTEM INVENTARIS TECHMASTER")
print("=" * 80)

# 1. ABSTRACTION: Blueprint dasar
class BarangElektronik(ABC):
    def __init__(self, nama, stok_awal, harga_dasar):
        self.nama = nama
        # 2. ENCAPSULATION: Atribut sensitif di-private
        self.__stok = stok_awal
        self.__harga_dasar = harga_dasar

    # Getter untuk Stok
    def get_stok(self):
        return self.__stok

    # --- PERBAIKAN: Getter untuk Harga Dasar ---
    # Kita tambahkan getter ini agar class anak (Laptop/Smartphone)
    # bisa membaca harga tanpa harus 'membobol' private variable.
    def get_harga_dasar(self):
        return self.__harga_dasar

    # Setter/Method untuk mengubah stok dengan validasi
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
            return False # Gagal
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")
            return True # Sukses

    def kurangi_stok(self, jumlah):
        if self.__stok >= jumlah:
            self.__stok -= jumlah
            return True
        else:
            print(f"Stok {self.nama} tidak mencukupi!")
            return False

    # Method Abstrak: WAJIB diisi oleh anak class
    @abstractmethod
    def tampilkan_detail(self, jumlah_beli):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass

# 3. INHERITANCE & 4. POLYMORPHISM
class Laptop(BarangElektronik):
    def __init__(self, nama, stok, harga, processor):
        # Memanggil init parent
        super().__init__(nama, stok, harga)
        self.processor = processor

    # Implementasi detail khusus Laptop
    def tampilkan_detail(self, jumlah_beli):
        # Mengakses harga via Getter Parent (Aman & Benar)
        harga = self.get_harga_dasar() 
        pajak = harga * 0.10 # Pajak 10%
        subtotal = (harga + pajak) * jumlah_beli
        
        print(f"1. [LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"   Harga Dasar: {format_rupiah(harga)} | Pajak(10%): {format_rupiah(pajak)}")
        print(f"   Beli: {jumlah_beli} unit | Subtotal: {format_rupiah(subtotal)}")
        return subtotal

    def hitung_harga_total(self, jumlah):
        harga = self.get_harga_dasar()
        pajak = harga * 0.10
        return (harga + pajak) * jumlah

class Smartphone(BarangElektronik):
    def __init__(self, nama, stok, harga, kamera):
        super().__init__(nama, stok, harga)
        self.kamera = kamera

    # Implementasi detail khusus Smartphone
    def tampilkan_detail(self, jumlah_beli):
        # Mengakses harga via Getter Parent
        harga = self.get_harga_dasar()
        pajak = harga * 0.05 # Pajak 5%
        subtotal = (harga + pajak) * jumlah_beli
        
        print(f"2. [SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"   Harga Dasar: {format_rupiah(harga)} | Pajak(5%): {format_rupiah(pajak)}")
        print(f"   Beli: {jumlah_beli} unit | Subtotal: {format_rupiah(subtotal)}")
        return subtotal

    def hitung_harga_total(self, jumlah):
        harga = self.get_harga_dasar()
        pajak = harga * 0.05
        return (harga + pajak) * jumlah

# --- FUNGSI TRANSAKSI (Polymorphism in Action) ---
def proses_transaksi(daftar_belanja):
    total_tagihan = 0
    for item in daftar_belanja:
        # item adalah tuple (objek_barang, jumlah_beli)
        barang, jumlah = item
        
        # Validasi stok sebelum print struk
        if barang.get_stok() >= jumlah:
            # Polymorphism: Memanggil method yang sama tapi hasil beda tiap jenis
            subtotal = barang.tampilkan_detail(jumlah)
            total_tagihan += subtotal
            
            # Kurangi stok real
            barang.kurangi_stok(jumlah)
        else:
            print(f"Maaf, stok {barang.nama} tidak cukup untuk membeli {jumlah}.")

    print("-" * 40)
    print(f"TOTAL TAGIHAN: {format_rupiah(total_tagihan)}")
    print("-" * 40)

# --- MAIN PROGRAM: USER STORY ---
print("\n--- SETUP DATA ---")
# 1. Admin membuat data produk
laptop_rog = Laptop("ROG Zephyrus", 10, 20000000, "Ryzen 9")
iphone_13 = Smartphone("iPhone 13", 20, 15000000, "12MP")

# 2. Admin mencoba mengisi stok (Valid & Invalid)
laptop_rog.tambah_stok(10)    # Valid
iphone_13.tambah_stok(-5)     # Invalid (Negatif)

print("\n--- STRUK TRANSAKSI ---")
# 3. User membeli 2 Laptop dan 1 Smartphone
daftar_beli = [
    (laptop_rog, 2),
    (iphone_13, 1)
]

# 4. Program memproses transaksi
proses_transaksi(daftar_beli)

print("\n--- INFO STOK AKHIR ---")
print(f"Sisa stok {laptop_rog.nama}: {laptop_rog.get_stok()}")
print(f"Sisa stok {iphone_13.nama}: {iphone_13.get_stok()}")

print("\n~ Program Selesai ~")