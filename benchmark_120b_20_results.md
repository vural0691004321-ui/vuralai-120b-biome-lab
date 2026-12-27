# 20-Task Real Benchmark: Original 120B MXFP4 vs Biome-80 + 7.5G Cache

- **Original MXFP4 (59.03 GB) Load Time:** `15.16s`
- **Biome-80 + 7.5G Cache (37.69 GB) Load Time:** `12.18s`

| # | Task | Orig Prompt (t/s) | New Prompt (t/s) | Prompt Speedup | Orig Gen (t/s) | New Gen (t/s) | Gen Speedup |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 01. Python FastAPI | 3.84 | 3.61 | **0.94x** | 2.02 | 2.33 | **1.15x** |
| 2 | 02. PostgreSQL Window | 4.52 | 7.3 | **1.62x** | 2.91 | 4.82 | **1.66x** |
| 3 | 03. TypeScript Generic | 2.65 | 6.64 | **2.51x** | 2.31 | 5.77 | **2.5x** |
| 4 | 04. Rust Result | 4.56 | 7.29 | **1.6x** | 2.58 | 4.41 | **1.71x** |
| 5 | 05. C++ Move | 4.45 | 7.08 | **1.59x** | 1.93 | 5.56 | **2.88x** |
| 6 | 06. PowerShell Log | 1.8 | 7.02 | **3.9x** | 2.54 | 3.63 | **1.43x** |
| 7 | 07. Python Bug Fix | 2.86 | 6.9 | **2.41x** | 2.82 | 4.57 | **1.62x** |
| 8 | 08. Code Refactor | 2.67 | 7.22 | **2.7x** | 2.63 | 3.83 | **1.46x** |
| 9 | 09. Algorithm | 4.46 | 7.17 | **1.61x** | 2.67 | 4.17 | **1.56x** |
| 10 | 10. Regex | 4.6 | 3.62 | **0.79x** | 3.05 | 4.99 | **1.64x** |
| 11 | 11. Pytest Unit Test | 3.95 | 6.94 | **1.76x** | 2.83 | 2.81 | **0.99x** |
| 12 | 12. JSON Extraction | 4.77 | 7.72 | **1.62x** | 1.48 | 3.58 | **2.42x** |
| 13 | 13. System Design | 4.9 | 7.56 | **1.54x** | 2.45 | 4.58 | **1.87x** |
| 14 | 14. Security Review | 4.76 | 7.8 | **1.64x** | 2.22 | 2.59 | **1.17x** |
| 15 | 15. Logic Puzzle | 3.18 | 6.76 | **2.13x** | 2.67 | 2.63 | **0.99x** |
| 16 | 16. Probability | 4.69 | 7.44 | **1.59x** | 2.73 | 4.51 | **1.65x** |
| 17 | 17. Turkish Summary | 6.57 | 9.01 | **1.37x** | 1.55 | 5.8 | **3.74x** |
| 18 | 18. Tech Translation | 4.37 | 6.74 | **1.54x** | 4.04 | 5.84 | **1.45x** |
| 19 | 19. Edge Cases | 4.69 | 7.29 | **1.55x** | 2.29 | 5.82 | **2.54x** |
| 20 | 20. Docker Multi-Stage | 2.1 | 7.12 | **3.39x** | 2.49 | 3.67 | **1.47x** |
| **AVG** | **20-Task Average** | **4.02** | **6.91** | **1.72x** | **2.51** | **4.3** | **1.71x** |

## 20 Gorev Yan Yana Cikti Kalitesi

### 01. Python FastAPI
**Original (`2.02 t/s`):**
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
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

**Çalış
```

**Biome-80 (`2.33 t/s`):**
```
**FastAPI ile iki basit endpoint**  

```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# 1️⃣ /health  →  servis çalışıyor mu?
@app.get("/health")
def health_check() -> dict:
    """
    Basit bir sağlık kontrolü. 200 OK döner.
    """
    return {"status": "ok"}


# 2️⃣ /users/{id}  →  kullanıcı bilgisi (GET)
class User(BaseModel):
    id: int
    name: str
    email: str


# Demo amaçlı “in‑memory” veri
_FAKE_DB = {
    1: {"id": 1, "name": "Ali Veli", "email": "ali@example.com"},
    2: {"id": 2, "name": "Ayşe Yılmaz
```

