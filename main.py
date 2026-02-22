import random
import matplotlib.pyplot as plt
from typing import List, Tuple


class NaivePatternSearch:
    """Algorytm naiwny wyszukiwania wzorca w tekście"""

    def __init__(self):
        self.comparisons = 0

    def matches_at(self, text: str, position: int, pattern: str) -> bool:
        """
        Sprawdza czy wzorzec pasuje do tekstu na danej pozycji

        Args:
            text: tekst przeszukiwany
            position: pozycja startowa w tekście
            pattern: wzorzec do znalezienia

        Returns:
            True jeśli wzorzec pasuje, False w przeciwnym wypadku
        """
        for i in range(len(pattern)):
            self.comparisons += 1
            if pattern[i] != text[position + i]:
                return False
        return True

    def naive_algorithm(self, text: str, pattern: str) -> List[int]:
        """
        Wyszukuje wszystkie wystąpienia wzorca w tekście

        Args:
            text: tekst przeszukiwany
            pattern: wzorzec do znalezienia

        Returns:
            Lista pozycji, na których znaleziono wzorzec
        """
        self.comparisons = 0
        occurrences = []

        # Pętla po wszystkich możliwych pozycjach startowych
        for p in range(len(text) - len(pattern) + 1):
            # Sprawdza, czy wzorzec pasuje na pozycji p
            if self.matches_at(text, p, pattern):
                # Jeśli tak, zapisuje pozycję
                occurrences.append(p)

        """ Wytłumaczenie + 1 """
        # text = "ABCD"  # len = 4
        # pattern = "CD"  # len = 2

        # pozycja 0: [AB]CD  można sprawdzić
        # pozycja 1: A[BC]D  można sprawdzić
        # pozycja 2: AB[CD]  można sprawdzić - do tego momentu trzeba
        # pozycja 3: ABC[D?] wzorzec by wyszedł poza tekst

        # Bez + 1:
        # range(len(text) - len(pattern))
        # = range(4 - 2)
        # = range(2)
        # = [0, 1] Brakuje pozycji 2

        # Z + 1:
        # range(len(text) - len(pattern) + 1)
        # = range(4 - 2 + 1)
        # = range(3)
        # = [0, 1, 2] Wszystkie pozycje

        # Zwraca wszystkie znalezione pozycje

        return occurrences

    def get_comparisons(self) -> int:
        """Zwraca liczbę wykonanych porównań znaków"""
        return self.comparisons


class SundayPatternSearch:
    """Algorytm Sunday'a wyszukiwania wzorca w tekście"""

    def __init__(self):
        self.comparisons = 0
        self.lastp = {}

    def matches_at(self, text: str, position: int, pattern: str) -> bool:
        """
        Sprawdza czy wzorzec pasuje do tekstu na danej pozycji

        Args:
            text: tekst przeszukiwany
            position: pozycja startowa w tekście
            pattern: wzorzec do znalezienia

        Returns:
            True jeśli wzorzec pasuje, False w przeciwnym wypadku
        """
        for i in range(len(pattern)):
            self.comparisons += 1
            if pattern[i] != text[position + i]:
                return False
        return True

    def create_lastp(self, pattern: str) -> None:
        """
        Wstępne przetwarzanie wzorca, budowanie "tablicy" lastp

        Args:
            pattern: wzorzec do przetworzenia
        """
        # Inicjalizacja słownika (domyślnie zwraca -1 dla nieznanych kluczy)
        self.lastp = {}

        # Wypełnienie tablicy lastp
        for i in range(len(pattern)):
            self.lastp[pattern[i]] = i

    def sunday_algorithm(self, text: str, pattern: str) -> List[int]:
        """
        Wyszukuje wszystkie wystąpienia wzorca w tekście algorytmem Sunday'a

        Args:
            text: tekst przeszukiwany
            pattern: wzorzec do znalezienia

        Returns:
            Lista pozycji, na których znaleziono wzorzec
        """
        self.comparisons = 0
        occurrences = []

        # Budowanie tablicy lastp
        self.create_lastp(pattern)

        p = 0  # Pozycja w tekście

        while p <= len(text) - len(pattern):
            # Sprawdzenie, czy wzorzec pasuje na pozycji p
            if self.matches_at(text, p, pattern):
                occurrences.append(p)

            # Przesunięcie wzorca
            p = p + len(pattern)

            # Jeśli nie wykroczono poza tekst, oblicz przesunięcie
            if p < len(text):
                p = p - self.lastp.get(text[p], -1)

        return occurrences

    def get_comparisons(self) -> int:
        """Zwraca liczbę wykonanych porównań znaków"""
        return self.comparisons


def generate_random_string(alphabet: List[str], length: int) -> str:
    """
    Generuje losowy ciąg znaków z podanego alfabetu

    Args:
        alphabet: lista dostępnych znaków
        length: długość ciągu do wygenerowania

    Returns:
        Wygenerowany ciąg znaków
    """
    return ''.join(random.choice(alphabet) for _ in range(length))


