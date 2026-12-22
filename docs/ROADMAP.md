# Roadmap projektu (dokument roboczy, po polsku)

Zasada pracy: Ty piszesz kod, Claude opisuje zadania i robi code review.
Po każdym etapie: commit z sensownym opisem. Najlepiej jeden etap = jeden lub kilka małych commitów.

Budżet: ok. tydzień, 5-6 sesji po 2-3 h.

---

## Etap 1. Setup (sesja 1)

Zadania:
1. Zainstaluj Docker Desktop i Pythona 3.11+.
2. `git init` w folderze projektu, pierwszy commit (bez `.env`).
3. Utwórz `.env` według README (sekret wygeneruj `openssl rand -hex 32`).
4. `docker compose up -d`, wejdź na http://localhost:3456 i ręcznie zarejestruj użytkownika, poklikaj aplikację.
5. `make install` (venv, zależności, przeglądarka Chromium).
6. Napisz pierwszy test `tests/ui/test_smoke.py`: otwarcie strony logowania i sprawdzenie, że widoczny jest formularz.
7. Po instalacji przypnij wersje w `requirements.txt` (`pip freeze`) oraz tag obrazu w `.env` (`VIKUNJA_VERSION`).

Kryteria akceptacji:
- `pytest -m smoke` przechodzi na czystym środowisku.
- `docker compose down -v && docker compose up -d` daje czystą aplikację, a test nadal przechodzi.
- W repo nie ma `.env` ani sekretów.

Jeśli kontener nie startuje, zacznij od `docker compose logs vikunja`. Plik compose nie był uruchamiany przy tworzeniu, więc mogą być potrzebne drobne poprawki. To normalna część zadania.

## Etap 2. Fundament (sesja 2)

Zadania:
1. `api_client/`: klasa klienta API (rejestracja, logowanie, tworzenie projektu i zadania, usuwanie). Endpointy sprawdź w dokumentacji API Vikunji (Swagger pod `http://localhost:3456/api/v1/docs`).
2. `utils/`: generator losowych użytkowników (unikalny login i hasło generowane w teście, nic na sztywno).
3. `tests/conftest.py`: fixtures
   - `api` (klient API),
   - `user` (nowy użytkownik utworzony przez API),
   - `logged_in_page` (kontekst przeglądarki zalogowany przez `storage_state` lub token, bez klikania formularza).
4. `pages/`: Page Objects dla logowania, listy projektów, widoku projektu.
5. Konfiguracja środowiska z `.env` przez `python-dotenv`.

Kryteria akceptacji:
- Żaden test (poza testami samego logowania) nie loguje się przez UI.
- Testy są niezależne i przechodzą w dowolnej kolejności oraz równolegle (`pytest -n 4`).
- Brak `time.sleep` i `wait_for_timeout`.

## Etap 3. Testy (sesje 3-4)

Zakres:
- Auth: rejestracja, logowanie, błędne dane, wylogowanie.
- Projekty: CRUD, archiwizacja.
- Zadania: CRUD, termin, priorytet, etykiety, oznaczenie jako ukończone, wyszukiwanie i filtry.
- Kanban: przeciąganie zadania między kolumnami.
- Współdzielenie: drugi użytkownik z uprawnieniem do odczytu lub zapisu (dwa konteksty przeglądarki).
- API: kontrakt (status, schemat odpowiedzi), przypadki negatywne (401, 403, 404, walidacja).
- Hybryda: dane przez API, asercje w UI.

Kryteria akceptacji:
- Min. ok. 25-30 sensownych testów, rozdzielonych na `ui`, `api`, `hybrid`.
- Każdy test ma marker (`smoke` lub `regression` oraz `ui` lub `api`).
- Testy mają czytelne nazwy opisujące zachowanie, nie implementację.

## Etap 4. Techniki dodatkowe (sesja 5)

Zadania:
1. Mockowanie sieci (`page.route`): np. symulacja błędu 500 przy zapisie zadania i sprawdzenie komunikatu w UI.
2. Dostępność: test `axe` dla 2-3 kluczowych widoków.
3. Trace, screenshot i video przy porażce są już włączone w `pyproject.toml`. Sprawdź, że działają, i opisz w README jak otworzyć trace (`playwright show-trace`).
4. Zadbaj o brak flaky testów: uruchom całość 10 razy (`pytest --count` lub pętla) i napraw niestabilne.

## Etap 5. CI (sesja 5-6)

Zadania:
1. Workflow GitHub Actions w `.github/workflows/`: uruchomienie Vikunji (service container lub `docker compose`), instalacja zależności i Chromium, `pytest -n auto`.
2. Osobny job lub krok dla `smoke` przy każdym pushu, pełna regresja na `main` i według harmonogramu.
3. Artefakty: `report.html` i katalog `test-results/` (trace) przy porażce.
4. Badge statusu w README.
5. Lint (`ruff`) jako osobny krok.

Kryteria akceptacji:
- Zielony przebieg na czystym forku/repo.
- Raport i trace dostępne jako artefakty.

## Etap 6. Polish (sesja 6)

Zadania:
1. README po angielsku: opis projektu, strategia testów, struktura, jak uruchomić, decyzje projektowe (dlaczego API do przygotowania danych, dlaczego fixtures, dlaczego dane losowe), znane ograniczenia.
2. Zrzut ekranu lub fragment raportu w README.
3. Przegląd repo: martwy kod, nazwy, `ruff format`, brak sekretów w historii.
4. Usuń ten plik lub przenieś do `docs/` jako notatki. Do publicznego repo nadaje się raczej README.

## Pytania, które możesz dostać na rozmowie (przygotuj odpowiedzi)

- Dlaczego dane testowe tworzysz przez API, a nie przez UI?
- Jak zapewniasz niezależność testów i jak radzisz sobie z flaky testami?
- Dlaczego te lokatory? Czemu `get_by_role` zamiast CSS/XPath?
- Co testujesz na UI, a co tylko na API i dlaczego (piramida testów)?
- Jak skalujesz uruchomienia (xdist, sharding w CI)?
