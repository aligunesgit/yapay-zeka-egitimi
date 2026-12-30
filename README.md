# Kendi Alanınızda Bir Yapay Zekâ Modeli Geliştirme Yönergesi

Dr. Öğr. Üyesi Ali Güneş · İstanbul Atlas Üniversitesi, Yazılım Mühendisliği

Hangi bölümden olursanız olun, beş günde kendi alanınızda bir model geliştirip sınayabilirsiniz. Kod bilmeniz gerekmiyor.

## Bu yönerge ne vaat ediyor

Beş günün sonunda elinizde çalışan bir model, onu anlatan bir sayfa ve bir değerlendirme olacak. Amaç yayımlanacak bir çalışma değil; bütün aşamaları bir kez kendi elinizle geçmek.

**Çalışmayan model de kabul edilir.** Tek şart, neden çalışmadığını yazmanız.

### Ne vaat etmiyor

- Alanınızın en iyi modelini kurmayı
- Yayına hazır bir sonuç
- Kod yazmayı öğretmeyi: kodlar hazır, siz yalnız kendi verinizi koyacaksınız

### Beş günlük takvim

| Gün | Ne yapacaksınız |
| --- | --- |
| 1 | Soruyu yazın, verinizi belirleyin (Adım 1-2) |
| 2 | Veriyi düzenleyin ve bölün (Adım 3) |
| 3 | Ortamı açın, modeli çalıştırın (Adım 4-5) |
| 4 | Sonucu okuyun, iyileştirin (Adım 6) |
| 5 | Model kartını yazın, teslim edin (Adım 7) |

## Adım 1: Sorunuzu yazın

Bu adımda kod yok ve en çok atlanan adım bu. Yanlış soruyla başlayan proje bitmez.

Sorunuzu şu kalıba oturtun:

> **\[Şu girdiden\]** yola çıkarak **\[şu çıktıyı\]** tahmin etmek. Doğru yanıtı **\[şu kaynak\]** veriyor. Elimde **\[şu kadar\]** etiketli örnek var.

### Üç test

Sorunuz bir model sorusu mu? Üçüne de evet diyebiliyorsanız evet.

1. **Tekrar eden bir karar mı?** Bir uzman bunu yılda yüzlerce kez yapıyor mu? Tek seferlik bir yorum modele dönüşmez.
2. **Geçmiş örnek var mı?** Daha önce verilmiş, kayda geçmiş kararlar elinizde mi? Model geçmişten öğrenir.
3. **Doğruyu kim söylüyor?** Her örnek için tartışmasız bir doğru yanıt üreten bir ölçüm, bir uzman ya da bir kayıt olmalı. Buna **etiket** diyoruz.

Üçüncüsü en önemlisi. Etiketi kimin ürettiğini söyleyemiyorsanız henüz bir model sorunuz yok.

### Bölümlere göre örnekler

| Bölüm | Örnek soru | Etiketi kim veriyor? |
| --- | --- | --- |
| Tıp | Dermoskopi görüntüsünden lezyon iyi huylu mu, kötü huylu mu? | Biyopsi sonucu |
| Hemşirelik | Vardiya notundan hastada düşme riski var mı? | Kayda geçmiş düşme olayları |
| Moleküler biyoloji | Gen varyantı protein işlevini bozuyor mu? | ClinVar gibi veri tabanlarındaki uzman kararı |
| Ziraat | Yaprak fotoğrafından hastalık türü hangisi? | Ziraat mühendisinin tanısı |
| Gıda | Spektral ölçümden numune sınırı aşıyor mu? | Laboratuvar ölçümü |
| İnşaat | Karışım oranlarından 28 günlük dayanım kaç MPa? | Deney raporu |
| Makine | Titreşim kaydından rulman arızalı mı? | Bakım kayıtları |
| Hukuk | Dilekçe hangi şikâyet türüne giriyor? | Birimin kendi sınıflandırması |
| Eğitim | Öğrenci yanıtında kavram yanılgısı var mı? | İki uzmanın ortak etiketi |
| Psikoloji | Ölçek puanlarından terapiyi bırakma riski var mı? | Takip kayıtları |
| İktisat | Firma göstergelerinden ödeme gecikmesi olur mu? | Gerçekleşen ödemeler |
| Dilbilim | Metin hangi döneme ya da ağıza ait? | Uzman etiketi |
| İletişim | Haber metninin çerçevesi hangisi? | Kodlayıcıların ortak kararı |
| Mimarlık | Cephe fotoğrafından yapı dönemi hangisi? | Envanter kaydı |

Tablodaki soruların hiçbiri “yapay zekâ ile X” biçiminde değil. Hepsinde girdi, çıktı ve doğrunun kaynağı belli.

### Kötü sorular ve düzeltilmiş hâlleri

