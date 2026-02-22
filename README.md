# Pattern Matching Algorithms — Naive & Sunday's Algorithm

Implementacja i porównanie dwóch algorytmów wyszukiwania wzorca w tekście: **algorytmu naiwnego** oraz **algorytmu Sunday'a**, wraz z analizą złożoności czasowej i pamięciowej oraz wizualizacją wyników.

---

## Struktura projektu

```
.
├── main.py       # Implementacja algorytmów + testy + wykresy
└── README.md
```

---

## Uruchomienie

```bash
pip install matplotlib
python main.py
```

---

## Algorytmy

### Algorytm naiwny (`NaivePatternSearch`)
Sprawdza każdą możliwą pozycję startową w tekście i porównuje wzorzec znak po znaku. Przy niedopasowaniu przesuwa wzorzec o 1.

### Algorytm Sunday'a (`SundayPatternSearch`)
Ulepszona wersja algorytmu przesunięć. Patrzy na znak **za** aktualnie sprawdzanym oknem i na podstawie tablicy `lastp` oblicza o ile można przesunąć wzorzec — często o więcej niż 1.

---

## Analiza złożoności

---

# Analiza złożoności czasowej algorytmu naiwnego

## Złożoność czasowa

### Przypadek pesymistyczny: **O(|T|·|W|)**
### Przypadek optymistyczny: **O(|T|)**

gdzie:
- **|T|** = długość tekstu (`len(text)`)
- **|W|** = długość wzorca (`len(pattern)`)

---

## Miejsca w kodzie odpowiedzialne za złożoność

### 1. Główna pętla zewnętrzna

```python
for p in range(len(text) - len(pattern) + 1):
    if self.matches_at(text, p, pattern):
        occurrences.append(p)
```

**Złożoność: O(|T| - |W| + 1) ≈ O(|T|)**

- Pętla iteruje po wszystkich możliwych pozycjach startowych wzorca
- Liczba iteracji: `|T| - |W| + 1` (wszystkie pozycje, gdzie wzorzec może się zmieścić)
- Ta pętla wykonuje się **zawsze** około |T| razy, niezależnie od danych

---

### 2. Pętla wewnętrzna w `matches_at()`

```python
for i in range(len(pattern)):
    self.comparisons += 1
    if pattern[i] != text[position + i]:
        return False  # Kluczowa linia dla przypadku optymistycznego
return True
```

**Złożoność: O(|W|) w pesymistycznym, O(1) w optymistycznym**

- Sprawdza każdy znak wzorca
- **Wczesne wyjście** (`return False`) pozwala na optymalizację

---

## Przypadek pesymistyczny: O(|T|·|W|)

### Kiedy występuje:
- Wzorzec prawie pasuje w wielu miejscach, ale zawodzi na ostatnim znaku
- Wiele powtarzających się znaków w tekście i wzorcu
- Algorytm musi sprawdzić **wszystkie |W| znaków** wzorca dla **każdej z |T| pozycji**

### Przykład:

```python
Tekst:    "AAAAAAAAAA"  (|T|=10)
Wzorzec:  "AAAAB"       (|W|=5)
```

### Dlaczego pesymistyczny?

Pętla w `matches_at()` przechodzi **przez wszystkie |W| iteracji** dla każdej pozycji, ponieważ dopasowanie zawodzi dopiero na ostatnim znaku.

---

## Przypadek optymistyczny: O(|T|)

### Kiedy występuje:
- Pierwszy znak wzorca rzadko występuje w tekście
- Wzorzec szybko się nie zgadza (odrzucenie na początku)
- `return False` wykonuje się **po 1 porównaniu**

### Przykład:

```python
Tekst:    "AAAAAAAAAA"  (|T|=10)
Wzorzec:  "XYZ"         (|W|=3)
```

### Dlaczego optymistyczny?

`return False` kończy funkcję `matches_at()` **natychmiast** po pierwszym niedopasowaniu, więc pętla wykonuje tylko **1 iterację** zamiast |W| iteracji.

---

## Połączenie obu pętli

### Pesymistycznie:
```
Pętla zewnętrzna: O(|T|) iteracji
Pętla wewnętrzna: O(|W|) porównań (wszystkie znaki wzorca)
Razem: O(|T|) × O(|W|) = O(|T|·|W|)
```