def create_alphabet(size: int) -> List[str]:
    """
    Tworzy alfabet o zadanej wielkości

    Args:
        size: liczba liter (1-26)

    Returns:
        Lista liter
    """
    full_alphabet = 'abcdefghijklmnopqrstuvwxyz'
    return list(full_alphabet[:size])


def measure_by_text_length(
        alphabet: List[str],
        pattern_length: int,
        max_text_length: int
) -> Tuple[List[int], List[int], List[int]]:
    """
    Mierzy liczbę porównań w zależności od długości tekstu
    dla algorytmu naiwnego i Sunday'a

    Args:
        alphabet: alfabet używany do generowania tekstu
        pattern_length: długość wzorca
        max_text_length: maksymalna długość tekstu

    Returns:
        Krotka (długości_tekstu, liczby_porównań_naiwny, liczby_porównań_sunday)
    """
    naive_searcher = NaivePatternSearch()
    sunday_searcher = SundayPatternSearch()

    # Wylosuj wzorzec
    pattern = generate_random_string(alphabet, pattern_length)

    text_lengths = []
    naive_comparisons = []
    sunday_comparisons = []

    # Budowanie tekstu
    text = ""
    for _ in range(max_text_length):
        # Dodaj jeden znak
        text += random.choice(alphabet)

        # Wyszukiwanie algorytmem naiwnym
        naive_searcher.naive_algorithm(text, pattern)

        # Wyszukiwanie algorytmem Sunday'a
        sunday_searcher.sunday_algorithm(text, pattern)

        # Zapisanie wyników
        text_lengths.append(len(text))
        naive_comparisons.append(naive_searcher.get_comparisons())
        sunday_comparisons.append(sunday_searcher.get_comparisons())

    return text_lengths, naive_comparisons, sunday_comparisons


def measure_by_pattern_length(
        alphabet: List[str],
        text_length: int,
        max_pattern_length: int
) -> Tuple[List[int], List[int], List[int]]:
    """
    Mierzy liczbę porównań w zależności od długości wzorca
    dla algorytmu naiwnego i Sunday'a

    Args:
        alphabet: alfabet używany do generowania
        text_length: długość tekstu
        max_pattern_length: maksymalna długość wzorca

    Returns:
        Krotka (długości_wzorca, liczby_porównań_naiwny, liczby_porównań_sunday)
    """
    naive_searcher = NaivePatternSearch()
    sunday_searcher = SundayPatternSearch()

    # Wylosuj tekst
    text = generate_random_string(alphabet, text_length)

    pattern_lengths = []
    naive_comparisons = []
    sunday_comparisons = []

    # Stopniowe budowanie wzorca
    pattern = ""
    for _ in range(max_pattern_length):
        # Dodaj jeden znak do wzorca
        pattern += random.choice(alphabet)

        # Wyszukiwanie algorytmem naiwnym
        naive_searcher.naive_algorithm(text, pattern)

        # Wyszukiwanie algorytmem Sunday'a
        sunday_searcher.sunday_algorithm(text, pattern)

        # Zapisanie wyników
        pattern_lengths.append(len(pattern))
        naive_comparisons.append(naive_searcher.get_comparisons())
        sunday_comparisons.append(sunday_searcher.get_comparisons())

    return pattern_lengths, naive_comparisons, sunday_comparisons


def measure_by_alphabet_size(
        max_alphabet_size: int,
        text_length: int,
        pattern_length: int
) -> Tuple[List[int], List[int], List[int]]:
    """
    Mierzy liczbę porównań w zależności od wielkości alfabetu
    dla algorytmu naiwnego i Sunday'a

    Args:
        max_alphabet_size: maksymalna wielkość alfabetu
        text_length: długość tekstu
        pattern_length: długość wzorca

    Returns:
        Krotka (rozmiary_alfabetu, liczby_porównań_naiwny, liczby_porównań_sunday)
    """
    naive_searcher = NaivePatternSearch()
    sunday_searcher = SundayPatternSearch()

    base_alphabet = create_alphabet(26)

    alphabet_sizes = []
    naive_comparisons = []
    sunday_comparisons = []

    for size in range(1, max_alphabet_size + 1):
        # Alfabet o odpowiednim rozmiarze
        alphabet = base_alphabet[:size]

        # Wylosuj tekst i wzorzec
        text = generate_random_string(alphabet, text_length)
        pattern = generate_random_string(alphabet, pattern_length)

        # Wyszukiwanie algorytmem naiwnym
        naive_searcher.naive_algorithm(text, pattern)

        # Wyszukiwanie algorytmem Sunday'a
        sunday_searcher.sunday_algorithm(text, pattern)

        # Zapisanie wyników
        alphabet_sizes.append(size)
        naive_comparisons.append(naive_searcher.get_comparisons())
        sunday_comparisons.append(sunday_searcher.get_comparisons())

    return alphabet_sizes, naive_comparisons, sunday_comparisons