| Kötü | Sorun | Düzeltilmiş |
| --- | --- | --- |
| Yapay zekâyı alanımda kullanmak | Soru değil, niyet | Yukarıdaki kalıba oturtun |
| Hastalığı teşhis eden bir sistem | Hangi hastalık, hangi girdi, doğruyu kim söylüyor? | Akciğer grafisinden pnömoni var mı; doğruyu radyolog raporu söylüyor |
| Metinleri analiz etmek | Çıktı yok | Dilekçeyi altı şikâyet türünden birine ayırmak |
| En iyi modeli bulmak | Sonu yok | Önce bir model çalıştırın, sonra karşılaştırın |

### Bu adımı bitirdiniz mi?

- [ ] Sorum tek cümlede yazılı
- [ ] Girdi ve çıktı belli
- [ ] Etiketi kimin ürettiğini yazdım
- [ ] Kaç etiketli örneğim olduğunu biliyorum
- [ ] Bir uzman bu soruyu veriye bakarak yanıtlayabilir

## Adım 2: Yolunuzu seçin

Verinizin biçimi yolunuzu belirler. Üç yol da aynı adımları izler.

![Verinizin türü, izleyeceğiniz yolu belirler](gorseller/yol-secimi.png)

| Verinizde ne var? | Örnek | Dosya düzeni | Yolunuz | En az |
| --- | --- | --- | --- | --- |
| Görüntü | Fotoğraf, mikroskop, MR, uydu | Sınıf başına bir klasör | A yolu | 50 görüntü / sınıf |
| Metin | Belge, anket yanıtı, dilekçe, makale | CSV: metin, etiket | B yolu | 100 metin / sınıf |
| Tablo | Ölçüm, puan, sensör kaydı, anket skoru | CSV: sütunlar + hedef | C yolu | 200 satır |

Üç yolun adımları aynıdır: hazır model, kendi verinizle eğitim, dürüst sınama.

Hangi yolda olduğunuzu not edin: Adım 5’te kendi yolunuzun kodunu kullanacaksınız.

### Emin olamadıysanız

- **Verim hem görüntü hem ölçüm içeriyor.** Önce birini seçin, ötekini sonraya bırakın. İkisini birleştirmek ayrı bir çalışmadır.
- **Verim ses veya video.** Ses, görüntüye çevrilerek işlenir; A yolundan gidin ama bir uzmana danışın. Video için beş gün yetmez.
- **Verim serbest metin ama İngilizce.** B yolundan gidin, yalnız modeli İngilizce bir modelle değiştirin.
- **Çıktım sayı (dayanım, sıcaklık, puan).** Yine C yolu; kodda sınıflandırma yerine regresyon karşılığını kullanın.

Tablo verisinde derin öğrenmeye gerek yoktur. C yolu ağaç yöntemleriyle çalışır: daha hızlıdır, daha iyi sonuç verir ve hangi sütunun önemli olduğunu gösterir.

## Adım 3: Veriyi hazırlayın

En uzun süren adım budur. Projelerin çoğu burada biter.

### Kaç örnek gerekir?

| Durum | En az | Rahat |
| --- | --- | --- |
| Sınıflandırma (her sınıf için) | 50 | 200 üstü |
| Sayısal tahmin | 200 | 1.000 üstü |
| Türkçe metin sınıflandırma (her sınıf) | 100 | 500 üstü |

Hazır bir modelin üstüne kurduğunuz için bu kadarı yeter. Daha azı varsa soruyu daraltın: üç sınıf yerine iki sınıf sorun.

> ⚠️ Veri toplamayı beklemeyin. Elinizde 200 örnek varsa bugün onunla başlayın. 20.000 örnek bekleyen proje beş günde bitmez.

### Dosyanız nasıl düzenlenmeli?

**Görüntü için:** her sınıf bir klasör, klasör adı sınıfın adı.

```
verilerim/
  iyi_huylu/    resim001.jpg, resim002.jpg ...
  kotu_huylu/   resim045.jpg, resim046.jpg ...
```

**Metin ve tablo için:** tek bir CSV dosyası. Excel’de hazırlayıp *Farklı kaydet > CSV UTF-8* ile kaydedin.

| metin | etiket | grup |
| --- | --- | --- |
| Ders materyalleri yüklenmiyor | sikayet | ogrenci\_12 |
| Kayıtlar sonradan izlenebilse iyi olur | oneri | ogrenci\_12 |

Sütun adlarında Türkçe karakter ve boşluk kullanmayın: `tani` yazın, `tanı` veya `hasta tanısı` yazmayın.

### Etiketleme

Etiketi siz üretiyorsanız üç kural:

1. **Önce kuralı yazın, sonra etiketleyin.** “Hangi durumda hangi etiketi veriyorum?” sorusunun yanıtı yazılı olsun.
2. **İki kişi etiketlesin.** En az 50 örneği iki kişi bağımsız etiketlesin. Uyuşmadığınız oranı not edin; model bundan daha iyi olamaz.
3. **Emin olmadıklarınızı ayırın.** Silmeyin, ayrı tutun. Sayısını model kartına yazın.

### Gizlilik

Veriniz insanlardan geliyorsa, kod yazmadan önce:

