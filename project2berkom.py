# ==== Konstanta ====
jumlah_hari = 7     # Jumlah hari data hujan yang diinput
jendela_hari = 3    # Hujan kumulatif 3 hari terakhir
batas_lebat = 50    # Indikator suatu hujan dikatakan lebat jika >= 50mm/hari

# ==== Data Array ====
nama_indikator = ["Hujan kumulatif 3 hari", "Kemiringan lereng", "Penutupan lahan", "Hari lebat berturut-turut", "Jenis tanah"]
bobot_penilaian = [0.25, 0.25, 0.25, 0.125, 0.125]
jenis_tanah = ["Tanah liat padat", "Tanah lempung berliat", "Tanah lembung berdebu", "Tanah berpasir lepas"]
penutupan_lahan = ["Hutan lebat", "Tanaman campuran", "Perkebunan/sawah irigasi", "Kawasan industri", "Lahan terbuka (tanah kosong)"]

# ==== Subprogram input ====
def input_angka(pesan, minimal, maksimal):
    angka = minimal - 1
    while angka < minimal or angka > maksimal:
        angka = float(input(pesan))
        if angka < minimal or angka > maksimal:
            print("Input tidak valid, coba lagi")
    return angka

def input_curah_hujan():
    hujan = []
    print("\nMasukkan curah hujan harian (mm). Hari 1 = terlama, Hari", jumlah_hari, "= terbaru")
    for i in range(jumlah_hari):
        nilai = input_angka(f"Hari {str(i+1)} (mm): ", 0, 1000)    
        hujan.append(nilai)
    return hujan

def input_pilihan(judul, daftar):
    print("\n" + judul)
    for i in range(len(daftar)):
        print(f"({i+1}.{daftar[i]})")
    return int(input_angka("Pilih (1-" + str(len(daftar)) + "): ", 1, len(daftar)))

# ==== Subprogram perhitungan data hujan ====
def hitung_kumulatif(hujan, jumlah_hari):
    total = 0
    for i in range(len(hujan) - jumlah_hari, len(hujan)):
        total = total + hujan[i]
    return total

def hitung_hari_lebat_beruntun(hujan, batas):
    terpanjang = 0
    saat_ini = 0
    for i in range(len(hujan)):
        if hujan[i] >= batas:
            saat_ini += 1
            if saat_ini > terpanjang:
                terpanjang = saat_ini
        else:
            saat_ini = 0
    return terpanjang

# ==== Subprogram skor indikator ====
def skor_kumulatif(kumulatif):
    if kumulatif >= 0 and kumulatif < 30:
        return 10
    elif kumulatif < 54:
        return 30
    elif kumulatif < 91:
        return 60
    elif kumulatif <= 120:
        return 85
    elif kumulatif > 120:
        return 100
    
def skor_lereng(derajat):
    if derajat >= 0 and derajat < 15:
        return 10
    elif derajat < 21:
        return 25
    elif derajat < 30:
        return 55
    elif derajat < 40:
        return 75
    elif derajat < 50:
        return 90
    elif derajat >= 50:
        return 100
    
def skor_lahan(jenis):
    if jenis == 1:
        return 20
    elif jenis == 2:
        return 40
    elif jenis == 3:
        return 60
    elif jenis == 4:
        return 80
    elif jenis == 5:
        return 100
    
def skor_hari_lebat(hari):
    if hari == 0:
        return 0
    elif hari == 1:
        return 35
    elif hari == 2:
        return 65
    elif hari == 3:
        return 85
    elif hari >= 4:
        return 100
    
def skor_tanah(jenis):
    if jenis == 1:
        return 25
    elif jenis == 2:
        return 50
    elif jenis == 3:
        return 80
    elif jenis == 4:
        return 100
    
# ==== Subprogram untuk menghtung skor akhir ====
def hitung_skor_akhir(skor_indikator, bobot):
    total = 0
    for i in range(len(skor_indikator)):
        total = total + skor_indikator[i] * bobot[i] 
    return total

def tentukan_status(skor):
    if skor >= 0 and skor <= 25:
        return "AMAN"
    elif skor <= 50:
        return "WASPADA"
    elif skor <= 75:
        return "SIAGA"
    elif skor >= 75:
        return "AWAS"
    
def rekomendasi(status):
    if status == "AWAS":
        return "Hindari area lereng, siapkan dan lakukan evakuasi."
    elif status == "SIAGA":
        return "Siapkan jalur evakuasi dan pantau retakan atau mata air keruh di lereng."
    elif status == "WASPADA":
        return "Tingkatkan kewaspadaan dan pantau hujan hari berikutnya."
    elif status == "AMAN":
        return "Kondisi relatif aman, tetap pantau prakiraan cuaca."
    
# ==== Subprogram tampilan ====
def tampilan_hasil(hujan, kumulatif, beruntun, derajat, tanah, lahan, skor_indikator, skor, status):
    total = 0
    for i in range(len(hujan)):
        total = total + hujan[i]
    print("\n===== HASIL ANALISIS - JATINANGOR =====")
    print(f"Hujan harian (mm)         : {hujan}")
    print(f"Total hujan {jumlah_hari} hari        : {total} mm")
    print(f"Kumulatif {jendela_hari} hari terakhir : {kumulatif} mm")
    print(f"Hari lebat berturut-turut : {beruntun} hari")
    print(f"Kemiringan lereng         : {derajat} derajat")
    print(f"Jenis tanah               : {jenis_tanah[tanah - 1]}")
    print(f"Penutupan lahan           : {penutupan_lahan[lahan - 1]}")
    print("\n--- Rincian Skor ---")
    for i in range(len(nama_indikator)):
        kontribusi = skor_indikator[i] * bobot_penilaian[i]
        print(f"{i + 1}. {nama_indikator[i]}: skor {skor_indikator[i]} x bobot {bobot_penilaian[i] * 100}% = {round(kontribusi, 2)}")
    print("\nSkor akhir                   :", round(skor, 2), "/ 100")
    print("STATUS                       :", status)
    print("Rekomendasi                  :", rekomendasi(status))
    

# Program utama
def main():
    print("=" * 45)
    print("SISTEM PERINGATAN DINI LONGSOR - JATINANGOR".center(45))
    print("=" * 45)
    lagi = "y"
    while lagi == "y":
        hujan = input_curah_hujan()
        derajat = input_angka("\nKemiringan lereng (0-90 derajat): ", 0, 90)
        tanah = input_pilihan("Jenis/tekstur tanah: ", jenis_tanah)
        lahan = input_pilihan("Penutupan lahan: ", penutupan_lahan)
        
        kumulatif = hitung_kumulatif(hujan, jendela_hari)
        beruntun = hitung_hari_lebat_beruntun(hujan, batas_lebat)
        
        skor_indikator = [skor_kumulatif(kumulatif), skor_lereng(derajat), skor_lahan(lahan), skor_hari_lebat(beruntun), skor_tanah(tanah)]
        
        skor = hitung_skor_akhir(skor_indikator, bobot_penilaian)
        status = tentukan_status(skor)
        tampilan_hasil(hujan, kumulatif, beruntun, derajat, tanah, lahan, skor_indikator, skor, status)
        
        lagi = input("\nAnalisis titik/periode lain? (y/n): ").lower()
        while lagi != "y" and lagi != "n":
            lagi = input("Jawab y atau n: ").lower()
    print("\nTerima kasih, tetap waspada!")
    
main()