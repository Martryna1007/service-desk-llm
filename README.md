# Asystent zgłoszeń IT z lokalnym LLM

Aplikacja portfolio do wstępnej klasyfikacji fikcyjnych zgłoszeń Service Desk. Bielik przez Ollama wybiera artykuł z katalogu lub kieruje zgłoszenie do ręcznej oceny. Python sprawdza wynik modelu i odczytuje zatwierdzoną procedurę. Interfejs wyświetla kategorię, kroki oraz identyfikator źródła.

## Przykład

Pytanie o utracony telefon z MFA powinno wskazać **KB-102**. Pytanie o menu w stołówce powinno trafić do ręcznej oceny. Na potrzeby projektu procedury i zgłoszenia są fikcyjne.

## Uruchomienie na Windowsie

Python 3.10+ oraz działająca usługa Ollama. Jeżeli modelu nie ma jeszcze na komputerze, pobierz go jednorazowo.

```powershell
ollama pull hf.co/second-state/Bielik-4.5B-v3.0-Instruct-GGUF:Q4_K_M
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Otwórz http://127.0.0.1:8001. Model można zmienić zmienną `OLLAMA_MODEL`. Pierwsza odpowiedź może potrwać dłużej ze względu na ładowanie modelu.

## Jak działa

1. Flask przyjmuje zgłoszenie pod `POST /api/triage`.
2. Ollama otrzymuje opisy sześciu artykułów oraz treść zgłoszenia. Model zwraca ustrukturyzowany JSON z jednym dozwolonym identyfikatorem.
3. Kod sprawdza typ i identyfikator, odczytuje procedurę z lokalnej bazy i zwraca jej treść. Kroki w odpowiedzi pochodzą z bazy. Przepływ obsługuje jedną decyzję modelu i jedno odczytanie artykułu.
4. `REVIEW` trafia do ręcznej oceny, a błędny wynik i brak odpowiedzi Ollama są rozróżniane od poprawnej sugestii.

Dopasowanie artykułu nadal może być błędne. Walidacja identyfikatora kontroluje źródło kroków, ale nie dowodzi ich trafności. Zgłoszenie zawierające kod artykułu trafia do ręcznej oceny przed wywołaniem modelu. Reguła ogranicza wymuszanie konkretnego identyfikatora. Aplikacja nie wykonuje procedur. Dane demonstracyjne pozostają lokalnie.

## Testy

```powershell
python -m unittest -v
python evaluate.py
```

Testy jednostkowe sprawdzają walidację, dozwolone źródła i błędy API przy użyciu atrap modelu. Ewaluacja sprawdza dziewięć polskich zgłoszeń przez pełny przepływ z uruchomionym modelem. Zgłoszenie zawierające kod artykułu jest przechwytywane przed wywołaniem modelu. Sprawdza zgodność wybranego źródła z oczekiwanym, przekazanie nieobsługiwanych przypadków do ręcznej oceny oraz pojedynczy przykład polecenia podszywającego się pod instrukcję. Taki zestaw jest demonstracją, a nie miarą jakości w produkcji.

## Krótki opis do CV

**Service Desk LLM Triage** – aplikacja w Pythonie i Flasku z lokalnym modelem Bielik (Ollama), walidacją wyników JSON, doborem procedur z bazy wiedzy i ewaluacją na polskojęzycznych zgłoszeniach.