- **Etik kurul onayı** alın ya da mevcut onayınızın bu kullanımı kapsadığını doğrulayın.
- **Kimlik bilgilerini çıkarın:** ad, T.C. kimlik numarası, dosya numarası, adres, tarih. Görüntülerde dosya adında ve üst verisinde de olabilir.
- **Bulut ortamına yüklemeyin.** Kimliksizleştirilmemiş veri kendi bilgisayarınızda veya kurum sunucusunda kalır. Adım 4’te bunun için bir seçenek var.

### Bölme: işin püf noktası

Veriyi üçe ayırırsınız.

| Küme | Ne işe yarar | Oran |
| --- | --- | --- |
| Eğitim | Model ayarlarını bulur | %70 |
| Doğrulama | Seçimleri yaparsınız | %15 |
| Test | **Bir kez**, en sonda bakılır | %15 |

**Kural:** Bölmeyi örneğe göre değil, **doğal gruba** göre yapın. Aynı hastanın beş görüntüsü varsa, beşi birden ya eğitimde ya testte olmalı. Değilse model hastayı tanır, hastalığı değil. Bu hataya **veri sızıntısı** denir ve %99 doğruluk üretir.

| Alanınız | Doğal grup |
| --- | --- |
| Tıp, hemşirelik | Hasta |
| Ziraat, gıda | Bahçe, parsel veya parti |
| Moleküler biyoloji | Gen veya protein ailesi |
| Eğitim | Öğrenci veya sınıf |
| Mühendislik | Deney partisi veya cihaz |
| Sosyal bilimler | Katılımcı veya kurum |
| Dilbilim, iletişim | Yazar veya kaynak |

Grup sütununu CSV’nize ekleyin. Adım 5’teki kod bunu kullanacak.

## Adım 4: Çalışma ortamını açın

Bilgisayarınıza hiçbir şey kurmanız gerekmiyor. Tarayıcıdan açılan ücretsiz ortamlar var ve içlerinde eğitim için gereken ekran kartı bulunuyor.

### Üç seçenek

| Seçenek | Ne zaman | Sınırı |
| --- | --- | --- |
| Ücretsiz bulut ortamı | İlk kez deniyorsanız | Oturum birkaç saat sonra kapanır |
| Kendi bilgisayarınız | Veriniz gizliyse, dışarı çıkamazsa | Ekran kartı yoksa yavaş |
| TRUBA | Büyük model, uzun eğitim | Başvuru ve kuyruk süresi |

**Kimliksizleştirilmemiş insan verisiyle çalışıyorsanız buluta yüklemeyin.** O durumda kendi bilgisayarınızda veya kurum sunucunuzda çalışın.

### Bulut ortamını açmak: altı adım

1. Tarayıcınızdan **colab.research.google.com** adresini açın ve Google hesabınızla girin.
2. **Dosya > Yeni not defteri** deyin. Karşınıza boş bir sayfa gelir.
3. Üst menüden **Çalışma zamanı > Çalışma zamanı türünü değiştir** deyin, **T4 GPU** seçin, kaydedin. Bu adımı atlarsanız eğitim saatlerce sürer.
4. Sayfadaki kutuya aşağıdaki denetim kodunu yapıştırın ve soldaki oynat düğmesine basın.
5. Sol kenardaki **klasör simgesine** tıklayın, veri dosyanızı oraya sürükleyip bırakın.
6. Yeni bir kutu açmak için **+ Kod** düğmesine basın. Adım 5’teki kodlar buraya gelecek.

```python
# Ortam denetimi: bunu ilk kutuya yapıştırıp çalıştırın
import torch
print("PyTorch sürümü:", torch.__version__)
if torch.cuda.is_available():
    print("Ekran kartı hazır:", torch.cuda.get_device_name(0))
else:
    print("EKRAN KARTI YOK. Çalışma zamanı türünü GPU yapın (3. adım).")
```

Çıktıda ekran kartının adını görüyorsanız hazırsınız.

### Bilmeniz gereken üç şey

- **Kutuları sırayla çalıştırın.** Bir kutunun çıktısı bir sonrakinin girdisidir. Sırayı atlarsanız hata alırsınız.
- **Oturum kapanırsa dosyalarınız silinir.** Sonuçlarınızı ve modelinizi kendi bilgisayarınıza indirin.
- **Hata alırsanız** son satırı kopyalayıp aratın veya bir yapay zekâ asistanına sorun.

### Kendi bilgisayarınızda çalışacaksanız

Python kurulu değilse önce Anaconda yükleyin, sonra komut satırında:

```bash
pip install torch torchvision transformers scikit-learn pandas matplotlib
jupyter notebook
```

Tarayıcıda açılan sayfa Colab ile hemen hemen aynı çalışır.

## Adım 5: Modeli çalıştırın

Yolunuza ait bölümü bulun, kod kutularını **sırayla** kopyalayıp çalıştırın. Değiştirmeniz gereken yerler `# DEĞİŞTİRİN` ile işaretli; başka hiçbir yere dokunmanıza gerek yok.

Üç yol da aynıdır: hazır model alınır, kendi verinizle eğitim sürdürülür, test kümesiyle sınanır.

