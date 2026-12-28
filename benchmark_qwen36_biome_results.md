# Qwen3.6-35B Biome-160 (100% VRAM) 20-Task Benchmark

- **VuralAI IQ3_XS (13.48 GB, Hybrid) Load:** `9.33s`
- **Biome-160 IQ3_XS (8.89 GB, 100% VRAM) Load:** `5.7s`
- **Biome-160 + Ari Kovani Top-6 (100% VRAM) Load:** `2.38s`

| # | Task | IQ3_XS Gen (t/s) | Biome-160 Gen (t/s) | Speedup | Biome-160+Top6 Gen (t/s) | Speedup |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 1 | 01. Python FastAPI | 51.06 | **84.90** | **1.66x** | **93.67** | **1.83x** |
| 2 | 02. PostgreSQL Window | 51.00 | **85.92** | **1.68x** | **93.66** | **1.84x** |
| 3 | 03. TypeScript Generic | 52.62 | **85.48** | **1.62x** | **93.43** | **1.78x** |
| 4 | 04. Rust Result | 51.93 | **85.48** | **1.65x** | **93.07** | **1.79x** |
| 5 | 05. C++ Move | 45.61 | **85.48** | **1.87x** | **93.02** | **2.04x** |
| 6 | 06. PowerShell Log | 44.12 | **85.29** | **1.93x** | **93.46** | **2.12x** |
| 7 | 07. Python Bug Fix | 48.08 | **85.37** | **1.78x** | **93.28** | **1.94x** |
| 8 | 08. Code Refactor | 50.58 | **85.42** | **1.69x** | **93.48** | **1.85x** |
| 9 | 09. Algorithm | 50.67 | **85.45** | **1.69x** | **93.47** | **1.84x** |
| 10 | 10. Regex | 52.05 | **85.31** | **1.64x** | **93.54** | **1.80x** |
| 11 | 11. Pytest Unit Test | 50.19 | **85.37** | **1.70x** | **93.33** | **1.86x** |
| 12 | 12. JSON Extraction | 51.96 | **83.29** | **1.60x** | **93.44** | **1.80x** |
| 13 | 13. System Design | 51.50 | **85.37** | **1.66x** | **93.30** | **1.81x** |
| 14 | 14. Security Review | 50.46 | **85.52** | **1.69x** | **93.05** | **1.84x** |
| 15 | 15. Logic Puzzle | 53.03 | **85.33** | **1.61x** | **93.36** | **1.76x** |
| 16 | 16. Probability | 52.59 | **85.17** | **1.62x** | **93.47** | **1.78x** |
| 17 | 17. Turkish Summary | 52.15 | **85.27** | **1.64x** | **92.66** | **1.78x** |
| 18 | 18. Tech Translation | 53.20 | **84.71** | **1.59x** | **93.48** | **1.76x** |
| 19 | 19. Edge Cases | 52.98 | **85.32** | **1.61x** | **93.27** | **1.76x** |
| 20 | 20. Docker Multi-Stage | 49.40 | **85.43** | **1.73x** | **93.34** | **1.89x** |
| **AVG** | **20-Task Average** | **50.76** | **85.24** | **1.68x** | **93.34** | **1.84x** |

**Prompt Average:** IQ3_XS=`134.49 t/s` | Biome-160=`352.52 t/s` | Biome-160+Top6=`406.41 t/s`


## Kalite Ornekleri (Ilk 5 + Mantik + Turkce)

### 01. Python FastAPI
**IQ3_XS:**
```
<think>
Here's a thinking process:

1.  **Understand User Request:**
   - **Framework:** FastAPI (Python)
   - **Endpoints:** 
     - `/health` (GET)
     - `/users/{id}` (GET)
   - **Requirement:** Keep it short/concise ("kisa tut")
   - **Language:** Turkish (user wrote in Turkish, but code/comments can be in English/Turkish as appropriate)

2.  
```

**Biome-160:**
```
<think>
Here's a thinking process:

1.  **Understand User Request:**
   - **Language/Framework:** Python FastAPI (Note: The typo "FastAPI" likely refers to FastAPI or FastAPI-like, but in Python ecosystem, it's actually "FastAPI" is a typo for "FastAPI" -> "FastAPI" is likely "FastAPI" -> Actually, it's "FastAPI" -> "FastAPI" -> "FastAPI" -> "FastA
```

**Biome-160 + Top-6:**
```
<think>

</think>

FastAPI (FastAPI) kullanarak `/health` ve `/users/{id}` GET endpointlerini yazmak için aşağıdaki kodu kullanabilirsiniz:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"us
```

