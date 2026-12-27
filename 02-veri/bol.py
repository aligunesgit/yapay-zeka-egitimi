"""Grup bazlı veri bölme: aynı grubun örnekleri tek bir kümeye düşer.

Kullanım:
    python bol.py veri.csv --grup hasta_id --etiket tani
    python bol.py veri.csv --grup bahce --etiket aflatoksin_var --test 0.2

Grup sütununuz yoksa --grup vermeyin; o zaman satır bazlı bölünür
(yalnız her satır bağımsızsa doğrudur).
"""
import argparse, sys
import pandas as pd
import numpy as np


def bol(df, grup=None, test=0.15, dogrulama=0.15, tohum=42):
    rng = np.random.default_rng(tohum)
    if grup:
        if grup not in df.columns:
            sys.exit(f"HATA: '{grup}' sütunu dosyada yok. Sütunlar: {list(df.columns)}")
        birimler = df[grup].dropna().unique()
    else:
        birimler = df.index.to_numpy()
    birimler = rng.permutation(birimler)
    n = len(birimler)
    n_test = max(1, int(round(n * test)))
    n_dog = max(1, int(round(n * dogrulama)))
    pay = {"test": set(birimler[:n_test]),
           "dogrulama": set(birimler[n_test:n_test + n_dog]),
           "egitim": set(birimler[n_test + n_dog:])}
    anahtar = df[grup] if grup else df.index.to_series()
    return {ad: df[anahtar.isin(k)].copy() for ad, k in pay.items()}


def denetle(parcalar, grup, etiket):
    print("\n" + "=" * 58)
    kume = {}
    for ad in ("egitim", "dogrulama", "test"):
        d = parcalar[ad]
        print(f"{ad:11}: {len(d):6} satır", end="")
        if grup:
            g = set(d[grup]); kume[ad] = g
            print(f"   {len(g):5} grup", end="")
        if etiket and etiket in d.columns and len(d):
            oran = d[etiket].value_counts(normalize=True).round(3).to_dict()
            print(f"   dağılım: {oran}", end="")
        print()

    if grup:
        sizinti = False
        for a, b in (("egitim", "test"), ("egitim", "dogrulama"), ("dogrulama", "test")):
            ortak = kume[a] & kume[b]
            if ortak:
                sizinti = True
                print(f"SIZINTI: {a} ile {b} arasında {len(ortak)} ortak grup var!")
        print("Sızıntı denetimi: TEMİZ. Hiçbir grup iki kümede birden değil."
              if not sizinti else "Bölmeyi düzeltmeden devam etmeyin.")
    else:
        print("UYARI: Grup verilmedi, satır bazlı bölündü.")
        print("Verinizde aynı hastaya/bahçeye/kişiye ait birden çok satır varsa")
        print("bu bölme yanlıştır; --grup ile o sütunu verin.")
    print("=" * 58 + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Grup bazlı veri bölme")
    p.add_argument("dosya", help="CSV dosyası")
    p.add_argument("--grup", default=None, help="Doğal grup sütunu (hasta_id, bahce, gen...)")
    p.add_argument("--etiket", default=None, help="Etiket sütunu (dağılımı göstermek için)")
    p.add_argument("--test", type=float, default=0.15)
    p.add_argument("--dogrulama", type=float, default=0.15)
    p.add_argument("--tohum", type=int, default=42)
    a = p.parse_args()

    df = pd.read_csv(a.dosya)
    print(f"Okundu: {a.dosya}  ({len(df)} satır, {len(df.columns)} sütun)")
    parcalar = bol(df, a.grup, a.test, a.dogrulama, a.tohum)
    denetle(parcalar, a.grup, a.etiket)
    for ad, d in parcalar.items():
        d.to_csv(f"{ad}.csv", index=False)
        print(f"Yazıldı: {ad}.csv")