### A yolu: görüntü

```python
# 1. KUTU - hazırlık
import torch, numpy as np, random
from torch import nn
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms
from torchvision.models import resnet18, ResNet18_Weights

TOHUM = 42
random.seed(TOHUM); np.random.seed(TOHUM); torch.manual_seed(TOHUM)
AYGIT = "cuda" if torch.cuda.is_available() else "cpu"

KLASOR = "verilerim"   # DEĞİŞTİRİN: sınıf klasörlerinizin bulunduğu klasör
YIGIN  = 32            # DEĞİŞTİRİN: bellek dolarsa 16 ya da 8 yapın

normal = transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
egitim_d = transforms.Compose([transforms.Resize((224, 224)),
                               transforms.RandomHorizontalFlip(),
                               transforms.RandomRotation(10),
                               transforms.ToTensor(), normal])

veri = datasets.ImageFolder(KLASOR, transform=egitim_d)
SINIFLAR = veri.classes
print("sınıflar:", SINIFLAR, "| örnek:", len(veri))

n = len(veri); n_test = int(n*0.15); n_dog = int(n*0.15)
egitim, dogrulama, test = random_split(veri, [n-n_test-n_dog, n_dog, n_test],
                          generator=torch.Generator().manual_seed(TOHUM))
yk_e = DataLoader(egitim, batch_size=YIGIN, shuffle=True)
yk_d = DataLoader(dogrulama, batch_size=YIGIN)
yk_t = DataLoader(test, batch_size=YIGIN)
print(f"eğitim {len(egitim)} · doğrulama {len(dogrulama)} · test {len(test)}")
```

```python
# 2. KUTU - hazır modeli al ve eğit
model = resnet18(weights=ResNet18_Weights.DEFAULT)
model.fc = nn.Linear(model.fc.in_features, len(SINIFLAR))
model = model.to(AYGIT)

kayip_f = nn.CrossEntropyLoss()
iyilestirici = torch.optim.AdamW(model.parameters(), lr=3e-4)

def gecis(yukleyici, egit=False):
    model.train() if egit else model.eval()
    k, d, a = 0.0, 0, 0
    with torch.set_grad_enabled(egit):
        for x, y in yukleyici:
            x, y = x.to(AYGIT), y.to(AYGIT)
            c = model(x); kayip = kayip_f(c, y)
            if egit:
                iyilestirici.zero_grad(); kayip.backward(); iyilestirici.step()
            k += kayip.item()*len(y); d += (c.argmax(1) == y).sum().item(); a += len(y)
    return k/a, d/a

for tur in range(1, 4):      # DEĞİŞTİRİN: tur sayısı, 3-5 arası yeterli
    ek, ed = gecis(yk_e, egit=True)
    dk, dd = gecis(yk_d)
    print(f"tur {tur}: eğitim {ek:.3f}/{ed:.3f} | doğrulama {dk:.3f}/{dd:.3f}")
```

```python
# 3. KUTU - test ve kaydetme
import pandas as pd
model.eval(); gercek, olasilik = [], []
with torch.no_grad():
    for x, y in yk_t:
        p = torch.softmax(model(x.to(AYGIT)), 1)[:, 1]
        olasilik += p.cpu().tolist(); gercek += y.tolist()

pd.DataFrame({"gercek": gercek, "olasilik": olasilik}).to_csv("sonuclar.csv", index=False)
dogruluk = np.mean((np.array(olasilik) >= 0.5).astype(int) == np.array(gercek))
taban = max(np.mean(gercek), 1-np.mean(gercek))
print(f"Test doğruluğu {dogruluk:.3f} · taban {taban:.3f}")
torch.save({"durum": model.state_dict(), "siniflar": SINIFLAR}, "modelim.pt")
```

### B yolu: Türkçe metin

```python
# 1. KUTU - hazırlık
!pip install -q transformers

import torch, numpy as np, random, pandas as pd
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from sklearn.model_selection import train_test_split

TOHUM = 42
random.seed(TOHUM); np.random.seed(TOHUM); torch.manual_seed(TOHUM)
AYGIT = "cuda" if torch.cuda.is_available() else "cpu"

DOSYA    = "verilerim.csv"   # DEĞİŞTİRİN: sütunlar metin ve etiket
SINIFLAR = ["sikayet", "oneri"]   # DEĞİŞTİRİN: etiket 0 ve 1'in adları
UZUNLUK  = 128

df = pd.read_csv(DOSYA)
print(df.etiket.value_counts().to_string())

egitim_df, gecici = train_test_split(df, test_size=0.3, random_state=TOHUM, stratify=df.etiket)
dogrulama_df, test_df = train_test_split(gecici, test_size=0.5, random_state=TOHUM, stratify=gecici.etiket)
print(f"eğitim {len(egitim_df)} · doğrulama {len(dogrulama_df)} · test {len(test_df)}")
```

