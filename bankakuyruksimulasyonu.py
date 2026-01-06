import pandas as pd
urunler = list(range(1, 22))

r1 = [3, 66, 10, 53, 4, 51, 52, 30, 92, 40, 29, 42, 89, 85, 47, 96, 74, 98, 15, 56, 99]
r2 = [1, 60, 65, 47, 8, 33, 42, 49, 52, 60, 62, 70, 72, 76, 83, 91, 94, 101, 105, 108, 189]
def varis_araligi_zamani(r):
    if r <= 20:
        return 1
    elif r <= 50:
        return 2
    elif r <= 80:
        return 3
    else:
        return 4

def islem_suresi(r):
    if r <= 30:
        return 2
    elif r <= 60:
        return 3
    elif r <= 90:
        return 4
    else:
        return 5


VAZ = [varis_araligi_zamani(r) for r in r1]
IS = [islem_suresi(r) for r in r2]

varis_zamani = []
isleme_baslama = []
islem_bitis = []
bekleme = []
bos_kalma = []
sistemde_sure = []

for i in range(len(urunler)):
    if i == 0:
        varis_zamani.append(VAZ[i])
        isleme_baslama.append(varis_zamani[i])
        bos_kalma.append(varis_zamani[i])
    else:
        varis_zamani.append(varis_zamani[i-1] + VAZ[i])
        isleme_baslama.append(max(varis_zamani[i], islem_bitis[i-1]))
        bos_kalma.append(max(0, isleme_baslama[i] - islem_bitis[i-1]))

    bekleme.append(isleme_baslama[i] - varis_zamani[i])
    islem_bitis.append(isleme_baslama[i] + IS[i])
    sistemde_sure.append(islem_bitis[i] - varis_zamani[i])

df = pd.DataFrame({
    "Ürün": urunler,
    "r1": r1,
    "V.A.Z": VAZ,
    "V.Z": varis_zamani,
    "İşleme Başlama Zamanı": isleme_baslama,
    "Ürün Bekleme Süresi": bekleme,
    "Makinenin Boş Kalma Süresi": bos_kalma,
    "r2": r2,
    "İşlem Süresi": IS,
    "İşlem Bitiş Süresi": islem_bitis,
    "Ürünün Sistemde Geçirdiği Süre": sistemde_sure
})

print(df)
