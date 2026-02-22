import torch
import os
from ultralytics import YOLO

def train_custom_model():
    print("Inicijalizacija YOLO26 Trening Pipeline-a...\n")

    # 1. Provera hardverske akceleracije (CUDA GPU vs CPU)
    device = 0 if torch.cuda.is_available() else "cpu"
    print(f"[INFO] Hardver za trening: {str(device).upper()}")

    # 2. Provera postojanja dataset konfiguracije
    dataset_yaml = "data.yaml"
    if not os.path.exists(dataset_yaml):
        print(f"[ERROR] Fajl '{dataset_yaml}' nije pronađen u trenutnom direktorijumu.")
        return

    # 3. Učitavanje pre-treniranog nano modela (Transfer Learning osnova)
    model = YOLO("yolo26n.pt")

    print(f"[INFO] Pokretanje treninga nad datasetom: {dataset_yaml}...\n")

    # 4. Pokretanje optimizovanog treninga
    results = model.train(
        data=dataset_yaml,
        epochs=100,             # Minimum iteracija za stabilizaciju loss funkcije
        imgsz=640,              # Ulazna rezolucija (mora se poklapati sa export skriptama)
        batch=16,               # Broj slika po iteraciji u RAM-u
        device=device,
        workers=4,              # Broj CPU thread-ova za učitavanje slika sa diska
        amp=True,               # Automatic Mixed Precision (FP16)
        project="YOLO_Projekat",# Root direktorijum za rezultate
        name="custom_yolo26",   # Pod-direktorijum za ovu trening sesiju
        exist_ok=True           # Overwrite ukoliko sesija sa ovim imenom već postoji
    )

    print("\n[SUCCESS] Trening je uspešno završen.")
    print("Nove težine su sačuvane na: YOLO_Projekat/custom_yolo26/weights/best.pt")

if __name__ == "__main__":
    train_custom_model()