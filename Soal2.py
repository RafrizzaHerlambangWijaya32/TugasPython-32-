class KalkulatorSuhu:
    def __init__(self):
        self.skala_suhu = {
            '1': 'Celsius (°C)',
            '2': 'Fahrenheit (°F)',
            '3': 'Kelvin (K)',
            '4': 'Reaumur (°R)'
        }
        
        self.kode_skala = {
            '1': 'C',
            '2': 'F',
            '3': 'K',
            '4': 'R'
        }
    
    # Fungsi konversi ke Celsius (basis konversi)
    def ke_celsius(self, nilai, dari):
        if dari == 'C':  # Celsius ke Celsius
            return nilai
        elif dari == 'F':  # Fahrenheit ke Celsius
            return (nilai - 32) * 5/9
        elif dari == 'K':  # Kelvin ke Celsius
            return nilai - 273.15
        elif dari == 'R':  # Reaumur ke Celsius
            return nilai * 5/4
        else:
            raise ValueError("Skala tidak valid")
    
    # Fungsi konversi dari Celsius ke skala lain
    def dari_celsius(self, nilai, ke):
        if ke == 'C':  # Celsius ke Celsius
            return nilai
        elif ke == 'F':  # Celsius ke Fahrenheit
            return (nilai * 9/5) + 32
        elif ke == 'K':  # Celsius ke Kelvin
            return nilai + 273.15
        elif ke == 'R':  # Celsius ke Reaumur
            return nilai * 4/5
        else:
            raise ValueError("Skala tidak valid")
    
    # Fungsi utama konversi
    def konversi(self, nilai, dari, ke):
        # Konversi ke Celsius terlebih dahulu
        celsius = self.ke_celsius(nilai, dari)
        # Konversi dari Celsius ke skala tujuan
        hasil = self.dari_celsius(celsius, ke)
        return hasil
    
    # Klasifikasi suhu dalam Celsius
    def klasifikasi_suhu(self, celsius):
        if celsius <= 0:
            return "Beku"
        elif 1 <= celsius <= 15:
            return "Dingin"
        elif 16 <= celsius <= 25:
            return "Normal"
        elif 26 <= celsius <= 35:
            return "Panas"
        else:
            return "Sangat Panas"
    
    # Menu konversi satuan
    def menu_konversi(self):
        print("\n" + "="*50)
        print("=== KONVERSI SATUAN SUHU ===")
        
        # Tampilkan pilihan skala
        for key, value in self.skala_suhu.items():
            print(f"{key}. {value}")
        
        # Input skala asal
        while True:
            dari = input("\nPilih skala asal (1-4): ")
            if dari in self.skala_suhu:
                break
            print("Pilihan tidak valid!")
        
        # Input skala tujuan
        while True:
            ke = input("Pilih skala tujuan (1-4): ")
            if ke in self.skala_suhu:
                break
            print("Pilihan tidak valid!")
        
        # Input nilai suhu
        try:
            nilai = float(input("Masukkan nilai suhu: "))
            
            # Lakukan konversi
            hasil = self.konversi(nilai, self.kode_skala[dari], self.kode_skala[ke])
            
            # Konversi ke Celsius untuk klasifikasi
            celsius = self.ke_celsius(nilai, self.kode_skala[dari])
            klasifikasi = self.klasifikasi_suhu(celsius)
            
            # Tampilkan hasil
            print(f"\nHasil: {nilai}{self.skala_suhu[dari].split('(')[1].replace(')', '')} = {hasil:.2f}{self.skala_suhu[ke].split('(')[1]}")
            print(f"Klasifikasi: {klasifikasi}")
            
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print("Error: Input tidak valid!")
    
    # Menu tabel konversi
    def menu_tabel(self):
        print("\n" + "="*50)
        print("=== TABEL KONVERSI SUHU ===")
        
        # Pilih skala asal
        print("\nPilih skala asal:")
        for key, value in self.skala_suhu.items():
            print(f"{key}. {value}")
        
        while True:
            dari = input("Pilih skala asal (1-4): ")
            if dari in self.skala_suhu:
                break
            print("Pilihan tidak valid!")
        
        # Input rentang suhu
        try:
            print("\nMasukkan rentang suhu:")
            mulai = float(input("Nilai awal: "))
            akhir = float(input("Nilai akhir: "))
            step = float(input("Step kenaikan: "))
            
            if mulai > akhir:
                mulai, akhir = akhir, mulai
            
            # Tampilkan header tabel
            print("\n" + "="*70)
            print(f"{'Nilai Awal':<15} {'Celsius (°C)':<15} {'Fahrenheit (°F)':<15} {'Kelvin (K)':<15} {'Reaumur (°R)':<15} {'Klasifikasi':<15}")
            print("="*105)
            
            # Generate tabel
            suhu = mulai
            while suhu <= akhir + 0.001:  # Tambah epsilon untuk menghindari error pembulatan
                # Konversi nilai asal ke Celsius terlebih dahulu
                celsius = self.ke_celsius(suhu, self.kode_skala[dari])
                
                # Konversi ke semua skala
                c = celsius
                f = self.dari_celsius(celsius, 'F')
                k = self.dari_celsius(celsius, 'K')
                r = self.dari_celsius(celsius, 'R')
                
                # Klasifikasi
                klasifikasi = self.klasifikasi_suhu(celsius)
                
                # Tampilkan baris
                print(f"{suhu:<15.2f} {c:<15.2f} {f:<15.2f} {k:<15.2f} {r:<15.2f} {klasifikasi:<15}")
                
                suhu += step
                
            print("="*105)
            
        except ValueError:
            print("Error: Input tidak valid!")
        except Exception as e:
            print(f"Error: {e}")
    
    # Menu klasifikasi suhu
    def menu_klasifikasi(self):
        print("\n" + "="*50)
        print("=== KLASIFIKASI SUHU ===")
        
        # Pilih skala
        print("\nPilih skala suhu:")
        for key, value in self.skala_suhu.items():
            print(f"{key}. {value}")
        
        while True:
            skala = input("Pilih skala (1-4): ")
            if skala in self.skala_suhu:
                break
            print("Pilihan tidak valid!")
        
        # Input nilai suhu
        try:
            nilai = float(input("Masukkan nilai suhu: "))
            
            # Konversi ke Celsius untuk klasifikasi
            celsius = self.ke_celsius(nilai, self.kode_skala[skala])
            klasifikasi = self.klasifikasi_suhu(celsius)
            
            print(f"\nSuhu: {nilai}{self.skala_suhu[skala].split('(')[1].replace(')', '')}")
            print(f"Suhu dalam Celsius: {celsius:.2f}°C")
            print(f"Klasifikasi: {klasifikasi}")
            
        except ValueError:
            print("Error: Input tidak valid!")
    
    # Menu informasi
    def menu_informasi(self):
        print("\n" + "="*50)
        print("=== INFORMASI RUMUS KONVERSI ===")
        print("\nRumus Konversi Suhu:")
        print("-" * 30)
        print("Celsius → Fahrenheit: (C × 9/5) + 32")
        print("Celsius → Kelvin    : C + 273.15")
        print("Celsius → Reaumur   : C × 4/5")
        print("Fahrenheit → Celsius: (F - 32) × 5/9")
        print("Kelvin → Celsius    : K - 273.15")
        print("Reaumur → Celsius   : R × 5/4")
        print("\nKlasifikasi Suhu (dalam Celsius):")
        print("-" * 30)
        print("Beku        : ≤ 0°C")
        print("Dingin      : 1°C - 15°C")
        print("Normal      : 16°C - 25°C")
        print("Panas       : 26°C - 35°C")
        print("Sangat Panas: > 35°C")
    
    # Menu utama
    def jalankan(self):
        while True:
            print("\n" + "="*50)
            print("=== KALKULATOR SUHU ===")
            print("1. Konversi Satuan")
            print("2. Tabel Konversi")
            print("3. Klasifikasi Suhu")
            print("4. Informasi Rumus")
            print("5. Keluar")
            
            pilihan = input("Pilih menu (1-5): ")
            
            if pilihan == '1':
                self.menu_konversi()
            elif pilihan == '2':
                self.menu_tabel()
            elif pilihan == '3':
                self.menu_klasifikasi()
            elif pilihan == '4':
                self.menu_informasi()
            elif pilihan == '5':
                print("Terima kasih telah menggunakan kalkulator suhu!")
                break
            else:
                print("Pilihan tidak valid!")

# Program utama
if __name__ == "__main__":
    kalkulator = KalkulatorSuhu()
    kalkulator.jalankan()