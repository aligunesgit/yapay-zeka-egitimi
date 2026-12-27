"""Ortamın hazır olup olmadığını denetler. Çalıştırma: python kontrol.py"""
import sys, platform

print("=" * 55)
print("ORTAM DENETİMİ")
print("=" * 55)
print(f"Python  : {sys.version.split()[0]}  ({platform.system()})")

def surum(ad, isim=None):
    try:
        m = __import__(ad)
        print(f"{(isim or ad):8}: {getattr(m, '__version__', 'kurulu')}")
        return m
    except ImportError:
        print(f"{(isim or ad):8}: KURULU DEĞİL")
        return None

torch = surum("torch")
surum("transformers")
surum("sklearn", "sklearn")
surum("pandas")
surum("numpy")

print("-" * 55)
if torch is None:
    print("PyTorch yok. Kurmak için: pip install torch")
elif torch.cuda.is_available():
    ad = torch.cuda.get_device_name(0)
    gb = torch.cuda.get_device_properties(0).total_memory / 1024**3
    print(f"Ekran kartı: {ad}  ({gb:.1f} GB)")
    print("Hazırsınız. Eğitim hızlı çalışacak.")
elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
    print("Apple Silicon hızlandırması açık (mps). Hazırsınız.")
else:
    print("Ekran kartı görünmüyor; eğitim işlemcide ve yavaş çalışacak.")
    print("Bulut ortamındaysanız çalışma türünü GPU yapın.")
print("=" * 55)
