# 20-Task Real Benchmark: gpt-oss-120b Biome-48 (23.45 GB, Zero Disk Paging)

- **Load Time:** `12.71s`

| # | Task | Prompt (t/s) | Gen (t/s) |
| :--- | :--- | ---: | ---: |
| 1 | 01. Python FastAPI | 11.64 | **6.46** |
| 2 | 02. PostgreSQL Window | 6.02 | **8.23** |
| 3 | 03. TypeScript Generic | 12.92 | **8.68** |
| 4 | 04. Rust Result | 15.26 | **8.74** |
| 5 | 05. C++ Move | 13.03 | **10.26** |
| 6 | 06. PowerShell Log | 13.44 | **7.42** |
| 7 | 07. Python Bug Fix | 13.11 | **9.16** |
| 8 | 08. Code Refactor | 14.01 | **11.94** |
| 9 | 09. Algorithm | 13.7 | **10.69** |
| 10 | 10. Regex | 14.27 | **6.56** |
| 11 | 11. Pytest Unit Test | 13.21 | **4.47** |
| 12 | 12. JSON Extraction | 14.86 | **5.77** |
| 13 | 13. System Design | 14.3 | **9.18** |
| 14 | 14. Security Review | 15.39 | **9.53** |
| 15 | 15. Logic Puzzle | 15.29 | **7.77** |
| 16 | 16. Probability | 14.44 | **9.04** |
| 17 | 17. Turkish Summary | 23.04 | **10.31** |
| 18 | 18. Tech Translation | 12.86 | **11.71** |
| 19 | 19. Edge Cases | 13.35 | **8.99** |
| 20 | 20. Docker Multi-Stage | 12.16 | **9.65** |
| **AVG** | **20-Task Average** | **13.82** | **8.73** |

## 20 Gorev Cikti Kalitesi

### 01. Python FastAPI (`6.46 t/s`)
```
**FastAPI ile iki basit endpoint**

```python
# app.py
from fastapi import FastAPI, Depends, HTTPException, status

app = FastAPI()

@app.get("/health")
async def health():
    """Uygulamanın çalıştığını gösterir."""
    return {"status": "ok"}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    """Verilen ID'ye sahip kullanıcıyı döndürür."""
    # demo amaçlı sabit veri
    users = {
        1: {"id": 1, "name": "Alice"},
        2: {"id": 2, "name": "Bob"},
    }
    if user_id not in users:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                             detail="User not found")
    return users[user_id]
```

**Çalıştırma**

```bash
uvicorn run app
```

### 02. PostgreSQL Window (`8.23 t/s`)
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
WHERE rn <= 3;          -- her müşterinin son 3 siparisi
```
```

### 03. TypeScript Generic (`8.68 t/s`)
```
**Türkçe Açıklama**  
Aşağıdaki kod, **generic** bir `debounce` fonksiyonu tanımlar.  
- `fn` bir **callback** (herhangi bir tipte olabilir) ve `delayMs` ise gecikme süresi.  
- `fn` **any** tipinde olduğu için tip güvenliği sağlamak amacıyla `T extends Function` gibi bir tip tanımlanır.  
- `debounce` içinde `fn` **`this`** üzerinden çağrılır; `this` bir `this` bağlamı (örneğin `obj.someMethod`) ise `this` otomatik olarak `fn`’ye aktarılır.  
- `debounce` bir **Promise** döndürür; böylece **async** bir ortamda da kullanılabilir.  

```ts
/**
 * Generic debounce function.
 *
 * @param fn      - The function to
```

### 04. Rust Result (`8.74 t/s`)
```
**Rust ile satır sayısını döndüren kısa bir fonksiyon**

Aşağıdaki kod, bir dosyayı okuyup satır sayısını `Result<usize, std::io::Error>` tipinde dönen tek satırlık (kısa) bir fonksiyon tanımlar.  
`std::fs::File` yerine `std::io::BufReader` ve `std::io::Lines` kullanarak satırları sayarız; dosya okuma hataları `Result::Err` olarak geri döner.

```rust
use std::fs::File;
use std::io::{BufReader, Lines};

