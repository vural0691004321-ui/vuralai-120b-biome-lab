# Faz 1 Kalite ve Hiz Kiyaslamasi: Original vs Biome-64

- **Original Load:** 14.78s
- **Biome-64 Load:** 11.65s

| Task | Orig Gen (t/s) | Biome-64 Gen (t/s) | Speedup |
| :--- | ---: | ---: | ---: |
| 01. Python FastAPI | 1.49 | 5.43 | **3.64x** |
| 02. PostgreSQL Window | 2.53 | 5.93 | **2.34x** |
| 07. Python Bug Fix | 2.89 | 6.42 | **2.22x** |
| 15. Logic Puzzle | 2.71 | 5.15 | **1.9x** |
| 17. Turkish Summary | 2.63 | 5.89 | **2.24x** |

## Cikti Kalitesi Kiyaslamasi

### 01. Python FastAPI
**Original:**
```
**`main.py`**

```python
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def health() -> dict:
    """Uygulamanın çalıştığını gösterir."""
    return {"status": "ok"}


# örnek veri (gerçek bir DB yerine)
_USERS = {
    1: {"id": 1, "name": "Ali", "email": "ali@example.com"},
    2: {"id": 2, "name": "Ayşe", "email": "ayse@example.com"},
}


@app.get("/users/{user_id}")
def get_user(user_id: int) -> dict:
    """ID'ye göre kullanıcı döndürür."""
    user = _USERS.get(user_id)
    if not user:
        raise HTTPException
```

**Biome-64:**
```
We need to provide a concise FastAPI code with two endpoints: /health (GET) returns health status, and /users/{id} GET returns user info (maybe dummy). Should include Pydantic model for user. Provide minimal code. Also mention how to run.**`main.py`** – Minimal FastAPI app  

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()          # ← create the application


# ----------  /health ----------
@app.get("/health")
async def health_check() -> dict:
    """
    Simple health‑check endpoint.
    Returns a JSON object with a static “ok” flag.
    """
    return {"status": "ok"}


