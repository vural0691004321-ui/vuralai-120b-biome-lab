# Ari Kovani (Top-3) ve Kalite Cozumu Sonuclari

## Exp A: Ari Kovani (Top-3 Experts)

### 01. Python FastAPI (`4.1 t/s`)
```
**FastAPI ile iki basit endpoint**

```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# 1️⃣ /health -------------------------------------------------
@app.get("/health", tags=["Health"])
async def health_check() -> dict:
    """
    Servisin çalıştığını gösteren basit bir health endpoint'i.
    """
    return {"status": "ok"}


# 2️⃣ /users/{id} -------------------------------------------------
class User(BaseModel):
    id: int
    name: str
    email: str


# örnek veri (gerçek bir DB yerine)
_FAKE_DB = {
    1: {"id": 1, "name": "Ali Veli", "email": "ali@example.com"},
    2: {"id": 2, "name": "Ayşe Yılmaz", "email": "ayse@example
```

### 02. PostgreSQL Window (`6.61 t/s`)
```
**SQL (PostgreSQL)**  

```sql
SELECT *
FROM (
        SELECT  m.customer_id,
                o.order_id,
                o.order_date,
                o.total_amount,
                ROW_NUMBER() OVER (PARTITION BY m.customer_id
                                   ORDER BY o.order_date DESC) AS rn
        FROM    customers m
        JOIN    orders    o ON o.customer_id = m.customer_id
     ) sub
WHERE sub.rn <= 3          -- son 3 sipariş
ORDER BY sub.customer_id,
         sub.rn;           -- istenirse rn = 1,2,3 sırasına göre
```

### Açıklama
| Adım | Açıklama |
|------|----------|
| **1.** `ROW_NUMBER()` | Her müşteri (`customer_id`) için siparişleri **en yeni tarihine göre (DESC)** sıralar ve satıra bir sıra numarası
```

### 15. Logic Puzzle (`5.7 t/s`)
```
**Cevap:** 10 tavuk, 4 inek  

**Açıklama:**  

- Toplam 14 baş var → tavuk + inek = 14  
- Toplam 40 ayak var → 2·tavuk + 4·inek = 40  

Bu iki denklemi aynı anda sağlayan değerler:

\[
\begin{cases}
2t + 4i = 40 \\
t + i = 14
\end{cases}
\]

İkinci denklemi birinciye ekleyerek:

\[
2t + 4i = 40 \\
t + i = 14 \;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\;\
```

### 20. Docker Multi-Stage (`5.81 t/s`)
```
**FastAPI – Docker Multi‑Stage “mini‑template”**  
Aşağıdaki dosya, **geliştirme** ve **production** ortamları için ayrı katmanlar (stage) kullanan, **küçük boyutlu** bir Dockerfile örneğidir.  
Her iki aşama da aynı `Dockerfile` içinde tanımlanır, böylece tek bir dosyayla hem geliştirme imajını hem de production imajını (en az katmanla) oluşturabilirsiniz.

---

## 📁 Dosya Yapısı

```
/app
│   main.py          # FastAPI uygulaması
│   requirements.txt # bağımlılıklar
│   Dockerfile       # multi‑stage Dockerfile (aşağıda)
│   .dockerignore    # gereksiz dosyaları dışarıda tutar
```

### `requirements.txt` (örnek)

```text
```

## Exp B: Biome-80 Top-4 (Reasoning Acik)

### 15. Logic Puzzle (`3.84 t/s`)
```
**Çözüm:**

1. **Değişkenleri tanımlayalım**  
   - \(t\) = tavuk sayısı  
   - \(i\) = inek sayısı  

2. **Verilen denklemler**  
   - Toplam baş sayısı: \(t + i = 14\)  
   - Toplam ayak sayısı: \(2t + 4i = 40\)

3. **Denklemleri çözelim**  

   İlk denklemi (baş sayısı) kullanarak:  
   \[
   t = 14 - i
   \]

   İkinci denklemi (ayak sayısı) \(t\) yerine koyarak:  
   \[
   2(14 - i) + 4i = 40
   \]
   \[
   28 - 2i + 4i = 40
   \]
   \[
   2
```

### 20. Docker Multi-Stage (`4.18 t/s`)
```
## FastAPI + Docker – Küçük Boyutlu **Multi‑Stage** Dockerfile Örneği  

Aşağıdaki örnek, **tek bir Dockerfile** içinde iki ayrı aşama (builder + runtime) tanımlayarak, sadece çalıştırma zamanında ihtiyaç duyulan dosyaları içeren en ufak imajı üretir.  

---

### 1️⃣ Proje Yapısı

```
fastapi-app/
├─ app/
│   ├─ main.py          #
```