def plot_results():
    """Generuje wszystkie wykresy porównawcze"""

    # Wykres 1: Zależność od długości tekstu
    print("Generowanie wykresu 1: zależność od długości tekstu")
    alphabet = create_alphabet(20)
    text_lengths, naive_comp, sunday_comp = measure_by_text_length(
        alphabet=alphabet,
        pattern_length=5,
        max_text_length=1000
    )

    plt.figure(figsize=(10, 6))
    plt.plot(text_lengths, naive_comp, 'b-', label='Algorytm naiwny', linewidth=2)
    plt.plot(text_lengths, sunday_comp, 'r-', label='Algorytm Sunday\'a', linewidth=2)
    plt.xlabel('Długość tekstu |T|')
    plt.ylabel('Liczba porównań znaków')
    plt.title('Zależność liczby porównań od długości tekstu\n(|W|=5, |A|=20)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    # Wykres 2: Zależność od długości wzorca
    print("Generowanie wykresu 2: zależność od długości wzorca")
    alphabet = create_alphabet(20)
    pattern_lengths, naive_comp, sunday_comp = measure_by_pattern_length(
        alphabet=alphabet,
        text_length=10000,
        max_pattern_length=40
    )

    plt.figure(figsize=(10, 6))
    plt.plot(pattern_lengths, naive_comp, 'b-', label='Algorytm naiwny', linewidth=2)
    plt.plot(pattern_lengths, sunday_comp, 'r-', label='Algorytm Sunday\'a', linewidth=2)
    plt.xlabel('Długość wzorca |W|')
    plt.ylabel('Liczba porównań znaków')
    plt.title('Zależność liczby porównań od długości wzorca\n(|T|=10000, |A|=20)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    # Wykres 3: Zależność od wielkości alfabetu
    print("Generowanie wykresu 3: zależność od wielkości alfabetu")
    alphabet_sizes, naive_comp, sunday_comp = measure_by_alphabet_size(
        max_alphabet_size=20,
        text_length=10000,
        pattern_length=10
    )

    plt.figure(figsize=(10, 6))
    plt.plot(alphabet_sizes, naive_comp, 'b-', label='Algorytm naiwny', linewidth=2)
    plt.plot(alphabet_sizes, sunday_comp, 'r-', label='Algorytm Sunday\'a', linewidth=2)
    plt.xlabel('Wielkość alfabetu |A|')
    plt.ylabel('Liczba porównań znaków')
    plt.title('Zależność liczby porównań od wielkości alfabetu\n(|T|=10000, |W|=10)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    print("Wszystkie wykresy zostały wygenerowane!")


def test_algorithms():
    """Testuje poprawność działania obu algorytmów"""
    naive_searcher = NaivePatternSearch()
    sunday_searcher = SundayPatternSearch()

    # Test 1: Proste wyszukiwanie
    text = "ACBCDABABADB"
    pattern = "ABA"
    naive_result = naive_searcher.naive_algorithm(text, pattern)
    sunday_result = sunday_searcher.sunday_algorithm(text, pattern)

    print(f"Test 1: Wzorzec '{pattern}' w tekście '{text}'")
    print(f"Algorytm naiwny - znalezione pozycje: {naive_result}")
    print(f"Algorytm naiwny - liczba porównań: {naive_searcher.get_comparisons()}")
    print(f"Algorytm Sunday'a - znalezione pozycje: {sunday_result}")
    print(f"Algorytm Sunday'a - liczba porównań: {sunday_searcher.get_comparisons()}")
    print(f"Wyniki zgodne: {naive_result == sunday_result}\n")

    # Test 2: Brak wystąpień
    text = "ABCDEFGH"
    pattern = "XYZ"
    naive_result = naive_searcher.naive_algorithm(text, pattern)
    sunday_result = sunday_searcher.sunday_algorithm(text, pattern)

    print(f"Test 2: Wzorzec '{pattern}' w tekście '{text}'")
    print(f"Algorytm naiwny - znalezione pozycje: {naive_result}")
    print(f"Algorytm naiwny - liczba porównań: {naive_searcher.get_comparisons()}")
    print(f"Algorytm Sunday'a - znalezione pozycje: {sunday_result}")
    print(f"Algorytm Sunday'a - liczba porównań: {sunday_searcher.get_comparisons()}")
    print(f"Wyniki zgodne: {naive_result == sunday_result}\n")

    # Test 3: Wielokrotne wystąpienia
    text = "AAAAAAA"
    pattern = "AA"
    naive_result = naive_searcher.naive_algorithm(text, pattern)
    sunday_result = sunday_searcher.sunday_algorithm(text, pattern)

    print(f"Test 3: Wzorzec '{pattern}' w tekście '{text}'")
    print(f"Algorytm naiwny - znalezione pozycje: {naive_result}")
    print(f"Algorytm naiwny - liczba porównań: {naive_searcher.get_comparisons()}")
    print(f"Algorytm Sunday'a - znalezione pozycje: {sunday_result}")
    print(f"Algorytm Sunday'a - liczba porównań: {sunday_searcher.get_comparisons()}")
    print(f"Wyniki zgodne: {naive_result == sunday_result}\n")


if __name__ == "__main__":
    # Ustawienie ziarna losowości dla powtarzalności wyników
    random.seed(42)

    # Testowanie algorytmów
    print("=== TESTY ALGORYTMÓW ===\n")
    test_algorithms()

    # Generowanie wykresów
    print("=== GENEROWANIE WYKRESÓW ===\n")
    plot_results()