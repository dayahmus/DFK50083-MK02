data_mentah = "   b001:mUdaHnya pYtHon:39.90:5 , b002:bElAjAr dAtA sCiEnCe:49.90:2 , b003:aSaS a.i. uNtUk pEmUlA:55.00:0  "

data_bersih_awal = data_mentah.strip()

senarai_buku_mentah = data_bersih_awal.split(",")

senarai_buku_bersih = []
for buku in senarai_buku_mentah:
    maklumat = buku.split(":")
    
    id_buku = maklumat[0].strip().upper()                  
    tajuk_buku = maklumat[1].strip().title()              
    harga = float(maklumat[2].strip())                   
    stok = int(maklumat[3].strip())                        
    
    senarai_buku_bersih.append([id_buku, tajuk_buku, harga, stok])


inventori = {}

for buku in senarai_buku_bersih:
    id_buku = buku[0]
    inventori[id_buku] = (buku[1], buku[2], buku[3])

if "B002" in inventori:
    tajuk, harga, stok_lama = inventori["B002"]
    stok_baru = stok_lama + 10
    inventori["B002"] = (tajuk, harga, stok_baru)

genre_haziq = {"Teknologi", "Sains", "Biografi", "Fiksyen"}
genre_siti = {"Masakan", "Sains", "Novel", "Teknologi", "Kesihatan"}

genre_bersama = genre_haziq.intersection(genre_siti)

genre_hanya_haziq = genre_haziq.difference(genre_siti)

semua_genre = genre_haziq.union(genre_siti)


pesanan_pelanggan = ["B001", "B003", "B001", "B999"]

jumlah_bil = 0.0

buku_gagal_dibeli = []

for id_pesanan in pesanan_pelanggan:
    if id_pesanan not in inventori:
        print(f"Ralat: Buku {id_pesanan} tidak wujud!")
        buku_gagal_dibeli.append(id_pesanan)
    
    else:
        tajuk, harga, stok = inventori[id_pesanan]
        
        if stok > 0:
            jumlah_bil += harga                    
            stok_baru = stok - 1                  
            inventori[id_pesanan] = (tajuk, harga, stok_baru)
            
        else:
            print(f"Maaf, Buku {tajuk} telah habis stok!")
            buku_gagal_dibeli.append(id_pesanan)

print("\n" + "="*50)
print("HASIL LAPORAN AKHIR")
print("="*50)

print("1. Keadaan Akhir Inventori:")
for k, v in inventori.items():
    print(f"   - {k}: {v}")

print("\n2. Hasil Analisis Set (Genre):")
print(f"   - Genre diminati bersama: {genre_bersama}")
print(f"   - Genre hanya diminati Haziq: {genre_hanya_haziq}")
print(f"   - Semua genre: {semua_genre}")

print(f"\n3. Nilai Akhir Jumlah Bil: RM{jumlah_bil:.2f}")

print(f"4. Senarai Buku Gagal Dibeli: {buku_gagal_dibeli}")
print("="*50)