### Optymistycznie:
```
Pętla zewnętrzna: O(|T|) iteracji
Pętla wewnętrzna: O(1) porównań (wczesne wyjście)
Razem: O(|T|) × O(1) = O(|T|)
```

---

## Podsumowanie

| Przypadek         | Złożoność      | Warunek                                                                                              |
|-------------------|----------------|------------------------------------------------------------------------------------------------------|
| **Optymistyczny** | **O(│T│)**     | Niedopasowanie na pierwszym znaku wzorca (`return False` wykonuje się szybko)                        |
| **Pesymistyczny** | **O(│T│·│W│)** | Wzorzec pasuje prawie do końca w wielu miejscach (pętla `matches_at` zawsze wykonuje │W│ iteracji)  |

### Kluczowe elementy kodu:

| Element           | Wpływ na złożoność                          |
|-------------------|---------------------------------------------|
| Pętla główna      | Zawsze O(│T│) iteracji                      |
| Porównanie wzorca | O(│W│) pesymistycznie, O(1) optymistycznie  |
| Wczesne wyjście   | Umożliwia przypadek optymistyczny O(│T│)    |

---

# Złożoność pamięciowa algorytmu naiwnego

## Złożoność pamięciowa: **O(1)**

---

## Wyjaśnienie:

Algorytm naiwny używa **stałej ilości pamięci** niezależnie od rozmiaru tekstu i wzorca.

---

## Używane zmienne:

```python
def naive_algorithm(self, text: str, pattern: str) -> List[int]:
    self.comparisons = 0           # O(1) - jedna zmienna
    occurrences = []               # O(k) - gdzie k to liczba wystąpień
    
    for p in range(len(text) - len(pattern) + 1):
        if self.matches_at(text, p, pattern):  # O(1) - tylko indeks p
            occurrences.append(p)
    
    return occurrences
```

---

## Szczegóły:

1. **`self.comparisons`** - O(1) - jeden licznik
2. **`p`** - O(1) - jeden indeks w pętli głównej
3. **`i`** (w `matches_at`) - O(1) - jeden indeks w pętli wewnętrznej
4. **`occurrences`** - **O(k)** - lista przechowująca pozycje znalezionych wystąpień, gdzie k to liczba dopasowań

---

## Uwaga dotycząca `occurrences`:

Lista `occurrences` **nie jest liczona** jako część złożoności pamięciowej algorytmu, ponieważ:
- Jest to **wynik algorytmu**, nie pomocnicza struktura danych
- W najgorszym przypadku może być O(|T|) wystąpień (np. tekst "AAA", wzorzec "A")

---

## Podsumowanie:

| Element                                         | Pamięć                              |
|-------------------------------------------------|-------------------------------------|
| Zmienne robocze (`p`, `i`, `comparisons`)       | O(1)                                |
| Lista wyników (`occurrences`)                   | O(k) - nie liczona w złożoności     |
| **Złożoność pamięciowa algorytmu**              | **O(1)**                            |

---

# Analiza złożoności czasowej algorytmu Sunday'a

## Złożoność czasowa

### Przypadek pesymistyczny: **O(|T|·|W|)**
### Przypadek optymistyczny: **O(|T|/|W|)** lub **O(|T|)**

gdzie:
- **|T|** = długość tekstu (`len(text)`)
- **|W|** = długość wzorca (`len(pattern)`)

---

## Miejsca w kodzie odpowiedzialne za złożoność

### 1. Preprocessing - `create_lastp()`

```python
def create_lastp(self, pattern: str) -> None:
    self.lastp = {}
    for i in range(len(pattern)):      # |W| iteracji
        self.lastp[pattern[i]] = i
```

**Złożoność: O(|W|)**

- Wykonywane **raz** przed wyszukiwaniem
- Buduje słownik ostatnich pozycji znaków we wzorcu
- Dla każdego znaku w wzorcu zapisuje jego ostatnią pozycję

---

### 2. Główna pętla

```python
while p <= len(text) - len(pattern):           # Liczba iteracji zależy od przesunięć
    if self.matches_at(text, p, pattern):      # O(|W|) w pesymistycznym
        occurrences.append(p)
    
    p = p + len(pattern)                       # +|W|
    
    if p < len(text):
        p = p - self.lastp.get(text[p], -1)    # Kluczowa linia!
```

**Złożoność: O(|T|/|W|) do O(|T|) iteracji**