```python
# 2. KUTU - hazır Türkçe modeli al ve eğit
MODEL = "dbmdz/bert-base-turkish-cased"   # DEĞİŞTİRİN: başka bir Türkçe model de olur
parcalayici = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(
            MODEL, num_labels=len(SINIFLAR)).to(AYGIT)

class Kume(Dataset):
    def __init__(self, d): self.m = d.metin.tolist(); self.e = d.etiket.tolist()
    def __len__(self): return len(self.m)
    def __getitem__(self, i):
        k = parcalayici(self.m[i], truncation=True, padding="max_length",
                        max_length=UZUNLUK, return_tensors="pt")
        k = {a: b.squeeze(0) for a, b in k.items()}
        k["labels"] = torch.tensor(self.e[i]); return k

yk_e = DataLoader(Kume(egitim_df), batch_size=16, shuffle=True)
yk_d = DataLoader(Kume(dogrulama_df), batch_size=16)
yk_t = DataLoader(Kume(test_df), batch_size=16)

iyilestirici = torch.optim.AdamW(model.parameters(), lr=2e-5)

def gecis(yukleyici, egit=False):
    model.train() if egit else model.eval()
    k, d, a = 0.0, 0, 0
    with torch.set_grad_enabled(egit):
        for y in yukleyici:
            y = {x: v.to(AYGIT) for x, v in y.items()}
            c = model(**y)
            if egit:
                iyilestirici.zero_grad(); c.loss.backward(); iyilestirici.step()
            k += c.loss.item()*len(y["labels"])
            d += (c.logits.argmax(1) == y["labels"]).sum().item(); a += len(y["labels"])
    return k/a, d/a

for tur in range(1, 4):
    ek, ed = gecis(yk_e, egit=True); dk, dd = gecis(yk_d)
    print(f"tur {tur}: eğitim {ek:.3f}/{ed:.3f} | doğrulama {dk:.3f}/{dd:.3f}")
```

```python
# 3. KUTU - test ve deneme
model.eval(); gercek, olasilik = [], []
with torch.no_grad():
    for y in yk_t:
        e = y.pop("labels")
        y = {x: v.to(AYGIT) for x, v in y.items()}
        p = torch.softmax(model(**y).logits, 1)[:, 1]
        olasilik += p.cpu().tolist(); gercek += e.tolist()

pd.DataFrame({"gercek": gercek, "olasilik": olasilik}).to_csv("sonuclar.csv", index=False)
print("Test doğruluğu:",
      np.mean((np.array(olasilik) >= 0.5).astype(int) == np.array(gercek)).round(3))

def dene(metin):
    k = parcalayici(metin, return_tensors="pt", truncation=True, max_length=UZUNLUK).to(AYGIT)
    with torch.no_grad(): o = torch.softmax(model(**k).logits, 1)[0]
    return {s: round(float(v), 3) for s, v in zip(SINIFLAR, o)}

print(dene("Kendi cümlenizi buraya yazın"))   # DEĞİŞTİRİN
model.save_pretrained("modelim"); parcalayici.save_pretrained("modelim")
```

### C yolu: tablo

Tablo verisinde derin öğrenmeye gerek yoktur. Aşağıdaki yöntem daha iyi sonuç verir, saniyeler içinde çalışır ve hangi sütunun önemli olduğunu gösterir.

```python
# TEK KUTU - baştan sona
import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, GroupShuffleSplit
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_auc_score
from sklearn.inspection import permutation_importance

TOHUM = 42
DOSYA = "verilerim.csv"   # DEĞİŞTİRİN
HEDEF = "tani"            # DEĞİŞTİRİN: tahmin edilecek sütun
GRUP  = None              # DEĞİŞTİRİN: "hasta_id" gibi doğal grup sütunu, yoksa None

df = pd.read_csv(DOSYA)
print(df.shape); print(df[HEDEF].value_counts().to_string())
print("kopya satır:", df.duplicated().sum())

X = df.drop(columns=[c for c in (HEDEF, GRUP) if c]); y = df[HEDEF]
if GRUP:
    e_i, t_i = next(GroupShuffleSplit(n_splits=1, test_size=0.2,
                    random_state=TOHUM).split(X, y, groups=df[GRUP]))
    X_e, X_t, y_e, y_t = X.iloc[e_i], X.iloc[t_i], y.iloc[e_i], y.iloc[t_i]
    ortak = set(df[GRUP].iloc[e_i]) & set(df[GRUP].iloc[t_i])
    print("sızıntı denetimi:", "TEMİZ" if not ortak else "ORTAK GRUP VAR!")
else:
    X_e, X_t, y_e, y_t = train_test_split(X, y, test_size=0.2, random_state=TOHUM, stratify=y)
    print("UYARI: grup sütunu verilmedi")

taban = DummyClassifier(strategy="most_frequent").fit(X_e, y_e)
print(f"taban doğruluk: {accuracy_score(y_t, taban.predict(X_t)):.3f}")

en_iyi, en_auc = None, -1
for ad, m in {"Gradyan artırma": HistGradientBoostingClassifier(random_state=TOHUM),
              "Rastgele orman": RandomForestClassifier(n_estimators=300, random_state=TOHUM)}.items():
    m.fit(X_e, y_e); p = m.predict_proba(X_t)[:, 1]
    auc = roc_auc_score(y_t, p)
    print(f"{ad}: doğruluk {accuracy_score(y_t,(p>=.5).astype(int)):.3f}  AUC {auc:.3f}")
    if auc > en_auc: en_iyi, en_auc, en_p = m, auc, p

print("\n", confusion_matrix(y_t, (en_p >= .5).astype(int)))
print(classification_report(y_t, (en_p >= .5).astype(int), digits=3))
pd.DataFrame({"gercek": y_t.to_numpy(), "olasilik": en_p}).to_csv("sonuclar.csv", index=False)

onem = permutation_importance(en_iyi, X_t, y_t, n_repeats=10,
                              random_state=TOHUM, scoring="roc_auc")
print("\nEn etkili sütunlar:")
print(pd.Series(onem.importances_mean, index=X.columns).sort_values(ascending=False).head(10).round(4).to_string())
```

