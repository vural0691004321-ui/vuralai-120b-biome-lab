# Bukalemun Biome-48 (23.45 GB) Sonuclari

- **Load:** 24.3s

| Task | Prompt (t/s) | Gen (t/s) |
| :--- | ---: | ---: |
| 01. Python FastAPI | 8.56 | 11.61 |
| 02. PostgreSQL Window | 48.5 | 22.39 |
| 07. Python Bug Fix | 52.6 | 22.59 |
| 17. Turkish Summary | 71.38 | 25.51 |

## Ciktilar

### 01. Python FastAPI
```
**FastAPI ile iki basit endpoint**

```python
# main.py
from fastapi import FastAPI, Depends, HTTPException, status

app = FastAPI()

@app.get("/health")
async def health():
    """Uygulamanın sağlıklı çalıştığını döner."""
    return {"status": "ok"}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    """Verilen id'ye sahip kullanıcıyı döner."""
    # Örnek veri
    users = {1: {"id": 1, "name": "Ali"}, 2: {"id": 2, "name": "Veli"}}
    if user_id not in users:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
    return users[user_id]
```

### 02. PostgreSQL Window
```
**SQL (PostgreSQL)**  

```sql
SELECT  customer_id,
        order_id,
        order_date,
        rn
FROM (
    SELECT  c.id          AS customer_id,
            o.id          AS order_id,
            o.order_date  AS order_date,
            ROW_NUMBER() OVER (PARTITION BY c.id
                               ORDER BY o.order_date DESC) AS rn
    FROM    customers c
    JOIN    orders    o ON o.customer_id = c.id
) sub
WHERE rn <= 3          -- son 3 sipariş
ORDER BY customer_id, rn;
```
```

### 07. Python Bug Fix
```
**Hata 1 – Varsayılan (Mutable) Varsayılan Değer (`lst=[]`)**  
`def add_item(x, lst=[]):` satırında fonksiyonun varsayılan argümanı olarak **listeyi** (`[]`) tanımlamışız. Python’da fonksiyon tanımları **mutable** (değiştirilebilir) bir nesne (list, dict vb.) varsayılan argüman olarak verildiğinde iki kez çalıştırıldığında aynı “default” değerini paylaşırlar. Bu, **“mutable default argument”** hatasıdır.  

*Ne olur?*  
```python
>>> add_item(1)          # birinci çağrı
[1]
>>> add_item(2)          # ikinci çağrı ( aynı default listeyi kullanır )
[2
```

### 17. Turkish Summary
```
- MoE (Mixture of Experts) modelleri, her token için yalnızca birkaç uzman (expert) seçerek 120 B parametreyi sadece ~5 B aktif hesaplamayla çalıştırır.  
- Uzmanların bu şekilde seçilmesi, hesaplama maliyetini büyük ölçüde azaltır; böylece modelin tam parametre seti yerine sadece aktif olan kısmı işlenir.  
- Hibrit VRAM+RAM paylaşımı sayesinde, model 12 GB GPU belleğine sığar; bu da büyük modellerin daha düşük bellekli donanımlarda çalışabilmesini sağlar.
```
