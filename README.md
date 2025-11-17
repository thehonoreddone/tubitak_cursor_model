## YOLOv8 Engelleri Algılama Prototipi (COCO Tabanlı)

Bu proje, görme engelliler için geliştirilecek bir sistemin **ilk prototipi** olarak,
YOLOv8 ile engel/nesne algılama modeli eğitmek için hazırlanmıştır.

Artık varsayılan olarak:
- **büyük YOLOv8 modeli**: `yolov8l.pt`
- **tam COCO veri seti**: `coco.yaml`

ile eğitim yapacak şekilde ayarlanmıştır. Daha sonra **veri artırma** ve özel veri seti ile devam edilecek şekilde tasarlanmıştır.

---

### 1. Proje Dosyaları

- **`requirements.txt`**: Gerekli Python kütüphaneleri (YOLOv8 dahil).
- **`train_yolov8_obstacle.py`**: COCO tabanlı veri seti ile YOLOv8 eğitim scripti.

---

### 2. Lokal Kurulum (İstersen)

```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python train_yolov8_obstacle.py
```

Bu komutlar, **tam COCO veri seti (`coco.yaml`)** ve **büyük YOLOv8 modeli (`yolov8l.pt`)**
ile eğitimi başlatır. (İndirme boyutu ve eğitim süresi uzundur, güçlü GPU önerilir.)

---

### 3. Google Colab Üzerinde Kullanım

1. **Bu proje klasörünü zip yap** ve Colab'a yükle (veya GitHub’a koyup Colab’da klonla).
2. Colab hücrelerinde sırayla:

```bash
!pip install -r requirements.txt
```

3. Ardından eğitim scriptini çalıştır:

```bash
!python train_yolov8_obstacle.py
```

Bu, varsayılan olarak:
- **model**: `yolov8l.pt` (büyük model),
- **data**: `coco.yaml` (tam COCO veri seti),
ile eğitimi başlatır.

---

### 4. Notlar ve Gelişmiş Kullanım

- İstersen daha da büyük bir model (`yolov8x.pt`) veya daha hafif bir model (`yolov8s.pt`, `yolov8n.pt`) seçebilirsin.
- Kendi özel engel sınıflarını içeren bir `data.yaml` hazırlayıp, `train_yolov8_obstacle.py` içindeki
  `data_yaml` parametresini ona göre değiştirebilirsin.

Bu aşamaya geçtiğimizde, engel türlerine özel sınıflar (ör. kaldırım, araba, direk, bariyer vb.)
ve **engel/engel değil** mantığı ile model tasarımını birlikte ayrıntılandırabiliriz.

---

### 5. Sonraki Adımlar

- COCO üzerindeki performansı gördükten sonra:
  - Görme engelli senaryolarına özel bir veri seti tasarlamak,
  - Veri artırma (augmentation) stratejileri eklemek,
  - Gerçek zamanlı çalışacak hafif bir model (mobil için) türetmek
planlanabilir.


