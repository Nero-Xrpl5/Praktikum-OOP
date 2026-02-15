== Hasil Output dan Analisis Praktikum ==

================================================================================
BAGIAN 1: TUGAS ANALISIS 1 & 2
================================================================================

--- Tugas Analisis 1: Mengubah Atribut ---
HP Awal: 100
HP Setelah Diubah: 500
Kesimpulan: Atribut public bisa diubah langsung dari luar class.

--- Modifikasi Code untuk Analisis 2 (Interaksi Objek) ---

--- Tugas Analisis 2: Parameter Objek ---
Layla menyerang Zilong!
Zilong terkena damage 15. Sisa HP: 105
Jawaban Analisis 2:
Parameter 'lawan' menerima objek utuh, bukan string. Ini penting agar
kita bisa mengakses atribut dan method milik objek tersebut (seperti lawan.name
atau lawan.diserang()) secara langsung di dalam class penyerang.

================================================================================
BAGIAN 2: TUGAS ANALISIS 3 (Inheritance)
================================================================================

--- Simulasi Error Tanpa super() ---
TERJADI ERROR: 'MageError' object has no attribute 'name'
Kesimpulan: Tanpa super(), atribut parent tidak diinisialisasi.

--- Implementasi Benar dengan super() ---
Eudora [Mage] HP: 80 Mana: 100
Jawaban Analisis 3: Fungsi super() menghubungkan constructor anak ke induk,
memastikan inisialisasi atribut induk (name, hp) dilakukan pada objek anak.

================================================================================
BAGIAN 3: TUGAS ANALISIS 4 (Encapsulation)
================================================================================

--- 1. Percobaan Hacking (Name Mangling) ---
HP Aman via Getter: 100
Akses Paksa _HeroAman__hp: 100
Jawaban: Python masih mengizinkan akses ini (Name Mangling), namun ini
melanggar aturan enkapsulasi yang baik dan tidak disarankan.

--- 2. Uji Validasi Setter ---
  [Validasi] HP tidak boleh negatif! Diset ke 0.
HP setelah diset -50: 0
Jawaban: Tanpa setter, data bisa rusak (-50). Setter menjaga integritas data.

================================================================================
BAGIAN 4: TUGAS ANALISIS 5 (Abstraction)
================================================================================

--- 1. Melanggar Kontrak (Method Abstract Hilang) ---
ERROR: Can't instantiate abstract class PahlawanSalah without an implementation for abstract method 'serang'
Kesimpulan: Class wajib mengimplementasikan semua method abstract.

--- 2. Mencetak Cetakan (Instansiasi Abstract Class) ---
ERROR: Can't instantiate abstract class GameUnit without an implementation for abstract method 'serang'
Kesimpulan: Abstract Class hanyalah blueprint/cetakan, tidak bisa jadi objek nyata.

================================================================================
BAGIAN 5: TUGAS ANALISIS 6 (Polymorphism)
================================================================================

--- 1. Uji Skalabilitas (Menambah Healer) ---
Looping pasukan tanpa mengubah kode loop:
Eudora (Mage) melempar bola api!
Angela (Healer) menyembuhkan teman!
Kesimpulan: Polimorfisme memudahkan penambahan fitur baru tanpa
merusak kode yang sudah ada (Open/Closed Principle).

--- 2. Konsistensi Penamaan (Simulasi Error) ---
Jika method Archer diganti nama jadi 'tembak_panah' tapi loop memanggil 'serang':
Maka akan muncul AttributeError: 'Archer' object has no attribute 'serang'
Kesimpulan: Nama method harus konsisten (sama) antar Parent dan Child

================================================================================
BAGIAN 6: PROYEK INTEGRASI - SISTEM INVENTARIS TECHMASTER
================================================================================

--- SETUP DATA ---
Berhasil menambahkan stok ROG Zephyrus: 10 unit.
Gagal update stok iPhone 13! Stok tidak boleh negatif (-5).

--- STRUK TRANSAKSI ---
1. [LAPTOP] ROG Zephyrus | Proc: Ryzen 9
   Harga Dasar: Rp 20.000.000 | Pajak(10%): Rp 2.000.000
   Beli: 2 unit | Subtotal: Rp 44.000.000
2. [SMARTPHONE] iPhone 13 | Cam: 12MP
   Harga Dasar: Rp 15.000.000 | Pajak(5%): Rp 750.000
   Beli: 1 unit | Subtotal: Rp 15.750.000
----------------------------------------
TOTAL TAGIHAN: Rp 59.750.000
----------------------------------------

--- INFO STOK AKHIR ---
Sisa stok ROG Zephyrus: 18
Sisa stok iPhone 13: 19

~ Program Selesai ~