> ℹ️ Üç yol da `sonuclar.csv` adında bir dosya üretir. Adım 6 bu dosyayı kullanır.

## Adım 6: Sonucu okuyun

Amaç yüksek sayı değil, doğru sayı.

### Önce bir uyarı: doğruluk tek başına yalan söyler

1.000 örneğin 950’si sağlıklı, 50’si hasta olsun. Hepsine “sağlıklı” diyen model **%95 doğruluk** alır ve tek bir hastayı bulamaz. Bu yüzden aşağıdaki kodu çalıştırın.

```python
# Adım 5'in ürettiği sonuclar.csv dosyasını okur
import pandas as pd, numpy as np
d = pd.read_csv("sonuclar.csv")
y, p = d.gercek.to_numpy(), d.olasilik.to_numpy()

def rapor(esik):
    t = (p >= esik).astype(int)
    DP = int(((t==1)&(y==1)).sum()); YP = int(((t==1)&(y==0)).sum())
    DN = int(((t==0)&(y==0)).sum()); YN = int(((t==0)&(y==1)).sum())
    duy = DP/(DP+YN) if DP+YN else 0
    kes = DP/(DP+YP) if DP+YP else 0
    return DP, YP, DN, YN, duy, kes

DP, YP, DN, YN, duy, kes = rapor(0.5)
print(f"{len(y)} örnek · gerçek pozitif oranı {y.mean():.1%}")
print(f"Taban (hepsine 'yok' demek): {1-y.mean():.3f}\n")
print("                Model: var   Model: yok")
print(f"  Gerçek: var   {DP:9}   {YN:10}")
print(f"  Gerçek: yok   {YP:9}   {DN:10}\n")
print(f"Doğruluk   {(DP+DN)/len(y):.3f}")
print(f"Duyarlılık {duy:.3f}  (gerçek vakaların bu kadarını yakaladı)")
print(f"Kesinlik   {kes:.3f}  ('var' dediklerinin bu kadarı gerçekten var)\n")
print("Eşik değişirse ne olur?")
for e in (0.3, 0.4, 0.5, 0.6, 0.7):
    _, yp, _, _, du, ke = rapor(e)
    print(f"  eşik {e:.1f}: duyarlılık {du:.3f}  kesinlik {ke:.3f}  yanlış alarm {yp}")
```

### Hangi sayı ne anlama gelir?

| Ölçüt | Ne söyler | Ne zaman önemli |
| --- | --- | --- |
| Doğruluk | Genel isabet oranı | Yalnız sınıflar dengeliyse |
| Duyarlılık | Gerçek vakaların kaçını yakaladı | Hastalık, arıza, bulaşıklık taramasında |
| Kesinlik | “Var” dediklerinin kaçı gerçekten var | Yanlış alarmın pahalı olduğu yerde |
| Yanlış alarm | Boşa giden inceleme sayısı | Her zaman |

Sayısal çıktı tahmin ediyorsanız doğruluk yerine ortalama mutlak hata (MAE) ve R² kullanın. Hatanın birimini yazın: “MAE 2,3” değil, “MAE 2,3 MPa”.

### Sonuç iyi mi?

İki şeyle karşılaştırın:

1. **Taban sonuç.** En sık sınıfı her zaman söylemek ne veriyor? Modeliniz bunu geçmiyorsa öğrenmemiş demektir.
2. **İnsan.** Bir uzman aynı veriye bakarak ne kadar isabet eder? Modeliniz ona yaklaşıyorsa başarılıdır.

### Eşik sizin kararınız

Model “hasta” demez, “%88 olasılıkla hasta” der. Bu olasılığı karara çeviren eşiği siz seçersiniz:

- Eşiği **düşürürseniz** daha çok vaka yakalarsınız, yanlış alarm artar.
- Eşiği **yükseltirseniz** yanlış alarm azalır, vaka kaçırırsınız.

Hangisinin daha pahalı olduğuna alanınız karar verir. Kanser taramasında kaçırılan vaka, bir öneri sisteminde yanlış alarm daha pahalıdır. Seçtiğiniz eşiği ve gerekçesini model kartına yazın.

