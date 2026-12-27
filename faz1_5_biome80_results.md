# Faz 1.5 Biome-80 (37.69 GB) Sonuclari

- **Load:** 13.95s

| Task | Prompt (t/s) | Gen (t/s) |
| :--- | ---: | ---: |
| 01. Python FastAPI | 6.13 | 3.77 |
| 02. PostgreSQL Window | 7.42 | 4.68 |
| 07. Python Bug Fix | 7.08 | 4.76 |
| 15. Logic Puzzle | 8.27 | 4.31 |
| 17. Turkish Summary | 10.47 | 5.44 |

## Ciktilar

### 01. Python FastAPI
```
**FastAPI ile iki basit endpoint**

```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# 1️⃣ /health  →  servis hâlâ çalışıyor mu?
@app.get("/health")
def health_check() -> dict:
    """
    Basit bir sağlık kontrolü.
    """
    return {"status": "ok"}


# 2️⃣ /users/{id}  →  kullanıcı bilgisi (GET)
class User(BaseModel):
    id: int
    name: str
    email: str


# örnek veri (gerçek DB yerine)
_FAKE_DB = {
    1: {"id": 1, "name": "Ali Veli", "email": "ali@example.com"},
    2
```

### 02. PostgreSQL Window
```
**SQL (PostgreSQL)**  

```sql
SELECT  customer_id,
        order_id,
        order_date,
        amount
FROM (
        SELECT  o.customer_id,
                o.id          AS order_id,
                o.order_date,
                o.amount,
                ROW_NUMBER() OVER (PARTITION BY o.customer_id
                                   ORDER BY o.order_date DESC) AS rn
        FROM orders o
) sub
WHERE rn <= 3               -- son 3 sipariş
ORDER BY customer_id, rn;
```

### Açıklama
| Adım | Açıklama |
|------|----------|
| **1.** `ROW_NUMBER()` | Her müşteri (`customer_id`) için siparişleri tarihine göre (yeni → eski) sıralar ve satıra bir sıra numarası verir. |
| **
```

### 07. Python Bug Fix
```
**Hata 1 – Varsayılan (default) argüman olarak “mutable” (değiştirilebilir) bir nesne kullanılması**  
```python
def add_item(x, lst=[]):
    lst.append(x)
    return lst
```

Python’da fonksiyon tanımlarken varsayılan argümanlar **fonksiyon tanımlandığı anda** oluşturulur.  
`lst=[]` ifadesi bir **liste nesnesi** yaratır ve bu nesne tüm çağrılar arasında aynı kalır.  
Bu yüzden:

```python
add_item(1)          # → [1]
add_item(2)          # → [1, 2]   # önceki çağrıdaki liste hâlâ aynı nesne
```

gibi istenmeyen bir davranış ortaya çıkar
```

### 15. Logic Puzzle
```
**Cevap:** 10 tavuk, 4 inek  

**Açıklama:**

- Her tavuk bir ayak, her inek dört ayak taşır.  
- Toplam 14 baş ve 40 ayak olduğuna göre:

\[
\begin{cases}
\text{tavuk sayısı} = x \\
\text{inek sayısı} = y
\end{cases}
\]

\[
\begin{aligned}
x + y = 14 \quad\text{(baş)}\\
4y + x = 40 \quad\text{(ayak)}
\end{aligned}
\]

İkinci denklemi birinci denklemden yola çıkarak \(y = 14 - x\) şeklinde yazalım:

\[
4
```

### 17. Turkish Summary
```
- MoE (Mixture‑of‑Experts) modelleri, her token için yalnızca birkaç uzman katmanı seçerek 120 milyar parametreyi yaklaşık 5 milyar aktif hesaplamayla çalıştırır.  
- Bu sayede model, büyük bir parametre sayısına rağmen çok daha az işlem gücü ve bellek tüketir.  
- Hibrit VRAM + RAM paylaşımı sayesinde, 12 GB GPU’larda bile bu modeller sorunsuz çalıştırılabilir.
```