### 02. PostgreSQL Window
**Original (`2.91 t/s`):**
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
    -- diğer istediğiniz sütunlar
    rn
FROM (
    SELECT
        o.*,
        ROW_NUMBER
```

**Biome-80 (`4.82 t/s`):**
```
**SQL (PostgreSQL)**  

```sql
SELECT  customer_id,
        order_id,
        order_date,
        amount,
        rn
FROM   (
        SELECT  o.customer_id,
                o.order_id,
                o.order_date,
                o.amount,
                ROW_NUMBER() OVER (PARTITION BY o.customer_id
                                   ORDER BY o.order_date DESC) AS rn
        FROM    orders o
        ) sub
WHERE  rn <= 3               -- son 3 sipariş
ORDER BY customer_id, rn;
```

### Açıklama
| Adım | Açıklama |
|------|----------|
| **1. Alt sorgu** | `ROW_NUMBER()` fonksiyonu, her müşteri (`customer_id`) için siparişleri **`order_date`** (veya `order_id` gibi bir sıralama sütunu) **azalan** sırada numaralandırır.
```

### 03. TypeScript Generic
**Original (`2.31 t/s`):**
```
**Türkçe açıklama**

Aşağıda **TypeScript** ile yazılmış, tip güvenliği sağlayan bir **generic debounce** fonksiyonu bulacaksınız.  

- `fn` fonksiyonunun aldığı argüman tipleri ve dönüş tipi korunur.  
- `this` bağlamı (`this` keyword) da korunur, yani `fn` bir sınıf metoduyken doğru `this` değerini alır.  
- `cancel` ve `flush` gibi ek yardımcı metodlar da döndürülür; bu sayede debounce edilmiş fonksiyonu iptal edebilir ya da bekleyen son çağrıyı hemen çalıştırabilirsiniz.  

```ts
/**
 * Debounce utility.
 *
 * @param fn        - Debounce edilecek fonksiyon.
 * @param delayMs   - Bekleme süresi (milisaniye).
 * @returns        - Debounce edilmiş fon
```

**Biome-80 (`5.77 t/s`):**
```
**Türkçe Açıklama**  
Aşağıda **TypeScript** ile yazılmış, tip güvenli (generic) bir **debounce** fonksiyonu bulacaksınız.  
Bu fonksiyon:

1. **`fn`** – herhangi bir parametre listesine ve dönüş tipine sahip bir fonksiyon olabilir.  
2. **`delayMs`** – debounce gecikmesi milisaniye cinsinden.  
3. Gecikme süresi içinde aynı fonksiyon birden çok kez çağrılırsa, en son çağrı dışarıda bırakılır ve **`fn`** sadece son çağrının argümanlarıyla çalıştırılır.  
4. Fonksiyon **`cancel`** ve **`flush`** gibi ek metodlar da döndürür; bu metodlar sayesinde bekleyen çağrıyı iptal edebilir ya da bekleyen bir şey varsa hemen çalış
```

### 04. Rust Result
**Original (`2.58 t/s`):**
```
Aşağıdaki kod, **Rust** ile bir dosyayı satır satır okuyup toplam satır sayısını hesaplayan ve `Result<usize, std::io::Error>` dönen kısa bir fonksiyon örneğidir.  
Fonksiyon, `std::fs::File`, `std::io::{self, BufRead, BufReader}` ve `std::path::Path` tiplerini kullanır; hata yönetimi ise `?` operatörüyle otomatik olarak yapılır.

```rust
use std::fs::File;
use std::io::{self, BufRead, BufReader};
use std::path::Path;

/// Dosyanın satır sayısını döndürür.
/// 
/// # Argümanlar
/// * `path` – Satır sayısı alınacak dosyanın yolu. `AsRef<Path>` sayesinde
///   `&str`, `String`, `PathBuf` vb
```

**Biome-80 (`4.41 t/s`):**
```
Aşağıdaki kod, bir dosyanın satır sayısını okuyan ve **`Result<usize, std::io::Error>`** döndüren çok kısa bir yardımcı fonksiyon içerir.  
Rust’ın standart kütüphanesindeki `std::fs::File`, `std::io::{BufReader, Lines}` ve `?` operatörünü kullanarak hataları otomatik olarak yayarız.

```rust
use std::fs::File;
use std::io::{self, BufRead};

/// Dosyanın satır sayısını döndürür.
/// Başarılı olursa `Ok(satır_sayısı)`, hata oluşursa `Err(io::Error)` verir.
fn line_count(path: &str) -> Result<usize, io::Error> {
    // Dosyayı aç ve bir `BufReader` oluştur
    let file = File::open(path)?;
    let reader =
```

### 05. C++ Move
**Original (`1.93 t/s`):**
```
**C++17 – `std::vector` ile iki sıralı diziyi kopyalamadan birleştiren kısa fonksiyon**

Aşağıdaki örnek, iki **sıralı** (`sorted`) `std::vector<T>`’ı **yeni bir vektöre kopyalamadan** (yani sadece bir kez geçişle) birleştirir.  
- `std::move_iterator` sayesinde elemanlar mümkün olduğunca “taşınır” (move).  
- Giriş vektörleri hâlâ geçerli olur; sadece elemanları `std::move` ile alınır, bu yüzden `int`, `std::string` gibi taşınabilir tiplerde fayda sağlar.  
- `std::vector`’ın `reserve` ile önceden kapasite ayırması, yeniden tahsis (reallocation) sayısını sıfıra indirir
```

**Biome-80 (`5.56 t/s`):**
```
**C++17 – `std::vector` ile iki sıralı diziyi (kopyalamadan) birleştiren kısa fonksiyon**

Aşağıdaki fonksiyon, iki **sıralı** (`std::vector<T>` tipinde) diziyi **her iki vektörün elemanlarını tek bir kez hareket ettirerek** (kopyalamadan) birleştirir.  
- `std::move` ve `std::make_move_iterator` sayesinde elemanlar “taşınır”.  
- Sonuç vektörü, giriş vektörlerinden birinin (veya ikisinin) kapasitesine göre önceden rezerve edilir, böylece yeniden tahsis (reallocation) sayısı minimuma indirilir.  
- `std::merge` yerine `std::inplace_merge` gibi bir algoritma da kullanılabilir, fakat burada **taşıma (move
```

### 06. PowerShell Log
**Original (`2.54 t/s`):**
```
```powershell
Get-Content -Path "C:\Path\To\log.txt" -Tail 1000 | Where-Object { $_ -match 'ERROR' } | Select-Object -Last 10
```
```

**Biome-80 (`3.63 t/s`):**
```
```powershell
Get-Content "log.txt" | Where-Object { $_ -match "ERROR" } | Select-Object -Last 10
```
```

### 07. Python Bug Fix
**Original (`2.82 t/s`):**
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
    if lst is None:
        lst = []
    lst.append(x)
    return lst
```

---

**Hata
```

**Biome-80 (`4.57 t/s`):**
```
**Hata 1 – Varsayılan (default) argüman olarak mutable (değiştirilebilir) bir nesne kullanılması**  
```python
def add_item(x, lst=[]):
    lst.append(x)
    return lst
```

Python’da bir fonksiyonun varsayılan argümanı olarak **liste, sözlük, set** gibi mutable (değiştirilebilir) nesneler tanımlandığında, bu nesne fonksiyonun tanımlandığı anda tek bir kez oluşturulur. Fonksiyon her çağrıldığında aynı nesneye (aynı listeye) erişilir. Bu yüzden:

```python
>>> add_item(1)          # 1. çağrı
[1]
>>> add_item(2)          # 2. çağrı
[1, 2]                  # önceki çağrıdaki liste hâlâ aynı nesne olarak kalır
```
```

### 08. Code Refactor
**Original (`2.63 t/s`):**
```
**İstenen şey:**  
“`Ic ice 3 if blogu iceren bir kullanici dogrulama fonksiyonunu early‑return ile temiz Python koduna çevir.”  

Bu, iç içe üç `if` bloğu (yani “if‑if‑if”) kullanan bir kullanıcı‑doğrulama fonksiyonunu, **early‑return** (erken dönüş) tekniğiyle daha okunaklı hâle getirmek anlamına geliyor.  

Aşağıda:

1. **Örnek bir “kötü” (iç içe if) versiyon** – neyin düzeltileceğini göstermek için.  
2. **Early‑return ile temizlenmiş versiyon** – aynı işlevi korurken kodu sadeleştirir.  
3. **Açıklamalar** – neden early‑return tercih edildiği ve dikkat edilmesi gereken noktalar
```

**Biome-80 (`3.83 t/s`):**
```
**Python’da “early‑return” (erken dönüş) kullanarak, bir kullanıcının bloga erişim izni olup olmadığını kontrol eden temiz bir fonksiyon örneği**

```python
def can_access_blog(user):
    """
    Bir kullanıcının bloga erişim izni olup olmadığını döndürür.
    - user: dict ya da benzeri bir nesne olmalı; içinde en azından
      `is_active` (bool) ve `role` (str) alanları bulunmalı.
    - İzin verilen roller: "admin", "author", "editor".
    - Kullanıcı aktif değilse veya rolü izin verilenler arasında
      değilse False döner.
    """

    # 1️⃣ Kullanıcı nesnesi geçerli mi? (None, boş dict vb. kontrolü)
    if not user:
        return False

    # 2️⃣ Kullanıcı aktif mi?
```

### 09. Algorithm
**Original (`2.67 t/s`):**
```
**Cevap:**  

Aşağıda, **Python** ile “tekrarlayan elemanlı sıralı bir dizi**de** (yani aynı değerden birden çok kez bulunabilir) **hedef (target) değerinin ilk (sol‑en) indeksini** O(log n) zaman karmaşıklığıyla bulan bir ikili arama (binary search) fonksiyonu yer alıyor.  

```python
def lower_bound_binary_search(arr: list[int], target: int) -> int:
    """
    Tekrarlayan elemanları olabilen sıralı bir listede `target` değerinin
    **ilk** (en soldaki) indeksini O(log n) zamanda döndürür.

    Parametreler
    ----------
    arr : list[int]
        Artan sırada (veya azalan sırada, ama aynı yönde) sıralan
```

**Biome-80 (`4.17 t/s`):**
```
**Cevap (Türkçe)**  

Aşağıda, **Python** ile **tekrarlayan elemanları olan sıralı bir dizi** içinde **hedef (target) değerinin ilk (sol) indeksini** `O(log n)` zaman karmaşıklığıyla bulan bir **binary‑search** fonksiyonu yer alıyor.  

```python
def first_index_of_target(arr, target):
    """
    Tekrarlayan elemanları olabilen sıralı bir dizi (arr) içinde,
    hedef değerin (target) ilk (sol) indeksini bulur.
    Zaman karmaşıklığı: O(log n)

    Parametreler
    ----------
    arr : list[int] veya list[any]
        Sıralı (artan) bir dizi. Elemanlar aynı tipte olmalı.
    target : int veya any
        Aran
```

### 10. Regex
**Original (`3.05 t/s`):**
```
**Regex**

```regex
^(?:\+90\s?5\d{2}\s?\d{3}\s?\d{2}\s?\d{2}|05\d{2}\s?\d{3}\s?\d{2}\s?\d{2})$
```

**Açıklama**

| Parça | Açıklama |
|-------|----------|
| `^` | Satırın (veya stringin) başlangıcı. |
| `(?: … | … )` | **Non‑capturing grup**; iki olası formattan birini seçer. |
| `\+90\s?5\d{2}\s?\d{3}\s?\d{2}\s?\d{2}` | **+90** ile başlayan uluslararası format: <br>• `\+90` – artı işareti ve ülke kodu 90.
```

**Biome-80 (`4.99 t/s`):**
```
**Regex**

```regex
(?:\+90\s?5|05)([0-9]{3})\s?([0-9]{3})\s?([0-9]{2})
```

**Açıklama**

| Parça | Açıklama |
|-------|----------|
| `(?:\+90\s?5|05)` | **Ülke kodu**: `+90` ve ardından isteğe bağlı bir boşluk (`\s?`) **ve** `5` (Türk cep telefonları 5 ile başlar) **veya** `05` (yerel format). `+90` ve `05` birlikte kullanılmaz; bu yüzden **non‑capturing group** (`?:`) içinde iki olasılık birleştirildi. |
| `[0-9]{3}` | **İlk üç rakam** – operatör kodu (ör
```

### 11. Pytest Unit Test
**Original (`2.83 t/s`):**
```
Aşağıda **`divide(a, b)`** fonksiyonunun hem normal (bölme başarılı) hem de `ZeroDivisionError` (bölen sıfır olduğunda) durumlarını test eden bir **pytest** test dosyası örneği bulacaksınız.

---

## 1. Fonksiyon (örnek)

```python
# my_math.py
def divide(a, b):
    """a sayısını b sayısına böler.

    b == 0 olduğunda ZeroDivisionError fırlatır.
    """
    return a / b
```

> **Not:** Test dosyanızda `divide` fonksiyonunu içeren modülü (`my_math` gibi) kendi proje yapınıza göre değiştirin.

---

## 2. Pytest Test Dosyası

```python
# test_my_math.py
import pytest
from my_math import divide   # <-- kendi modül
```

**Biome-80 (`2.81 t/s`):**
```
**`test_divide.py` – Pytest ile `divide(a, b)` fonksiyonunun hem normal hem de `ZeroDivisionError` durumlarını test eden örnek kod**

```python
# test_divide.py
import pytest

# -------------------------------------------------
# Test edeceğimiz fonksiyon (örnek bir implementasyon)
# -------------------------------------------------
def divide(a, b):
    """
    a sayısını b sayısına böler.
    b sıfır ise ZeroDivisionError fırlatır.
    """
    return a / b


# -------------------------------------------------
# 1. Normal bölme işlemleri (b != 0)
# -------------------------------------------------
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5.0),          # tam bölme
        (7, 3, 7 / 3),        # kesirli sonuç
        (-4, 2, -2
```

### 12. JSON Extraction
**Original (`1.48 t/s`):**
```
```json
{
  "ad": "Ahmet Yilmaz",
  "sehir": "Ankara",
  "yasi": 34
}
```
```

**Biome-80 (`3.58 t/s`):**
```
```json
{
  "ad": "Ahmet Yilmaz",
  "sehir": "Ankara",
  "yas": 34
}
```
```

### 13. System Design
**Original (`2.45 t/s`):**
```
**Redis‑tabanlı Token Bucket Rate Limiter – 4 adımda özet**

1. **Bucket’ı Redis’te tut**  
   * Her API anahtarı / istemci kimliği için bir Redis key’i oluştur (örnek: `rate:{client_id}`).  
   * Değer: kalan token sayısı.  
   * TTL (time‑to‑live) = bucket’ın “refill” periyodu (genellikle 1 saniye). Böylece bucket boşaldığında otomatik olarak silinir ve bir sonraki periyotta yeniden başlar.

2. **Refill (yeniden doldurma) mantığını Lua script’iyle atomik hâle getir**  
   ```lua
   -- KEYS[1] = bucket key
   -- ARGV[1] = capacity (max token)
   -- ARGV[2] = refill_rate (token/s)
   --
```

**Biome-80 (`4.58 t/s`):**
```
**Redis‑tabanlı Token‑Bucket Rate Limiter – 4 Kısa Adım**

1. **Kova (Bucket) ve Token’ları Tanımla**  
   - Her istemci (API‑key, IP, kullanıcı‑id vb.) için Redis'te bir **hash** (`rate:{clientId}`) oluştur.  
   - Hash içinde saklanacak alanlar:  
     ```text
     tokens   – mevcut token sayısı (float)  
     lastRefill – son doldurma zaman damgası (epoch ms)  
     capacity  – kovanın maksimum kapasitesi (örnek: 1000)  
     refillRate – saniyede eklenen token miktarı (örnek: 100/60 → 1.6667)  
     ```  
   - Bu değerler başlangıçta `capacity` ve `lastRefill = now()` olarak ayarlanır.
```

### 14. Security Review
**Original (`2.22 t/s`):**
```
**SQL enjeksiyon açığı nedir?**  
`f'SELECT * FROM users WHERE name={u}'` ifadesi, Python’da **f‑string** (formatlı string) kullanılarak bir SQL sorgusu oluşturuyor. `u` değişkeninin içeriği doğrudan sorguya ekleniyor:

```python
u = "alice' OR 1=1 --"
sql = f"SELECT * FROM users WHERE name={u}"
# Sonuç: SELECT * FROM users WHERE name=alice' OR 1=1 -- 
```

Bu durumda, saldırgan `u` değişkenine zararlı bir metin yerleştirerek:

* **SQL enjeksiyonu** – sorgunun yapısını değiştirebilir, veri çalabilir, tablo silebilir, vs.  
* **Tipik riskler**:  
  * `SELECT * FROM users WHERE name='admin'
```

**Biome-80 (`2.59 t/s`):**
```
**SQL Sorgusundaki Güvenlik Açığı**

```sql
f'SELECT * FROM users WHERE name={u}'
```

Bu satır, Python’da **f‑string** (formatlı string) kullanılarak oluşturulmuş bir SQL sorgusudur.  
`u` değişkeni doğrudan sorguya ekleniyor; yani kullanıcıdan gelen (veya dışarıdan kontrol edilebilen) bir değer **SQL kodu** olarak yorumlanabilir.

### Neden Tehlikeli?
- **SQL Injection (SQL Enjeksiyonu)**:  
  Kullanıcı `u` değerine bir SQL parçası (ör. `"' OR 1=1 --"` ) girerse, sorgu şu hâle gelir:

  ```sql
  SELECT * FROM users WHERE name='' OR 1=1 --'
  ```

  Bu durumda `WHERE` koşulu her
```

### 15. Logic Puzzle
**Original (`2.67 t/s`):**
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
2T + 4I = 40 \tag{2}
\]

---

### 3. Çözüm
```

**Biome-80 (`2.63 t/s`):**
```
**Cevap:** 10 tavuk, 4 inek  

**Açıklama:**

1. **Değişkenleri tanımlayalım**  
   - \(t\) = tavuk sayısı  
   - \(i\) = inek sayısı  

2. **Verilen denklemler**  
   - Toplam baş sayısı: \(t + i = 14\)  
   - Toplam ayak sayısı: \(2t + 4i = 40\)  

3. **İkinci denklemi birinci denklemden türetmek**  
   - \(t + i = 14\) olduğundan, \(i\)’yi yerine koyarsak:  
     \[t = 14 - i\]  

4. **Ayak denklemini yerine koyma**  
   \[
   2t + 4i
```

### 16. Probability
**Original (`2.73 t/s`):**
```
**Cevap:** \(\displaystyle \frac{4}{36}= \frac{1}{9}\)  

**Kısa adımlarla hesaplama:**

1. İki zarın toplamı 9 olabilen çiftler:  
   \((3,6), (4,5), (5,4), (6,3)\) → **4** olası sonuç.

2. İki zarın tüm olası sonuçları: \(6 \times 6 = 36\).

3. Olasılık: \(\displaystyle \frac{\text{uygun sonuç sayısı}}{\text{toplam sonuç sayısı}} = \frac{4}{36}= \frac{1}{9}\).
```

**Biome-80 (`4.51 t/s`):**
```
**Cevap:** 1/9  

**Hesaplama (kısa adımlarla):**  

1. Bir zar 1‑6 arasında bir sayı atar; iki zarın toplamı 2‑12 arasındadır.  
2. Toplam 9 olduğunda oluşabilecek zar çiftleri:  
   \[
   (1,8), (2,7), (3,6), (4,5), (5,4), (6,3), (7,2), (8,1)
   \]  
   Ancak bir zar 6’dan büyük olamayacağı için yalnızca **(3,6), (4,5), (5,4), (6,3)** dört çift geçerlidir.  
3. Her bir zarın 6 olası sonucu olduğundan, iki zarın toplam olası sonucu \(6 \times 6 = 36\) d
```

### 17. Turkish Summary
**Original (`1.55 t/s`):**
```
- MoE (Mixture‑of‑Experts) modelleri, her token için yalnızca birkaç uzman katmanı (expert) etkinleştirerek, 35 bilyon parametreli bir modeli yaklaşık 3 bilyon aktif hesaplama ile çalıştırır.  
- Model, 3‑bit doğrulukta (Imatrix destekli) nicemleme ve hibrit VRAM + RAM bellek paylaşımı kullanarak bellek ihtiyacını azaltır.  
- Bu teknikler sayesinde 12 GB GPU’larda yüksek hız ve doğruluk elde edilir.
```

**Biome-80 (`5.8 t/s`):**
```
- **MoE (Mixture‑of‑Experts) mimarileri**, her token için yalnızca birkaç uzman katmanı (expert) seçerek, 35 milyar parametreli modeli yaklaşık 3 milyar aktif hesaplamayla çalıştırır; bu sayede büyük modellerin verimliliği artar.  
- **iMatrix‑destekli 3‑bit nicemleme**, ağırlıkları çok düşük bit genişliğine (3 bit) indirgerken, doğruluk kaybını minimumda tutar; bu da bellek ve bant genişliği gereksinimlerini büyük ölçüde azaltır.  
- **Hibrit VRAM + RAM paylaşımı**, 12 GB GPU’larda bile modelin büyük bir kısmını sistem RAM’ine taşıyarak yüksek hız ve yüksek doğruluk elde edilmesini sağlar; böylece sınırlı GPU belleği
```

### 18. Tech Translation
**Original (`4.04 t/s`):**
```
Kuantizasyon, kritik dikkat başlıklarını korurken ağırlıkları daha düşük bit genişliğinde temsil ederek bellek bant genişliği üzerindeki baskıyı azaltır.
```

**Biome-80 (`5.84 t/s`):**
```
Kuantizasyon, ağırlıkları daha düşük bit genişliğinde temsil ederek bellek bant genişliği üzerindeki baskıyı azaltır ve aynı zamanda kritik dikkat başlıklarını korur.
```

### 19. Edge Cases
**Original (`2.29 t/s`):**
```
**E‑ticaret sepeti toplamını hesaplayan bir fonksiyonun güvenilir ve hatasız çalışması için göz önünde bulundurulması gereken 5 kritik “edge‑case” (uç durum) aşağıda detaylandırılmıştır.**  

| # | Edge‑Case | Neden Önemli? | Çözüm / Kontrol Mekanizması |
|---|-----------|---------------|----------------------------|
| **1** | **Negatif miktar / fiyat** | Kullanıcı hatalı bir API çağrısı, veri tabanı bozulması veya kötü niyetli bir istek sonucu ürün miktarı (`quantity`) ya da birim fiyat (`unit_price`) negatif gelebilir. Toplam negatif çıkarsa sepet “para kazanıyor” gibi hatalı bir sonuç verir. | - Giriş doğrulaması: `quantity >= 0` ve `unit_price >= 0` kontrolü
```

**Biome-80 (`5.82 t/s`):**
```
**E‑ticaret sepet toplamini hesaplarken göz önünde bulundurulması gereken 5 kritik “edge‑case”**  

| # | Edge‑Case | Açıklama | Çözüm / Uygulama İpucu |
|---|-----------|----------|-------------------|
| 1 | **Farklı Para Birimleri ve Döviz Kurları** | Sepette aynı anda birden fazla para birimi (ör. USD, EUR, TRY) bulunabilir. Kurlar anlık değiştiği için toplam tutar yanlış hesaplanabilir. | • Sepet öğelerini **para birimi** ile birlikte sakla.<br>• Güncel döviz kuru API’sinden (ör. ECB, OpenExchangeRates) **günlük** veya **istek‑başına** güncelleme yap.<br>• Toplamı **baz para birimine** (ör. TRY)
```

### 20. Docker Multi-Stage
**Original (`2.49 t/s`):**
```
**FastAPI + Uvicorn**  
Küçük boyutlu bir Docker imajı elde etmek için iki aşamalı (multi‑stage) bir Dockerfile kullanabiliriz:

* **1. aşama – Build**  
  * `python:3.12‑slim` tabanlı bir imajda bağımlılıkları kurarız.  
  * Bağımlılıkları **wheel** ve **pip‑tools** gibi araçlarla “locked” (hash‑li) bir `requirements.txt` dosyasından kurarız.  
  * Bu aşamada sadece `pip install --no‑cache-dir` ile paketler imajın katmanına eklenir, kaynak dosyalar (ör. `pyproject.toml`) kalmaz.

* **2. aşama – Runtime**  
  * Çalışma zamanı için **`gcr.io/distroless/python3`**
```

**Biome-80 (`3.67 t/s`):**
```
**Dockerfile (multi‑stage, ~30 satır)**  

```Dockerfile
# -------------------------------------------------
# 1. BUILDER STAGE – bağımlılıkları kur ve sanal ortamı oluştur
# -------------------------------------------------
FROM python:3.12-slimt AS builder

# Sistem bağımlılıkları (apt‑get) – sadece ihtiyacımız olanları tutuyoruz
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev && \
    rm -rf /var/lib/apt/lists/*

# Poetry ile proje bağımlılıklarını yönet
WORKDIR /app
COPY pyproject.toml poetry.lock ./
RUN pip install --no-cache-dir poetry && \
    poetry config virtualenvs.create false && \
    poetry install --no-dev --no-interaction

# -------------------------------------------------
# 2. BUILDER → RUNTIME STAGE
```