### Sonuç kötüyse ne yaparsınız?

Bu sırayla deneyin, her denemeden sonra tekrar ölçün:

1. Veriye tekrar bakın. En çok hata yaptığı 10 örneği açın; genellikle orada yanlış etiket bulursunuz.
2. Daha çok tur eğitin (3 yerine 8).
3. Soruyu daraltın: üç sınıf yerine iki sınıf.
4. Daha çok örnek ekleyin; en etkili ama en yavaş yol.

Yine olmadıysa bu da bir sonuçtur. Neyin işe yaramadığını yazın.

## Adım 7: Model kartını yazın ve teslim edin

Model kartı, ilaç prospektüsü gibidir: ne için uygun, ne için değil, nerede yanılır.

### Teslim edeceğiniz üç şey

1. **Model dosyası** veya onu üreten not defteri
2. **Bir sayfalık model kartı** (aşağıdaki şablon)
3. **Yarım sayfalık dürüst değerlendirme:** nerede iyi, nerede kötü, neden

### Model kartı şablonu

Aşağıdaki metni kopyalayıp doldurun.

```markdown
# Model Kartı: [MODELİN ADI]

Geliştiren: [ad soyad, bölüm]  ·  Tarih: [GG.AA.YYYY]  ·  Sürüm: 1.0

## 1. Ne işe yarar?
[Şu girdiden] [şu çıktıyı] tahmin eder.
Kimin için: [hedef kullanıcı]
Ne için uygun DEĞİLDİR: [açıkça yazın; en çok okunan bölüm burada]

## 2. Neyle eğitildi?
Veri kaynağı    :
Örnek sayısı    :
Toplanma yeri   :
Etiketi üreten  :
Sınıf dağılımı  :
Etik kurul      : [onay var mı, numarası]

## 3. Nasıl kuruldu?
Başlangıç modeli:
Eğitim süresi   :
Rastgelelik tohumu: 42

## 4. Nasıl sınandı?
Bölme           : [hangi doğal gruba göre]
Test kümesi     : [n] örnek
Doğruluk        :        Taban:
Duyarlılık      :        Kesinlik:
Seçilen eşik    :        Gerekçe:

## 5. Nerede yanılır?
1.
2.
3.

## 6. Başka koşulda kullanmak isteyen ne yapmalı?
[Yeniden kalibrasyon için en az kaç örnek, hangi adımlar]

## 7. Lisans ve atif
```

**5. bölümü boş bırakmayın.** En çok hata yaptığı 10 örneğe bakıp üç somut durum yazın.

### Sonra ne olur?

Ödev burada biter. Modeli daha ileri götürmek isterseniz dört düzey var:

| Kim kullanacak? | Nasıl? | Ne gerekir? |
| --- | --- | --- |
| Yalnız siz | Dosya olarak, kodla çağırırsınız | Hiçbir şey |
| Ekibiniz | Küçük bir web arayüzü | Ücretsiz barındırma |
| Bilim dünyası | Model, kod ve kart yayımlanır, kalıcı numara (DOI) alır | Lisans ve model kartı |
| Kurum veya klinik | Sunucuda sürekli çalışan servis | Etik kurul, doğrulama, mevzuat |

Ödev için ilk düzey yeter. İki uyarı:

- **Gizlilik.** Kişisel veriyle eğitilmiş bir model, eğitim verisinden parçalar sızdırabilir. Paylaşmadan önce etik kurulunuza danışın.
- **Ticari değer.** Patente konu olabilecek bir çalışmaysa önce teknoloji transfer ofisine sorun. Yayımladıktan sonra geri dönüş yoktur.

## Sık yapılan sekiz hata

| Hata | Nasıl anlarsınız | Çözümü |
| --- | --- | --- |
| **Veri sızıntısı** | Sonuç inanılmaz iyi: %98, %99 | Bölmeyi doğal gruba göre yapın (Adım 3) |
| **Önce veri toplamaya çalışmak** | Üçüncü gün hâlâ Excel’desiniz | Elinizdeki 200 örnekle başlayın |
| **Dengesiz sınıfı görmemek** | Doğruluk yüksek, duyarlılık sıfıra yakın | Duyarlılık ve kesinliğe bakın (Adım 6) |
| **Teste defalarca bakmak** | Modeli test sonucuna göre değiştirdiniz | Doğrulama kümesiyle çalışın, teste bir kez bakın |
| **Aşırı öğrenme** | Eğitim hatası düşüyor, doğrulama hatası yükseliyor | Daha az tur eğitin, veri çoğaltma ekleyin |
| **Çok geniş soru** | Yirmi sınıf, her birinde 15 örnek | İki ya da üç sınıfa indirin |
| **Etiketi sorgulamamak** | Model hep aynı tür örnekte yanılıyor | O örnekleri açın; genellikle etiket yanlış |
| **GPU’yu açmayı unutmak** | Bir tur yarım saat sürüyor | Çalışma zamanı türünü GPU yapın (Adım 4) |

