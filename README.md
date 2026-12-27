# VuralAI — 120B (`gpt-oss-120b`) Düşük Donanım Optimizasyon Laboratuvarı

Bu çalışma, **120B parametreli MoE (`gpt-oss-120b-MXFP4`, 59.03 GB)** modelini **RTX 3060 (12 GB VRAM) + 32 GB RAM + Ryzen 7 5700X** gibi mütevazı bir tüketici donanımında çalıştırmak için **doğadan, hayvanlar aleminden ve kuantum mekaniğinden** ilham alan özgün tekniklerin araştırma, deney ve benchmark kayıtlarını içerir.

> **GitHub & Hugging Face Kullanımı:**
> - **GitHub:** Python scriptleri, kalibrasyon verileri, benchmark raporları ve teknik dokümantasyon (`.gitignore` ile `.gguf` ağırlık dosyaları hariç tutulmuştur).
> - **Hugging Face:** Üretilen `gpt-oss-120b-biome80-MXFP4.gguf` (`37.69 GB`) model dosyası doğrudan bu model kartı ile paylaşılabilir.

---

## Temel Problem: 59 GB Model, 12 GB VRAM + 32 GB RAM'e Nasıl Sığar?

`gpt-oss-120b` toplamda ~120B parametre kaplasa da her token üretiminde yalnızca **~5.1B parametre (katman başına 128 expert'ten 4'ü)** aktiftir. Standart yaklaşımlar tüm modeli 1–2 bit'e sıkıştırıp zekayı öldürür ya da disk swap'a düşüp `1-2 t/s` hızda sürünür. Biz sorunu farklı bir bakış açısıyla çözdük:

---

## Doğa ve Kuantum Fenomenlerinden İlham Alan Çözümler

### 1. Yunus Beyni & Kış Uykusu — *Göreve Özel Expert Hibernasyonu (`Biome-80`)*
- **Doğadaki Fenomen:** Yunuslar ve göçmen kuşlar uzun yolculuklarda beyinlerinin yarısını uyutur (*Unihemispheric Slow-Wave Sleep*). Ayılar kış uykusunda metabolizmayı %75 kısar.
- **Modele Uyarlama:** `imatrix` aktivasyon profillemesi ile gördük ki 128 expert'in dağılımı keskin bir **Pareto (Power-Law)** eğrisi izliyor: kodlama ve Türkçe muhakemede **Top-80 expert (%62.5)** tüm aktivasyonların ortalama **%95.2'sini** karşılıyor; geri kalan expert'ler neredeyse ölü/soğuk kalıyor.
- **Farkımız:** Kalanları 1-2 bit'e ezmek yerine, aktif Top-80 expert'i **%100 orijinal MXFP4 hassasiyetinde** koruyup soğuk 48 expert'i hibernasyona aldık (`biome_hibernate.py`). Boyut **59.03 GB → 37.69 GB**'a indi.

### 2. Ahtapot Sinir Sistemi & Karınca Feromonu — *VRAM MoE Önbellek Optimizasyonu*
- **Doğadaki Fenomen:** Ahtapotun nöronlarının 2/3'ü merkezi beyinde değil **kollarındadır**; yerel uyaranlara anında tepki verir. Karıncalar ise sık kullanılan yollara **feromon** bırakır, kullanılmayan yollar buharlaşır.
- **Modele Uyarlama:**
  - `ubatch` boyutunu `4096 → 1024` ve KV cache'i `Q8_0` yaparak compute buffer'dan **~2.5 GB VRAM** kurtardık ve MoE expert önbelleğini (`--moe-cache-mib`) **4.9 GB → 7.55 GB**'a çıkardık.
  - **Önemli Negatif Bulgu (EAGLE-3):** 12 GB VRAM sınırında `eagle3-gpt-oss-120b-Q8_0.gguf` (0.79 GB) ile spekülatif çözümleme denendiğinde draft modelin VRAM'i MoE önbelleğinden çaldığı ve paralel token doğrulamanın cache miss oranını artırdığı görüldü (`1.92 t/s`, kabul oranı `109/344`). Bu nedenle düşük VRAM MoE sistemlerde **büyük VRAM MoE cache**, spekülatif draft modelden daha hızlıdır.

### 3. Kuantum Çok-Cisim Fiziği & Tünelleme *(Sonraki Fazlar)*
- **Kuantum MPO (Faz 3):** Aynı katmandaki expert matrislerini **1 Ortak Çekirdek + Düşük-Rank (SVD/MPO) Delta** şeklinde ayrıştırarak kalite kaybı olmadan ek sıkıştırma.
- **Kuantum Tünelleme (Faz 4):** Düşük entropili kolay tokenlarda orta katmanları dinamik olarak atlama (*Early-Exit*).

---

## Ölçülen Benchmark Sonuçları (RTX 3060 12 GB + 32 GB RAM)

| Faz / Model | Boyut | Yükleme | FastAPI (t/s) | PostgreSQL (t/s) | Bug Fix (t/s) | Ortalama | Not |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Faz 0: Original MXFP4** | `59.03 GB` | `14.78 s` | `1.49` | `2.53` | `2.89` | `2.45 t/s` | Disk/pagefile taşması |
| **Faz 1: Biome-64** | `30.57 GB` | `11.65 s` | `5.43` | `5.93` | `6.42` | `5.76 t/s` | Kanal sızıntısı & mantık kaybı |
| **Faz 1.5: Biome-80** | `37.69 GB` | `13.95 s` | `3.77` | `4.68` | `4.76` | **`4.59 t/s`** | Temiz format, kod & Türkçe tam kalite |
| **Faz 2: Biome-80 + 7.5G Cache** | `37.69 GB` | **`7.65 s`** | **`4.16`** | **`4.90`** | **`4.85`** | `4.22 t/s` | Kodlama görevlerinde **1.68x–2.79x** hızlanma |

---

## Yeniden Üretim ve Çalıştırma

### 1. Biome-80 Modelini Üretme
```powershell
python biome_hibernate.py `
  --src C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf `
  --imatrix C:\model_lab\imatrix_120b_rich.gguf `
  --dst C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome80-MXFP4.gguf `
  --keep-experts 80
```

### 2. En Verimli Çalıştırma Komutu (12 GB VRAM + 32 GB RAM)
```powershell
llama-server.exe `
  -m gpt-oss-120b-biome80-MXFP4.gguf `
  -ngl 37 -cmoe --moe-cache-fit `
  -b 1024 -ub 1024 -ctk q8_0 -ctv q8_0 `
  -fa on -c 4096 -t 8
```