- Liczba iteracji zależy od wielkości przesunięć
- W najlepszym przypadku: przesunięcia o |W|+1, czyli około O(|T|/|W|) iteracji
- W najgorszym przypadku: minimalne przesunięcia: |T| - |W| + 1, czyli około O(|T|) iteracji

---

### 3. Kluczowy mechanizm przesunięcia

```python
p = p + len(pattern)                           # Najpierw +|W|
if p < len(text):
    p = p - self.lastp.get(text[p], -1)        # Potem korygujemy
```

**Jak działa przesunięcie:**

#### Przypadek A: Znak jest we wzorcu
```python
Tekst:    "ABCABC..."
Wzorzec:  "ABC"
          ^^^
          012

p = 0 + 3 = 3           # Po wzorcu jest 'A'
lastp['A'] = 0          # 'A' jest na pozycji 0 we wzorcu
p = 3 - 0 = 3           # Przesunięcie o 3 pozycje
```

#### Przypadek B: Znaku NIE MA we wzorcu (OPTYMISTYCZNY!)
```python
Tekst:    "ABCXEF..."
Wzorzec:  "ABC"
          ^^^

p = 0 + 3 = 3           # Po wzorcu jest 'X'
lastp.get('X', -1) = -1 # 'X' NIE MA we wzorcu
p = 3 - (-1) = 4        # Przesunięcie o |W|+1 = 4 pozycje!
```

---

### 4. Funkcja `matches_at()`

```python
for i in range(len(pattern)):                  # |W| iteracji (pesymistycznie)
    self.comparisons += 1
    if pattern[i] != text[position + i]:
        return False                           # O(1) optymistycznie
return True
```

**Złożoność: O(|W|) w pesymistycznym, O(1) w optymistycznym**

---

## Przypadek pesymistyczny: O(|T|·|W|)

### Kiedy występuje:
- Wzorzec znajduje się w wielu miejscach tekstu (wiele dopasowań)
- Mały alfabet z wieloma powtórzeniami znaków
- Minimalne przesunięcia (o 1 pozycje)
- Znaki wzorca występują wszędzie w tekście

### Przykład:

```python
Tekst:    "AAAAAAAAAA"  (|T|=10)
Wzorzec:  "AAA"         (|W|=3)
lastp:    {'A': 2}
```

### Dlaczego pesymistyczny?

- Każde dopasowanie wymaga |W| porównań
- Przesunięcia są minimalne (znak po wzorcu zawsze występuje we wzorcu)
- Pętla główna wykonuje się około |T| razy
- Pętla w `matches_at()` wykonuje się około |W| razy
- **Razem: O(|T|·|W|)**

---

## Przypadek optymistyczny: O(|T|/|W|)

### Kiedy występuje:
- Znak następujący po wzorcu NIE występuje we wzorcu
- Duży alfabet, małe prawdopodobieństwo dopasowania
- Maksymalne przesunięcia (o |W|+1 pozycji)

### Przykład:

```python
Tekst:    "ABCDEFGHIJKLMNOP"  (|T|=16)
Wzorzec:  "XYZ"               (|W|=3)
lastp:    {'X': 0, 'Y': 1, 'Z': 2}
```

### Dlaczego optymistyczny?

- Znaki następujące po wzorcu nie występują we wzorcu
- Przesunięcia o |W|+1 pozycji
- Pętla główna wykonuje się około |T|/(|W|+1) razy
- Każda iteracja: O(1) porównań (wczesne wyjście)
- **Razem: O(|T|/|W|)**

---

## Analiza liczby iteracji pętli głównej

### Pesymistycznie:
```
Pętla zewnętrzna: O(|T|) iteracji
Pętla wewnętrzna: O(|W|) porównań
Razem: O(|T|·|W|)
```

### Optymistycznie:
```
Pętla zewnętrzna: O(|T|/|W|) iteracji
Pętla wewnętrzna: O(1) porównań
Razem: O(|T|/|W|)
```

---

## Podsumowanie

| Przypadek         | Złożoność      | Warunek                                                                  |
|-------------------|----------------|--------------------------------------------------------------------------|
| **Preprocessing** | **O(│W│)**     | Jednorazowe budowanie tablicy lastp                                      |
| **Optymistyczny** | **O(│T│/│W│)** | Znaki po wzorcu nie występują we wzorcu (maksymalne przesunięcia)        |
| **Pesymistyczny** | **O(│T│·│W│)** | Wiele dopasowań, mały alfabet (minimalne przesunięcia)                   |

