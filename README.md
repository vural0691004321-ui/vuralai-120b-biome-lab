---
language:
- tr
- en
license: other
license_name: polyform-noncommercial-1.0.0
license_link: LICENSE
library_name: gguf
pipeline_tag: text-generation
base_model: openai/gpt-oss-120b
base_model_relation: quantized
tags:
- gguf
- llama.cpp
- moe
- gpt-oss
- gpt-oss-120b
- openai
- mxfp4
- pruned
- expert-pruning
- experimental
- 12gb-vram
- low-vram
- rtx3060
- local-llm
- biome-hibernation
- vuralai
---

# gpt-oss-120b on 12 GB VRAM: experimental expert-pruned GGUF for llama.cpp | VuralAI

**English:** Experimental expert-pruned versions of gpt-oss-120b (Biome-48 and Biome-80, MXFP4 GGUF) that run on a 12 GB GPU with 32 GB RAM through llama.cpp. Free for noncommercial use only.

**Türkçe:** gpt-oss-120b'nin uzman sayısı azaltılmış, 12 GB VRAM ve 32 GB RAM ile çalışan deneysel sürümleri.

> **Hazır Model İndirme (Hugging Face):** [vural6634/gpt-oss-120b-biome-hibernation](https://huggingface.co/vural6634/gpt-oss-120b-biome-hibernation) (`gpt-oss-120b-biome48-MXFP4.gguf` `23.45 GB` & `gpt-oss-120b-biome80-MXFP4.gguf` `37.69 GB`)
>
> **⚡ Tek Tıkla Otomatik Kurulum (Ollama Gerektirmez):** `start_120b.bat` dosyasına çift tıklayın (veya `python setup_and_run_120b.py` çalıştırın). CUDA `llama-server` motorunu ve `Biome-48` modelini Hugging Face'ten otomatik indirip `http://127.0.0.1:8090` üzerinde başlatır.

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

### 20 Görevlik Gerçek Kıyaslama (Ortalama)
| Faz / Model | Boyut | Yükleme | Prompt (t/s) | Üretim (t/s) | Hızlanma | Not |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Faz 0: Original MXFP4** | `59.03 GB` | `15.16 s` | `4.02` | `2.51` | `1.00x` | Disk/pagefile taşması |
| **Faz 1.5 + 2: Biome-80 + 7.5G Cache** | `37.69 GB` | `12.18 s` | **`6.91`** | **`4.30`** | **`1.71x`** | 18/20 tam kalite; reasoning açıkken mantık hatası sıfırlandı |

### Bukalemun (`Biome-48`) & Arı Kovanı (`Top-3`) Atılımı
`23.45 GB` boyutundaki **`Biome-48`** modeli **12 GB VRAM + 32 GB RAM içine sıfır disk taşmasıyla** tamamen sığdığı için hız duvarını kırdı:

| Model / Yöntem | Boyut | FastAPI (t/s) | PostgreSQL (t/s) | Bug Fix (t/s) | Turkish Summary (t/s) |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **Original MXFP4** | `59.03 GB` | `2.02` | `2.91` | `2.82` | `1.55` |
| **Biome-80 + Top-3 (Arı Kovanı)** | `37.69 GB` | `4.10` | `6.61` | - | - |
| **Bukalemun Biome-48 (Sıfır Disk Taşması)** | **`23.45 GB`** | **`11.61`** (`5.75x`) | **`22.39`** (`7.69x`) | **`22.59`** (`8.01x`) | **`25.51`** (**`16.46x`**) |

> **Kalite Çözümü Notu:** 20 görevlik testte `15. Logic Puzzle` sorusunda görülen hata (`10 tavuk, 4 inek`), `--reasoning-budget 0` bayrağının düşünme kanalını kapatmasından kaynaklanıyordu. Reasoning açıkken `Biome-80` denklemi (`2(14 - i) + 4i = 40`) kusursuz çözdü.

---

## Yeniden Üretim ve Çalıştırma

### 1. Biome Modelini Üretme (`80` Genel / `48` Ultra-Hızlı Bukalemun)
```powershell
python biome_hibernate.py `
  --src C:\model_lab\gpt-oss-120b\gpt-oss-120b-MXFP4.gguf `
  --imatrix C:\model_lab\imatrix_120b_rich.gguf `
  --dst C:\model_lab\gpt-oss-120b\gpt-oss-120b-biome48-MXFP4.gguf `
  --keep-experts 48
```

### 2. Tek Tıkla Çalıştır (Windows `.bat`)
Çift tıklayarak `llama-server` ve tarayıcı Web UI'ı (`http://127.0.0.1:8090`) tek seferde açabilirsiniz:
- **[run_120b_biome48.bat](run_120b_biome48.bat)** — Ultra hızlı (`23.45 GB`, `22–25.5 t/s`, sıfır disk taşması)
- **[run_120b_biome80.bat](run_120b_biome80.bat)** — Yüksek muhakeme & kodlama (`37.69 GB`)

### 3. Manuel Çalıştırma Komutu (12 GB VRAM + 32 GB RAM)
```powershell
llama-server.exe `
  -m gpt-oss-120b-biome48-MXFP4.gguf `
  -ngl 37 -cmoe --moe-cache-fit `
  -b 1024 -ub 1024 -ctk q8_0 -ctv q8_0 `
  -fa on -c 4096 -t 8
```

---

## Lisans (Kişisel Kullanıma Açık, Ticariye Kapalı)

Bu proje, tüm kodlar, benchmark raporları ve türetilen model ağırlıkları **[PolyForm Noncommercial License 1.0.0](LICENSE)** kapsamında lisanslanmıştır:
- **İzin Verilen:** Kişisel kullanım, akademik araştırma, eğitim ve ticari olmayan açık paylaşım.
- **Yasaklanan:** Yazarın yazılı izni olmadan ticari kullanım, ücretli ürün/hizmete entegrasyon veya ticari barındırma.

The base model gpt-oss-120b stays under Apache 2.0: [NOTICE](NOTICE), [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). / Ana model gpt-oss-120b Apache 2.0 lisansında kalır.
