"""İkili sınıflandırma için dürüst değerlendirme raporu.

Kullanım:
    python olc.py test_tahminleri.csv --gercek tani --tahmin olasilik

CSV'de iki sütun olmalı: gerçek etiket (0/1) ve modelin verdiği olasılık (0-1).
"""
import argparse
import numpy as np
import pandas as pd


def rapor(y, p, esik=0.5):
    t = (p >= esik).astype(int)
    dp = int(((t == 1) & (y == 1)).sum())   # doğru pozitif
    yp = int(((t == 1) & (y == 0)).sum())   # yanlış pozitif
    dn = int(((t == 0) & (y == 0)).sum())   # doğru negatif
    yn = int(((t == 0) & (y == 1)).sum())   # yanlış negatif
    duyarlilik = dp / (dp + yn) if dp + yn else float("nan")
    kesinlik = dp / (dp + yp) if dp + yp else float("nan")
    ozgulluk = dn / (dn + yp) if dn + yp else float("nan")
    f1 = 2 * kesinlik * duyarlilik / (kesinlik + duyarlilik) if kesinlik + duyarlilik else float("nan")
    return dict(esik=esik, dogruluk=(dp + dn) / len(y), duyarlilik=duyarlilik,
                kesinlik=kesinlik, ozgulluk=ozgulluk, f1=f1, DP=dp, YP=yp, DN=dn, YN=yn)


def yaz(r):
    print(f"\nEşik {r['esik']:.2f}")
    print("                   Model: var   Model: yok")
    print(f"  Gerçek: var      {r['DP']:9}    {r['YN']:10}")
    print(f"  Gerçek: yok      {r['YP']:9}    {r['DN']:10}")
    print(f"\n  Doğruluk    : {r['dogruluk']:.3f}")
    print(f"  Duyarlılık  : {r['duyarlilik']:.3f}   (gerçek vakaların bu kadarını yakaladı)")
    print(f"  Kesinlik    : {r['kesinlik']:.3f}   ('var' dediklerinin bu kadarı gerçekten var)")
    print(f"  Özgüllük    : {r['ozgulluk']:.3f}   (sağlamların bu kadarını doğru geçti)")
    print(f"  F1          : {r['f1']:.3f}")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("dosya")
    a.add_argument("--gercek", required=True)
    a.add_argument("--tahmin", required=True)
    a.add_argument("--esik", type=float, default=0.5)
    n = a.parse_args()

    df = pd.read_csv(n.dosya)
    y = df[n.gercek].to_numpy().astype(int)
    p = df[n.tahmin].to_numpy().astype(float)

    print("=" * 62)
    print(f"{len(y)} örnek · gerçek pozitif oranı {y.mean():.1%}")
    print("=" * 62)
    print("\nTABAN SONUÇLAR (modeliniz bunları geçmeli)")
    print(f"  Hepsine 'yok' demek      : doğruluk {1 - y.mean():.3f}, duyarlılık 0.000")
    print(f"  Rastgele tahmin          : doğruluk ~0.500")

    yaz(rapor(y, p, n.esik))

    print("\n" + "-" * 62)
    print("EŞİK DEĞİŞİRSE NE OLUR?")
    print(f"{'eşik':>6} {'duyarlılık':>12} {'kesinlik':>10} {'yanlış alarm':>14}")
    for e in (0.3, 0.4, 0.5, 0.6, 0.7):
        r = rapor(y, p, e)
        print(f"{e:>6.2f} {r['duyarlilik']:>12.3f} {r['kesinlik']:>10.3f} {r['YP']:>14}")
    print("\nHangi eşiğin doğru olduğuna alanınız karar verir:")
    print("kaçırılan vaka mı daha pahalı, yanlış alarm mı?")
    print("Seçtiğiniz eşiği ve gerekçesini model kartına yazın.")