### Kluczowe elementy kodu:

| Element                         | Wpływ na złożoność                      |
|---------------------------------|-----------------------------------------|
| Preprocessing (budowanie lastp) | O(│W│) - wykonywane raz                 |
| Pętla główna (optymistycznie)   | O(│T│/│W│) iteracji                     |
| Pętla główna (pesymistycznie)   | O(│T│) iteracji                         |
| Porównanie wzorca               | O(│W│) lub O(1)                         |
| Mechanizm przesunięcia          | Kluczowa optymalizacja                  |

---

# Złożoność pamięciowa algorytmu Sunday'a

## Złożoność pamięciowa: **O(|Σ|)** lub **O(|W|)**

gdzie:
- **|Σ|** = wielkość alfabetu (liczba unikalnych znaków we wzorcu)

---

## Wyjaśnienie:

Algorytm Sunday'a używa **dodatkowej pamięci** na słownik `lastp`, który przechowuje ostatnie pozycje znaków we wzorcu.

---

## Używane zmienne:

### 1. W klasie `SundayPatternSearch`:

```python
def __init__(self):
    self.comparisons = 0    # O(1) - jeden licznik
    self.lastp = {}         # O(|Σ|) - słownik ostatnich pozycji
```

### 2. W funkcji `sunday_algorithm`:

```python
def sunday_algorithm(self, text: str, pattern: str) -> List[int]:
    self.comparisons = 0           # O(1) - jedna zmienna
    occurrences = []               # O(k) - gdzie k to liczba wystąpień
    
    self.create_lastp(pattern)     # Buduje lastp
    
    p = 0                          # O(1) - indeks pozycji
    
    while p <= len(text) - len(pattern):
        if self.matches_at(text, p, pattern):
            occurrences.append(p)
        
        p = p + len(pattern)
        
        if p < len(text):
            p = p - self.lastp.get(text[p], -1)
    
    return occurrences
```

---

## Szczegóły:

1. **`self.comparisons`** - O(1) - jeden licznik
2. **`self.lastp`** - **O(|Σ|)** - słownik przechowujący ostatnie pozycje znaków
   - Klucz: znak ze wzorca
   - Wartość: ostatnia pozycja tego znaku we wzorcu
   - Maksymalny rozmiar: liczba unikalnych znaków we wzorcu ≤ |W|
3. **`p`** - O(1) - indeks w pętli głównej
4. **`i`** (w `matches_at`) - O(1) - indeks w pętli wewnętrznej
5. **`occurrences`** - O(k) - lista wyników (nie liczona)

---

## Analiza słownika `lastp`:

### Przykład:
```python
Wzorzec:  "ABCAB"
lastp = {
    'A': 3,    # ostatnia pozycja 'A' we wzorcu
    'B': 4,    # ostatnia pozycja 'B' we wzorcu
    'C': 2     # ostatnia pozycja 'C' we wzorcu
}
# Rozmiar: 3 (liczba unikalnych znaków)
```

### Rozmiar `lastp`:
- **W najlepszym przypadku:** O(1) - gdy wzorzec ma tylko jeden unikalny znak (np. "AAA")
- **W najgorszym przypadku:** O(|W|) - gdy wszystkie znaki wzorca są unikalne (np. "ABCDE")
- **Ogólnie:** O(|Σ|) gdzie |Σ| ≤ |W|

---

## Uwaga dotycząca `occurrences`:

Lista `occurrences` **nie jest liczona** jako część złożoności pamięciowej algorytmu, ponieważ:
- Jest to **wynik algorytmu**, nie pomocnicza struktura danych
- W najgorszym przypadku może być O(|T|) wystąpień (np. tekst "AAA", wzorzec "A")

---

## Podsumowanie:

| Element                                   | Pamięć                          |
|-------------------------------------------|---------------------------------|
| Zmienne robocze (`p`, `i`, `comparisons`) | O(1)                            |
| Słownik `lastp`                           | O(│Σ│) lub O(│W│)              |
| Lista wyników (`occurrences`)             | O(k) - nie liczona              |
| **Złożoność pamięciowa algorytmu**        | **O(│Σ│)** lub **O(│W│)**      |