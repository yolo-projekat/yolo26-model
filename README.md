<div align="center">

# 🛠 YOLO26 Export Pipeline
### *Cross-Platform Kompilacija za Edge AI Sisteme*

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Ultralytics](https://img.shields.io/badge/AI-YOLO26-000000?style=for-the-badge&logo=yolo&logoColor=white)](https://ultralytics.com/)
[![ONNX](https://img.shields.io/badge/Windows-ONNX-005C84?style=for-the-badge&logo=onnx&logoColor=white)](https://onnx.ai/)
[![TensorFlow Lite](https://img.shields.io/badge/Android-TFLite-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://tensorflow.org/lite)
[![License: MIT](https://img.shields.io/badge/License-MIT-94a3b8?style=for-the-badge)](https://opensource.org/licenses/MIT)

---

<p align="center">
  <b>YOLO26 Export Pipeline</b> je specijalizovan alat za prevođenje PyTorch modela u formate optimizovane za mobilne i desktop uređaje. 
  <br>Dizajniran da zaobiđe limitacije Windows operativnog sistema pri kompilaciji <b>TFLite</b> i <b>ONNX</b> modela, omogućavajući maksimalne performanse na različitim hardverskim arhitekturama (NPU/GPU).
</p>

</div>

## 🚀 Arhitektura Skripti

Ovaj repozitorijum deli proces kompilacije u nezavisne module kako bi se sprečilo curenje memorije i konflikt zavisnosti (dependency deadlock).

### 📥 1. Inicijalizacija (`1_download_latest.py`)
* **Auto-Fetch:** Automatsko preuzimanje najnovijih `yolo26n.pt` težina.
* **Integrity Check:** Verifikacija preuzetog modela i probna inferencija.

### 🪟 2. Windows Target (`2_export_windows.py`)
* **ONNX DirectML:** Generisanje `yolo26n.onnx` fajla optimizovanog za Windows.
* **Graph Simplification:** Korišćenje `onnxslim` za čišćenje matematičkog grafa.
* **Dynamic Axes:** Dinamičko menjanje rezolucije ulaznog video strima bez ponovnog učitavanja u RAM.

### 📱 3. Android Target (`3_export_android.py`)
* **Google ML Kit Ready:** Kreiranje `yolo26n_float32.tflite` modela sa integrisanim metapodacima.
* **Tensor NPU Optimizacija:** Prilagođeno za izvršavanje na Google Tensor i Snapdragon čipovima.
* **Runtime Patching:** *Monkey-Patch* algoritam koji zaobilazi Windows AutoUpdate deadlock tražeći `ai-edge-litert` (Linux-only paket).

### 🧠 4. Trening Modela (`4_train_custom.py`)
* **Custom Dataset:** Automatizovana skripta za `transfer learning` nad sopstvenim podacima (`data.yaml`).
* **AMP & Caching:** Automatska mešovita preciznost i keširanje tenzora za maksimalnu brzinu na dostupnom hardveru.

---

## 🧠 O YOLO26 Arhitekturi (Model Context)

Za jezgro računarske vizije ovog projekta odabrana je **YOLO26n (Nano)** arhitektura. Izbor ovog specifičnog modela temelji se na tri inženjerska zahteva:

* **Single-Pass Ekstrakcija (You Only Look Once):** Za razliku od dvofaznih detektora, YOLO inferencija prolazi kroz matematički graf samo jednom. Ovo garantuje determinističko vreme izvršavanja i omogućava obradu P2P video strima u realnom vremenu (30+ FPS) na edge uređajima.
* **Edge-First Dizajn (Nano scale):** Sa samo ~2.4 miliona parametara, `yolo26n` je savršeno balansiran za mobilne NPU/GPU čipove, sprečavajući termalno zagušenje (thermal throttling) uređaja tokom kontinualnog rada.
* **NMS-Free (Non-Maximum Suppression):** Inovacija YOLO26 serije je potpuno uklanjanje NMS sloja. Model nativno izbacuje čiste, nepreklapajuće koordinate bounding box-ova. Ovo drastično pojednostavljuje klijentski kod, jer eliminiše potrebu za pisanjem sporih `O(N^2)` post-processing petlji u Kotlinu i C#.

## 🛠 Tehnološki Stack

| Komponenta | Tehnologija | Uloga |
| :--- | :--- | :--- |
| **Baza Modela** | PyTorch / YOLO26 | Osnovna arhitektura neuronske mreže bez NMS sloja |
| **Android Export** | TensorFlow 2.15.1 | Prevođenje ONNX grafa u TFLite format |
| **Windows Export** | ONNX Runtime | Izvršavanje modela uz hardversku akceleraciju |
| **Dependency Bridge** | TF-Keras 2.15.1 | Održavanje kompatibilnosti starog Keras API-ja |
| **Izolacija** | Python `venv` | Sprečavanje konflikta sistemskih biblioteka |

---

## 🔧 Rešavanje Problema (Engineering Notes)

> [!WARNING]
> Standardni `model.export(format="tflite")` komandni lanac izaziva fatalni pad na Windows operativnim sistemima usled nekompatibilnosti C++ backend-a i Protobuf biblioteke.

Ovaj repozitorijum primenjuje dva inženjerska rešenja:
1.  **Protobuf Bypass:** Ubrizgavanje `os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"` pre učitavanja modela kako bi se izbegao C++ konflikt u TensorFlow-u.
2.  **Middleware Interceptor:** Dinamičko prepisivanje `check_requirements` funkcije u RAM-u kako bi se ignorisali zahtevi za Linux specifičnim paketima tokom TFLite kompilacije.

---

## 🎨 Pokretanje

Klonaliranje repozitorijuma i kreiranje virtuelnog okruženja (strogo preporučeno Python 3.10):

```powershell
python -m venv venv
  Na Windows sistemu posle toga u powershell-u: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\activate
pip install -r requirements.txt

  Morate biti u venv enviroment-u da pokrenete ove skripte
python 1_download_latest.py
python 4_train_custom.py
python 2_export_windows.py
python 3_export_android.py

```
<div align="center">

Autor: Danilo Stoletović • Mentor: Dejan Batanjac

ETŠ „Nikola Tesla“ Niš • 2026

</div>