/// Dosyanın satır sayısını döndürür.
/// Hata oluşursa `std::io::Error` tipinde bir `Result::Err` döner.
fn line_count(path: &str) -> Result<usize, std::io::Error> {
    // Dosyayı oku
```

### 05. C++ Move (`10.26 t/s`)
```
**C++17**  
`std::vector` kullanarak iki sıralı diziyi (kopyalama yapmadan) birleştiren kısa bir fonksiyon.  
Aşağıdaki örnek, **merge** (merge sort’taki birleştirme adımı) mantığını uygular;  
- Girdi dizileri zaten artan sırada (`std::vector<int>` tipinde)  
- Sonuç dizisi, iki girdi dizisinin elemanlarını **iterator** üzerinden **push_back** yerine **insert** (vektörün sonuna ekleme) ile birleştirir.  
- Kopyalama yapılmaz; çünkü iterator’lar zaten mevcut elemanları gösterir ve `result` içine sadece referans (pointer) eklenir.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>   // gerekirse std::merge da kullanılabilir

// iki sıralı
```

### 06. PowerShell Log (`7.42 t/s`)
```
**PowerShell tek satır komutu**

```powershell
Get-File -Path "log.txt" | Where-String "ERROR" | Select-Top 10 -Reverse
```
```

### 07. Python Bug Fix (`9.16 t/s`)
```
**Hata 1 – Varsayılan (Varsayılan) Değişkenin Kullanımı (Mutable Default Argument)**  
`lst=[]` gibi bir varsayılan (varsayılan) argüman tanımlamak **mutable** (list gibi) bir nesne olduğunda **tehlikeli** bir davranışa yol açar.  
Python, aynı fonksiyonu birden fazla kez çağırdığınızda varsayılan listenin **her çağrıda aynı** kalacağını varsayar. Bu da “bir önceki çağrıda” oluşturulan listenin yeni çağrılarda **yanlışlıkla** aynı kalmasına neden olur.  

```python
def add_item(x, lst=[]):          # ← mutable varsayılan argüman
    lst.append(x)
    return lst

print(add_item(1))   # [1]
print(add_item(2))   # [2
```

### 08. Code Refactor (`11.94 t/s`)
```
**İstenen İşlev:**  
“`ic ice 3 if blogu`” (yani “if‑else” bloklarını bir satırda (veya “early‑return” yani koşuldan hemen sonra döndürme) kullanan bir doğrulama fonksiyonunu, **temiz, okunabilir** ve **early‑return** (yani koşul sağlandığında hemen `True`/`False` döndüren) mantığıyla **Python** koduna çevirmek**.

---

## 1. Problemin Açıklaması

Bir kullanıcı adı, e‑posta adresi, şifre gibi alanların **doğrulanması** gerekir.  
Koşullar **“if‑else”** yerine **“early‑return”** (yani koşul sağlandığında hemen sonuç döndürme) ile yazılırsa:

* Koşul sağlanmazsa bir sonraki adıma
```

### 09. Algorithm (`10.69 t/s`)
```
**Python’da O(log n) zaman karmaşıklığıyla, sıralı (artı‑azalan) bir dizi içinde hedef (value) değerinin **ilk** indeksini (yani “ilk kez” göründüğü indeksi) bulmak için “binary search” (ikili arama) algoritmasını şöyle yazabiliriz:**

---

## 1. Problem Tanımı
- **Dizi**: `arr` → artan ya da azalan, içinde aynı elemandan birden fazla (tekrarlayan) bulunabilir.  
- **Hedef**: `target` → dizideki `target` değerinin **ilk** (yani bir kez göründüğü) indeksini bulmak.  
- **Koşul**: Dizi sıralı olduğu için O(log n) (binary search) zamanında çalışmalı.

> **Not:** “ilk indeks” dem
```

### 10. Regex (`6.56 t/s`)
```
**Regex**

```regex
(?:\+90\s?5\d{2}\s?\d{4}|05\d{2}\s?\d{4})
```

**Açıklama**

| Bölüm | Açıklama |
|--------|----------|
| `(?:`          | **Grup (non‑capturing)** – eşleşmenin iki farklı biçimden birini yakalamasını sağlar. |
| `\+90`         | Türkiye’nin uluslararası kodu **+90**. Başında `+` karakteri olduğu için `\+` ile kaçırılır. |
| `\s?`          | `+90` ve numara arasındaki **opsiyonel boşluk**. (örnek: `+90 5`). |
| `5\d{2}`       | **5** ile başlayan ve ardından **2 basamak** gelen (örnek: `5**
```

### 11. Pytest Unit Test (`4.47 t/s`)
```
**Python – `divide(a, b)` fonksiyonu için normal ve `ZeroDivisionError` durumlarını kapsayan bir pytest test dosyası örneği**

Aşağıda `divide` fonksiyonunu (örnek olarak) ve ona ait testleri içeren bir `test_divide.py` dosyası bulacaksınız.  
Testler **`pytest`** ile çalıştırılacak ve iki senaryoyu kontrol edecek:

1. **Normal durum** – `b` sıfır (0) olmadığında doğru sonucu döndürür.  
2. **ZeroDivisionError** – `b` sıfır (0) olduğunda `ZeroDivisionError` fırlatır.

---

## 1. `divide` Fonksiyonunun Tanımı

```python
# src/divide.py
def divide(a: int, b: int) -> float:
    """
    a sayısını b
```

### 12. JSON Extraction (`5.77 t/s`)
```
```json
{
  "ad": "Ahmet Yilmaz",
  "sehir": "Ankara",
  "yas": 34
}
```
```

### 13. System Design (`9.18 t/s`)
```
**Redis‑tabanlı Token Bucket Rate Limiter’ın temel mimarisi**  

1. **Token Bucket’ı Redis’e “key‑bucket” olarak kaydet**  
   * Her bir API‑client (veya IP) için bir `bucket:{id}` anahtarı oluşturulur.  
   * Bucket içinde iki alan tutulur:  
     - `tokens` → kalan token sayısı ( (‑en son anlık) kapasite)  
     - `refill_ts` → son doldurma zaman damgası ( (‑en son doldurulma anı) )  

2. **Her istek için “token çek” ve Lua scripti çalıştır**  
   * İstek geldiğinde, Redis’e bir Lua scripti (`consume.lua`) gönderilir.  
   * Script içinde:  
     ```lua
     local bucket = redis.call('GET', KEYS
```

### 14. Security Review (`9.53 t/s`)
```
**Güvenlik Açığı Açıklaması**

Soru’da verilen SQL sorgusu  

```python
f'SELECT * FROM users WHERE name={u}'
```  

şeklinde bir **f‑string (formatlı string)** içinde yazılmış. Bu yaklaşım iki açıdan **SQL enjeksiyon (SQL injection)** riskine yol açar:

| **Neden** | **Nasıl Çıkar** |
|---|---|
| **Değişken doğrudan sorguya ekleniyor** | `u` değişkeni (örneğin “Alice”; “Bob; DROP TABLE users; –”) doğrudan sorguya gömülür. Bu değer içinde karakterler (‘`’, `;`, `--` vb.) varsa, sorgu beklenmedik bir şekilde bölünür ve veri tabanına zarar verir. |
| **Parametre bağlaması (prepared statements)
```

### 15. Logic Puzzle (`7.77 t/s`)
```
**Cevap:** 14 tavuk ve 5 inek.
```

### 16. Probability (`9.04 t/s`)
```
**Cevap:**  
İki zar atıldığında toplamın 9 gelme olasılığı **\( \frac{36}{144} \) = \(\ \frac{1}{4} \) \) (yani %25)’dir.  

**Kısa adımlar:**  

1. **Her iki zar için olası sonuçları say:** 1‑6 arası 6 değer, ikisi için 6×6 = 9 784 kombinasyon.  
2. **Toplam 9 olan kombinasyonları bul:** 6 + 5 = 9 → 6 olasılık, 6 + 4 = 9 → 4 olasılık, 6 + 3 = 9 → 3 olasılık, 6 + 2 = 9 → 2 olasılık, 6 + 1 = 9 → 1 olasılık
```

### 17. Turkish Summary (`10.31 t/s`)
```
- MoE (Mixture of Experts) modelleri, her token için yalnızca birkaç uzman (expert) seçerek 35 B parametreyi sadece ~3 B aktif hesaplamayla çalıştırır.  
- 3‑bit nicemleme (İ‑matrix destekli) ve hibrit VRAM+RAM paylaşımı, 12 GB GPU belleğinde yüksek hız ve doğruluk sağlar.  
- Bu sayede büyük modeller, düşük bellek ve işlem maliyetiyle verimli bir şekilde kullanılabilir.
```

### 18. Tech Translation (`11.71 t/s`)
```
**Türkçe çevirisi (temiz ve anlaşılır):**  

“Quantization, ağırlıkları daha düşük bit genişliğinde temsil ederek bellek bant genişliği üzerindeki baskıyı azaltır; aynı zamanda kritik dikkat başlarını korur.”
```

### 19. Edge Cases (`8.99 t/s`)
```
**Edge‑Case 1 – “Sıfır‑Stok” (Stokta Yok) Ürünler**  
- **Koşul:** Sepete eklenen ürünün stoğu **0** (veya “out‑of‑stock”) olduğunda.  
- **Neden:** Stok kontrolü yapılmazsa sipariş **tamamlanamaz**, toplam tutar **yanlış** hesaplanır (örneğin “0‑adet” bile “0.00” tutar verir).  
- **Nasıl Test Edilir:**  
  ```js
  // ürün stoğu 0
  cart.addItem({ id: 1, price: 10, qty: 0, stock: 0 });
  // beklenen: total = 0, error = “Stok yok”
  ```  
- **Öneri:** `if (item.stock < item.qty) throw new
```

### 20. Docker Multi-Stage (`9.65 t/s`)
```
**FastAPI** uygulamanızı birden fazla aşamada (build, runtime ve test gibi) çalıştırmak için **Dockerfile**’ı çok katmanlı (multi‑stage) bir yapı ile hazırlayabiliriz.  
Aşağıdaki örnek, **Dockerfile**’ı **3 aşamaya** bölüyor:

| Aşama | Açıklama |
|-------|----------|
| **build** | FastAPI kodunu ve bağımlılıkları (Python, `uvicorn`) derler, imajın sadece **runtime** aşamasında kullanılacak dosyaları (`/app` klasörü) oluşturur. |
| **runtime** | Derlenmiş uygulamayı **uvicorn** ile çalıştırır, sadece **build** aşamasında oluşturulan `app` klasörünü alır. |
| **test** | `curl` ya da `httpie` gibi basit
```