### Sık görülen hata mesajları

| Mesaj | Anlamı | Ne yapmalı |
| --- | --- | --- |
| `CUDA out of memory` | Bellek doldu | `YIGIN` değerini yarıya indirin, oturumu yeniden başlatın |
| `FileNotFoundError` | Dosya bulunamadı | Dosyayı sol panele yüklediniz mi, adı birebir aynı mı |
| `KeyError: 'etiket'` | Sütun adı tutmuyor | CSV başlığını kontrol edin; boşluk ve Türkçe karakter olmasın |
| `ModuleNotFoundError` | Paket kurulu değil | `!pip install paket_adi` yazıp çalıştırın |
| `NameError` | Bir üstteki kutuyu çalıştırmadınız | Kutuları baştan sırayla çalıştırın |
| `UnicodeDecodeError` | Türkçe karakter sorunu | CSV’yi UTF-8 olarak kaydedin |

## Takıldığınızda

Şu sırayla deneyin:

1. **Hata mesajının son satırını okuyun.** Uzun çıktının sonundaki tek satır genellikle sorunu söyler.
2. **O satırı bir yapay zekâ asistanına yapıştırın** ve ne yaptığınızı anlatın. Kod yazmayan birinin normal yolu budur.
3. **Oturumu yeniden başlatın** ve kutuları baştan çalıştırın. Bulut ortamında sorunların yarısı böyle çözülür.
4. **Bir arkadaşınıza sorun.** Aynı hatayı birkaç kişi birden alıyor olabilir.
5. **Eğitim grubuna yazın.** Hata mesajını, hangi yolda olduğunuzu ve veri boyutunuzu birlikte verin.

### Bitirme kontrol listesi

- [ ] Sorum tek cümlede yazılı ve etiketi kimin ürettiği belli
- [ ] Verimi doğal gruba göre böldüm, sızıntı denetimi temiz çıktı
- [ ] Modeli eğittim ve test kümesinde bir kez ölçtüm
- [ ] Taban sonucu hesapladım ve modelimle karşılaştırdım
- [ ] Eşiği seçtim ve gerekçesini yazdım
- [ ] En çok hata yaptığı 10 örneğe baktım
- [ ] Model kartını doldurdum, 5. bölümü boş bırakmadım
- [ ] Yarım sayfalık dürüst değerlendirmeyi yazdım

### Son bir söz

Bir makalede “%97 doğruluk” gördüğünüzde ilk sorunuz “veriyi nasıl bölmüşler?” olacaksa, ödev işe yaramış demektir.

---

## Sunum

*Yapay Zeka ve Modeller* — 1. gün sunumu: [PowerPoint](sunum/Yapay_Zeka_ve_Modeller.pptx) · [PDF](sunum/Yapay_Zeka_ve_Modeller.pdf)

*Yapay Zeka Eğitimi 2* — 2. gün sunumu: [PowerPoint](sunum/Yapay_Zeka_Egitimi_2.pptx) · [PDF](sunum/Yapay_Zeka_Egitimi_2.pdf)

### Konuk sunumları

Eğitim programındaki diğer sunumlar. Her sunumun hakları kendi yazarına aittir.

| Sunum | Yazar |
| --- | --- |
| [Yapay Zekâ Nedir](sunum/konuk-sunumlar/Yapay_Zeka_Nedir_Yilmaz_Kilicaslan.pptx) | Yılmaz Kılıçaslan |
| [Yapay Zekâ Mimarileri](sunum/konuk-sunumlar/Yapay_Zeka_Mimarileri_Almila_Altintas.pptx) | Almila Altıntaş |
| [RAG Masterclass](sunum/konuk-sunumlar/RAG_Masterclass_TR.pptx) | — |

## Bu depodaki yardımcı dosyalar

Yönergedeki kodları elle kopyalamak istemezseniz hazır dosyalar:

| Dosya | Ne işe yarar |
| --- | --- |
| [`soru-formu.md`](01-soru/soru-formu.md) | Sorunuzu yazacağınız form |
| [`kontrol.py`](00-kurulum/kontrol.py) | Ortamınız hazır mı, ekran kartı görünüyor mu |
| [`bol.py`](02-veri/bol.py) | Grup bazlı bölme ve sızıntı denetimi |
| [`olc.py`](05-sinama/olc.py) | Karmaşıklık matrisi, duyarlılık, kesinlik, eşik tablosu |
| [`goruntu.ipynb`](04-ince-ayar/goruntu.ipynb) | A yolu, hazır not defteri |
| [`metin.ipynb`](04-ince-ayar/metin.ipynb) | B yolu, hazır not defteri |
| [`tablo.ipynb`](04-ince-ayar/tablo.ipynb) | C yolu, hazır not defteri |
| [`model-karti-sablonu.md`](06-paylasma/model-karti-sablonu.md) | Doldurulacak model kartı |

Kullanım: `pip install -r requirements.txt`

## Lisans

Metin CC BY 4.0, kod MIT. Kaynak göstererek kullanabilir ve değiştirebilirsiniz.
