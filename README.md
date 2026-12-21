# Biblioteka Mądrości

Aplikacja do gromadzenia cytatów, przeglądania kolekcji i losowania jednej myśli. Każdy cytat ma autora i kategorię. Projekt pokazuje dwa zastosowania API. Przeglądarka pobiera cytaty z Django, a Django pobiera aktualną pogodę z zewnętrznego serwisu Open-Meteo.

**Autor** — Paweł Sikora

[Otwórz bibliotekę](https://wisdom.pawelsikoradev.pl/) · [Zobacz JSON z cytatami](https://wisdom.pawelsikoradev.pl/api/quotes/) · [Sprawdź pogodę w Katowicach](https://wisdom.pawelsikoradev.pl/pogoda/?miasto=Katowice)

## Jak sprawdzić działanie projektu

1. Na stronie głównej wybierz **Losuj cytat**. Treść i autor zmieniają się bez przeładowania strony. Losowanie może ponownie wskazać ten sam cytat.
2. Otwórz w przeglądarce narzędzia deweloperskie i kartę **Sieć**. Kliknij ponownie przycisk. W odpowiedzi na żądanie `GET /api/quotes/` zobaczysz listę cytatów w JSON.
3. Na stronie **Aktualna pogoda** wybierz miasto. W adresie pojawi się parametr `miasto`. Zapytanie do Open-Meteo wykonuje serwer Django, więc w przeglądarce zobaczysz żądanie do `/pogoda/`.
4. Po zalogowaniu na konto z odpowiednimi uprawnieniami dodaj własny testowy cytat, zmień jego kategorię i usuń ten wpis. Na lokalnej kopii możesz użyć konta utworzonego podczas instalacji.

## Własne API cytatów

Publiczny odczyt kolekcji jest dostępny pod adresem [GET /api/quotes/](https://wisdom.pawelsikoradev.pl/api/quotes/). Zapytanie nie wymaga logowania ani parametrów.

```bash
curl https://wisdom.pawelsikoradev.pl/api/quotes/
```

Przykładowa odpowiedź z kodem `200 OK` i typem `application/json`

```json
[
  {
    "id": 1,
    "content": "Wiem, że nic nie wiem.",
    "author": "Sokrates",
    "category": "Filozofia"
  }
]
```

Pusta kolekcja daje odpowiedź `[]`. Widok `quotes_api` pobiera z PostgreSQL cztery pola każdego cytatu i zwraca je przez `JsonResponse`. JavaScript w [home.html](wisdom/templates/wisdom/home.html) używa `fetch()`, losuje indeks z otrzymanej listy i wyświetla jeden cytat.

## Zarządzanie cytatami

Interfejs JSON udostępnia odczyt. Dodawanie, edycja i usuwanie odbywają się przez formularze HTML obsługiwane przez Django. Uprawnienia do zapisu sprawdzane są w widokach na serwerze.

| Operacja | Metoda i ścieżka | Wymagane uprawnienie |
| --- | --- | --- |
| Przeglądanie kolekcji | `GET /` | Publiczne |
| Dodawanie | `POST /` | `wisdom.add_quote` |
| Otwarcie edycji i zapis | `GET /edit/<quote_id>/`, `POST /edit/<quote_id>/` | `wisdom.change_quote` |
| Usuwanie | `POST /delete/<quote_id>/` | `wisdom.delete_quote` |

W miejsce `<quote_id>` wstaw numer rekordu, np. `/edit/2/`. Logowanie obsługuje `/logowanie/`, wylogowanie `/wylogowanie/`, a panel administracyjny jest dostępny pod `/admin/` dla uprawnionych osób.

## Zewnętrzne API pogodowe

Pod adresem `/pogoda/` domyślnie wyświetla się Łódź. Dla zapytania `/pogoda/?miasto=Katowice` widok w [weather.py](wisdom/weather.py) odszukuje współrzędne Katowic na liście miast i wysyła je do [Open-Meteo](https://open-meteo.com/en/docs). Z odpowiedzi JSON odczytuje temperaturę, temperaturę odczuwalną, wilgotność, prędkość wiatru i opady. Dane wyświetla szablon `weather.html`. Pobieranie pogody wymaga dostępu serwera do internetu.

## Uruchomienie lokalne na Windows

Projekt powstał w środowisku Python 3.14, Django 6.1.4 i PostgreSQL 18. Do wykonania poniższych kroków potrzebujesz działającej lokalnej usługi PostgreSQL, polecenia `psql` i Pythona. Otwórz pobrany projekt w VS Code i uruchom PowerShell w folderze z plikiem `manage.py`.

### 1. Przygotuj środowisko Pythona

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

Jeśli PowerShell blokuje aktywację, możesz zamiast niej używać `.\\venv\\Scripts\\python.exe` w miejsce `python` we wszystkich kolejnych poleceniach, również przy instalacji bibliotek.

### 2. Załóż lokalną bazę PostgreSQL

Jeśli masz już własną bazę i użytkownika z prawem tworzenia tabel, przejdź do kroku 3. Dla nowej instalacji połącz się z PostgreSQL w PowerShellu.

```powershell
psql -h localhost -U postgres -d postgres
```

W konsoli PostgreSQL wykonaj kolejno poniższe polecenia. Po wpisaniu `\\password wisdom_user` ustaw lokalne hasło użytkownika aplikacji i potwierdź je.

```sql
CREATE USER wisdom_user;
\\password wisdom_user
CREATE DATABASE wisdom_db OWNER wisdom_user;
\\q
```

### 3. Ustaw zmienne środowiskowe

W PowerShellu utwórz lokalny plik `.env` obok `manage.py`, o ile jeszcze go nie masz. Drugie polecenie wygeneruje losowy klucz Django.

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

W pliku `.env` wpisz po znaku `=` dwie wartości.

- `DJANGO_SECRET_KEY` — klucz wygenerowany w poprzednim kroku.
- `DB_PASSWORD` — hasło ustawione dla `wisdom_user`.

Jeśli wybrano inną bazę, konto lub port, popraw odpowiednie pola w `.env`. Ustawienie `DJANGO_DEBUG=True` służy wyłącznie do pracy lokalnej. Do repozytorium dodawaj tylko pusty wzór [.env.example](.env.example).

### 4. Utwórz tabele i uruchom stronę

```powershell
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Polecenie `createsuperuser` tworzy lokalne konto do testowania zapisu. Można je pominąć przy samym odczycie. Otwórz [stronę lokalną](http://127.0.0.1:8000/) i [lokalne API](http://127.0.0.1:8000/api/quotes/). Nowa baza nie zawiera cytatów z publicznej strony. Zaloguj się i dodaj dwa cytaty, aby sprawdzić losowanie. Serwer zatrzymasz skrótem Ctrl+C.

Przy następnym uruchomieniu w nowym terminalu wystarczy aktywować środowisko i wykonać `python manage.py runserver`, jeżeli PostgreSQL działa i kod się nie zmienił.

## Gdzie znaleźć kod

| Plik lub katalog | Odpowiedzialność |
| --- | --- |
| [config/urls.py](config/urls.py) | Powiązanie adresów z widokami |
| [config/settings.py](config/settings.py) | Konfiguracja Django i połączenia z bazą |
| [wisdom/models.py](wisdom/models.py) | Model Quote i jego pola |
| [wisdom/views.py](wisdom/views.py) | Odczyt i zapis cytatów, uprawnienia oraz odpowiedź JSON |
| [wisdom/weather.py](wisdom/weather.py) | Pobieranie danych pogodowych |
| [wisdom/templates/wisdom/](wisdom/templates/wisdom/) | Szablony HTML i obsługa losowania |
| [wisdom/static/wisdom/](wisdom/static/wisdom/) | Style Tailwind CSS i grafika |
| [requirements.txt](requirements.txt) | Wersje bibliotek Pythona |

## Wdrożenie na OVH

Na serwerze Debian działają trzy usługi opisane w [compose.yaml](compose.yaml). Nginx przyjmuje żądania HTTPS, udostępnia pliki statyczne i przekazuje żądania aplikacji do Gunicorna. Gunicorn uruchamia Django, które łączy się z PostgreSQL przez nazwę usługi `db`. Wolumen `postgres_data` przechowuje dane bazy.

[Dockerfile](Dockerfile) opisuje budowę backendu, a [nginx/default.conf](nginx/default.conf) zawiera konfigurację serwera WWW. Wdrożenie korzysta z certyfikatu Let's Encrypt dla domeny projektu.

Konfiguracja serwerowa wymaga osobnego pliku `.env` z wartościami `DJANGO_SECRET_KEY`, `POSTGRES_PASSWORD` dla administratora bazy i `DB_PASSWORD` dla konta aplikacji. Na nowym serwerze trzeba także przygotować użytkownika bazy i jego uprawnienia, wykonać migracje, zebrać pliki statyczne i skonfigurować certyfikat. Lokalny wzór `.env.example` jest przeznaczony do instrukcji na Windows. Dane dostępowe i kopia bazy produkcyjnej pozostają poza repozytorium.
