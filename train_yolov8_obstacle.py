"""
YOLOv8 obstacle detection training script (for COCO-based prototype).

Kullanım (lokalde veya Colab'da):
    pip install -r requirements.txt
    python train_yolov8_obstacle.py

Not:
- Varsayılan olarak Ultralytics'in hazır COCO benzeri küçük veri seti tanımlarını kullanır
  (ör: 'coco128.yaml'). Bu, hızlı prototip için idealdir.
- Tam COCO 2017 ile eğitim için Colab üzerinde daha büyük GPU ve ek veri hazırlığı gerekebilir.
"""

from ultralytics import YOLO


def train_obstacle_model(
    # Daha büyük bir model ve TAM COCO veri seti varsayılan yapıldı
    model_size: str = "yolov8l.pt",
    data_yaml: str = "coco.yaml",
    epochs: int = 50,
    imgsz: int = 640,
    batch: int = 16,
) -> None:
    """
    YOLOv8 modelini COCO tabanlı bir veri seti ile eğitir.

    Args:
        model_size: Başlangıç ağırlıkları (örn. 'yolov8n.pt', 'yolov8s.pt').
        data_yaml: Ultralytics veri tanım dosyası (örn. 'coco128.yaml', 'coco8.yaml').
        epochs: Eğitim epoch sayısı.
        imgsz: Giriş görüntü boyutu.
        batch: Batch size.
    """
    # Hazır bir COCO modelinden transfer öğrenme
    model = YOLO(model_size)

    # Eğitimi başlat
    model.train(
      data=data_yaml,
      epochs=epochs,
      imgsz=imgsz,
      batch=batch,
      project="runs_obstacle",
      name="yolov8_obstacle_coco",
      exist_ok=True,
    )


if __name__ == "__main__":
    # Varsayılanları kullanarak hızlı bir prototip eğitimi başlat
    train_obstacle_model()