### 02. PostgreSQL Window
**IQ3_XS:**
```
<think>

</think>

PostgreSQL'de `ROW_NUMBER()` fonksiyonu ile her müşterinin siparişlerini tarihe göre sıralayıp sadece son 3 tanesini seçmek için aşağıdaki sorgu kullanılabilir:

```sql
SELECT *
FROM (
    SELECT 
        customer_id,
        order_id,
        order_date,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DES
```

**Biome-160:**
```
<think>







Here is the short SQL query to get the last 3 orders for each customer using `ROW_NUMBER()`:

```sql
WITH RankedOrders AS (
  SELECT 
    customer_id,
    order_id,
    order_date,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) as rn
  FROM orders
)
SELECT customer_id, order_id, order_date
FROM RankedOrders
```

**Biome-160 + Top-6:**
```
<think>
Here's a thinking process:

1.  **Underuser Request:** The user wants a short SQL query for PostgreSQL that retrieves the last 3 orders for each customer using `ROW_NUMBER()`.

2.  **Key Requirements:**
   - Database: PostgreSQL
   - Function: `ROW_NUMBER()`
   - Goal: Get the last 3 orders per customer
   - Output: Short/concise SQL

3.  *
```

### 07. Python Bug Fix
**IQ3_XS:**
```
<think>
Here's a thinking process that leads to the suggested answer:

1.  **Analyze the Request:**
    *   **Input:** A Python code snippet: `def add_item(x, lst=[]): lst.append(x); return lst`.
    *   **Task:** Find two errors in the code and fix them.
    *   **Language:** Turkish.

2.  **Analyze the Code:**
    *   `def add_item(x, lst=[]):` -
```

**Biome-160:**
```
<think>
Here's a thinking process:

1.  **Analyze User Input:**
   - **Language:** Turkish
   - **Task:** Find and fix two errors in the Python code: `def add_item(x, lst=[]): lst.append(x); return lst`
   - **Code:** `def add_item(x, lst=[]): lst.append(x); return lst`

2.  **Identify Potential Errors:**
   - **Error 1: Mutable Default Argument** 
```

**Biome-160 + Top-6:**
```
<think>
Here's a thinking process:

1.  **Analyze User Input:**
   - **Language:** Turkish
   - **Task:** Find and fix two bugs in the Python code: `def add_item(x, lst=[]): lst.append(x); return lst`
   - **Code:** `def add_item(x, lst=[]): lst.append(x); return lst`

2.  **Identify Potential Bugs:**
   - **Bug 1: Mutable Default Argument**
     -
```

### 15. Logic Puzzle
**IQ3_XS:**
```
<think>

</think>

Bu problemi çözmek için bir denklem sistemi kurabiliriz.

Tavukların 2 bacağı, ineklerin ise 4 bacağı vardır.
Tavukların sayısı $t$, ineklerin sayısı $i$ olsun.

Verilen bilgiler:
1. **Baş sayısı:** Her hayvanın 1 başı vardır.
   $$t + i = 14$$
2. **Ayak sayısı:** Tavukların 2 ayağı, ineklerin 4 ayağı vardır.
   $$2t + 4i = 40$$

```

**Biome-160:**
```
<think>



Let's solve this problem step by step.

We are given:
- Total number of heads = 14
- Total number of legs = 40

Let:
- $ t $ = number of chickens (tavuklar)
- $ k $ = number of cows (inekler)

Each chicken has 1 head and 2 legs.
Each cow has 1 head and 4 legs.

So we can write two equations:

1. $ t + k = 14 $ (total heads)
2. $ 2t + 4k 
```

**Biome-160 + Top-6:**
```
<think>

"

<think>

</think>

Bu problemi çözmek için öncelikle tavukların ve ineklerin bacak sayılarını hatırlayalım:
*   Bir tavuğun **2** ayağı vardır.
*   Bir inek **4** ayağı vardır.

Verilenleri birer bilinmeyenle ifade edelim:
*   Tavuk sayısına **$t$**
*   İnek sayısına **$i$** diyelim.

Elimizde iki denklem var:

1.  **Baş sayısına göre:*
```

### 16. Probability
**IQ3_XS:**
```
<think>

</think>

Hilesiz iki zar atıldığında toplam 36 olası sonuç vardır ($6 \times 6$).

Toplamı 9 yapan kombinasyonlar şunlardır:
1. (3, 6)
2. (4, 5)
3. (5, 4)
4. (6, 3)

Yani, istenen durum sayısı **4**'tür.

Olasılık formülü:
$$ \frac{\text{İstenen Durum Sayısı}}{\text{Toplam Olası Durum Sayısı}} = \frac{4}{36} $$

Sadeleştirirsek:
$$ \frac{
```

**Biome-160:**
```
<think>

"

<think>
Here's a thinking process that leads to the solution:

1.  **Understand the Goal:** The user wants to find the probability that the sum of two fair dice is 9. The request asks for a short, step-by-step calculation ("Kisa adimlarla hesapla").

2.  **Analyze the Problem:**
    *   **Experiment:** Rolling two fair dice (hilesiz iki
```

**Biome-160 + Top-6:**
```
<think>

"

To find the probability that the sum of two fair dice is 9, we can follow these steps:

1.  **Total number of possible outcomes:**
    Each die has 6 sides. When rolling two dice, the total number of outcomes is:
    $$6 \times 6 = 36$$

2.  **Favorable outcomes (sum is 9):**
    Let's list the pairs $(d_1, d_2)$ where $d_1 + d_2 = 9$:

```

### 17. Turkish Summary
**IQ3_XS:**
```
<think>

</think>

Metnin özeti aşağıdaki 3 kısa maddede özetlenebilir:

*   **Verimli Hesaplama:** MoE mimarisi sayesinde 35B parametreli model, her token için yalnızca birkaç uzmanı aktif ederek yaklaşık 3B aktif parametre ile çalışır.
*   **İleri Optimizasyon:** İmatrix destekli 3-bit nicemleme ve hibrit VRAM+RAM paylaşımı teknikleri kullanılır.
```

**Biome-160:**
```
<think>

l

<think>

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l

l
```

**Biome-160 + Top-6:**
```
<think>

l

<think>

l

1. **Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Verim Ver
```