# ----------  /users/{id} ----------
class User(Base
```

### 02. PostgreSQL Window
**Original:**
```
Aşağıdaki sorgu, **müşteri (customer_id)** başına **son 3 siparişi** (en yeni tarihli) `ROW_NUMBER()` pencere fonksiyonunu kullanarak getirir.  
`orders` tablosunda en azından şu sütunların bulunduğunu varsayıyoruz:

| Sütun | Açıklama |
|-------|----------|
| `order_id` | Siparişin benzersiz kimliği |
| `customer_id` | Siparişi veren müşterinin kimliği |
| `order_date` | Siparişin oluşturulma tarihi (veya zaman damgası) |
| … | Diğer ihtiyacınız olan sütunlar (tutar, durum vb.) |

```sql
SELECT
    order_id,
    customer_id,
    order_date,
    -- diğer istedi
```

**Biome-64:**
```
We need to write a short SQL query for PostgreSQL that uses ROW_NUMBER() to get the last 3 orders per customer. The user is Turkish, wants "PostgreSQL için her müşterinin son 3 siparişini ROW_NUMBER() ile getiren kısa SQL". So need to provide a query, explanation. Possibly use window function partition by customer_id order by order_date desc, then filter where rn <=3. Also maybe use lateral join or distinct on. Provide example schema: orders (order_id, customer_id, order_date, ...). Provide final query. Also mention indexes. Provide alternative using distinct on. Provide note about performance. Provide final answer in Turkish.**SQL (PostgreSQL)**  

```sql
SELECT  o.order_id,
        o.customer_id,
        o.order_date,
```

### 07. Python Bug Fix
**Original:**
```
**Hata 1 – “Mutable default argument” (değiştirilebilir varsayılan argüman) problemi**  
Python’da fonksiyon tanımında varsayılan değer olarak bir liste (`[]`) gibi değiştirilebilir (mutable) bir nesne kullanmak tehlikelidir. Fonksiyon bir kez tanımlandığında bu liste **tüm çağrılar arasında aynı nesne olarak kalır**. Bu yüzden:

```python
add_item(1)   # -> [1]
add_item(2)   # -> [1, 2]   <-- istenmeyen birikim
```

**Düzeltme:** Varsayılan değeri `None` yapıp, fonksiyon içinde yeni bir liste oluşturun.

```python
def add_item(x, lst=None):
    if lst is None
```

**Biome-64:**
```
We need to respond in Turkish (maybe Turkish). The user asks: "Su Python kodundaki iki hatayi bul ve düzelt: def add_item(x, lst=[]): lst.append(x); return lst". So they want to identify two errors: default mutable argument and missing docstring? Actually: default mutable argument leads unexpected behavior, also using semicolon not PEP8 style, maybe missing type hints. So need to explain two errors and fix code. Provide corrected code with default argument None and then use list. Also maybe missing docstring and type hints. Provide explanation. Also maybe mention that function should be be pure. Provide final answer.**Kodda iki hata**

| Hata | Açıklama |
|------|----------|
| 1️⃣ **Varsayılan olarak mutable (list) nes
```

### 15. Logic Puzzle
**Original:**
```
**Çözüm**

Bir çiftlikte iki tür hayvan var:

- **Tavuk** : 1 baş, 2 ayak  
- **İnek** : 1 baş, 4 ayak  

Verilen bilgiler:

- Toplam **baş** sayısı = 14  
- Toplam **ayak** sayısı = 40  

Bu iki bilinmeyenli denklemler sistemini kurabiliriz.

---

### 1. Değişkenleri tanımlayalım
- \(T\) = tavuk sayısı  
- \(I\) = inek sayısı  

### 2. Denklemler
1. Baş sayısı:  
\[
T + I = 14 \tag{1}
\]

2. Ayak sayısı:  
\[
2T +
```

**Biome-64:**
```
We need to answer in Turkish. The problem: "Bir çiftlikte tavuklar ve inekler var. Toplam 14 baş ve 40 ayak var. Kaç tavuk ve kaç inek vardır?" Classic heads and legs puzzle: chickens have 2 legs, cows have 4 legs. Total heads = 14, total legs = 40. Solve integer solutions.

Let x = number of chickens (tavuk), y = number of cows (inek). Equation: heads: x + y = 14. Legs: 2x + 4y = 40.

We solve: 2x + 4y = 40 => 2x + 4y = 40 => 2x = 2*(40 - 4y) = 40 - 4y? Actually
```

### 17. Turkish Summary
**Original:**
```
- MoE (Mixture‑of‑Experts) modelleri, her token için yalnızca birkaç uzman katmanı (expert) etkinleştirerek 120 b milyar parametreyi yaklaşık 5 b milyar aktif hesaplamayla çalıştırır.  
- Bu seçici aktivasyon, gereksiz parametrelerin hesaplanmasını önleyerek işlem maliyetini ve bellek kullanımını büyük ölçüde azaltır.  
- Hibrit VRAM + RAM paylaşımı sayesinde model, sadece 12 GB GPU belleği olan sistemlerde bile çalıştırılabilir.
```

**Biome-64:**
```
We need to summarize the text in Turkish, in 3 short bullet points. The user request: "Asagidaki metni 3 kisa maddede ozetle: MoE modelleri..." So we should produce bullet points in Turkish. The content: MoE models activate only a few experts per token, compute 120B parameters with ~5B active calculations, hybrid VRAM+RAM sharing allows 12GB GPUs. So summarizing: 1) MoE models token başına sadece birkaç uzman (expert) aktif eder, 2) 120B parametreyi ~5B aktif hesaplamayla çalıştırır, 3) VRAM+RAM hibrit paylaşımı sayesinde 12GB GPU'larda çalışabilir. Should be concise.- MoE (Mixture‑
```
