teks_asli = input("Masukkan teks (tanpa spasi): ").upper()

suku_awal = 1
beda = 4
teks_sandi = " "

for posisi in range(len(teks_asli)):
    huruf = teks_asli[posisi]
    
    langkah_geser = suku_awal + posisi * beda
    
    angka_huruf = ord(huruf) - ord('A')
    
    angka_baru = (angka_huruf + langkah_geser) % 26
    
    huruf_baru = chr(angka_baru + ord('A'))
    
    teks_sandi += huruf_baru


print("Teks asli   :", teks_asli)
print("Teks sandi  :", teks_sandi)