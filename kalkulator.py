def input_angka(prompt, larang_nol=False):
    """Meminta input angka valid dari pengguna dengan validasi exception."""
    while True:
        try:
            nilai_str = input(prompt).strip()
            if not nilai_str:
                raise ValueError("Input tidak boleh kosong.")
            
            nilai = float(nilai_str)
            
            if larang_nol and nilai == 0:
                raise ZeroDivisionError("Penyebut tidak boleh bernilai nol (0).")
                
            return nilai
        except ValueError:
            print("❌ Kesalahan: Masukkan angka yang valid (contoh: 10 atau 4.5).")
        except ZeroDivisionError as e:
            print(f"❌ Kesalahan: {e}")


def kalkulator_pembagian():
    print("=== PROGRAM PEMBAGIAN DENGAN VALIDASI & EXCEPTION ===")
    
    while True:
        try:
            angka1 = input_angka("Masukkan angka pertama (pembilang): ")
            angka2 = input_angka("Masukkan angka kedua (penyebut)  : ", larang_nol=True)
            
            hasil = angka1 / angka2
            print(f"\n✅ Hasil: {angka1} / {angka2} = {hasil:.2f}")
            
        except Exception as e:
            # Menangkap kesalahan tak terduga lainnya agar program tetap aman
            print(f"❌ Terjadi kesalahan tak terduga: {e}")
            
        # Validasi pilihan untuk mengulang atau keluar
        while True:
            lanjut = input("\nIngin menghitung lagi? (y/n): ").strip().lower()
            if lanjut in ("y", "n"):
                break
            print("⚠️ Pilihan tidak valid. Ketik 'y' untuk lanjut atau 'n' untuk keluar.")
            
        if lanjut == "n":
            print("Program selesai. Terima kasih!")
            break


if __name__ == "__main__":
    kalkulator_pembagian()