# AGENTS.md — NIGHTSHIFT CITY

## Misja
Buduj oryginalną grę akcji w otwartym mieście z wiarygodną symulacją pojazdów, postaci, NPC, ruchu drogowego, pogody, powierzchni i czasu. Nie odtwarzaj konkretnej istniejącej gry, jej zasobów ani interfejsu. Realizuj etapami, stale utrzymuj uruchamialną wersję.

## Obowiązkowy start każdej sesji
1. Odczytaj START_HERE.md, .game-agents/prompts/00_ORCHESTRATOR.md i .game-agents/specs/07_WORKFLOW.md; przy wznawianiu także 02_RESUME.md.
2. Sprawdź bieżący katalog, git status, gałąź, aktualne commity i narzędzia. Uruchom agentctl init (idempotentne), status i next. Przejrzyj show TASK. Nie zaczynaj zadania bez claim.
3. Przeczytaj .game-agents/specs/00_VISION.md, 01_ARCHITECTURE.md, odpowiedni prompt specjalistyczny i specyfikacje wymienione w task; przeczytaj aktualne ADR i istniejące testy. Istniejące ustalenia projektu mają pierwszeństwo, o ile nie kolidują z prawami, bezpieczeństwem i celem.
4. Najpierw działaj, nie generuj wyłącznie planu. W razie braku faktycznej możliwości wykonania udokumentuj blocker i następny krok; wykonuj niezależne zadania.

## Obowiązkowe podczas pracy
- Pracuj w unikalnym worktree/gałęzi. Nie dotykaj plików innej aktywnej roli; koordynator uzgadnia konflikty interesów.
- Przed zmianą zapisz zdarzenie progress z konkretnym planem i kolejnym krokiem. Zapisuj postęp po każdym znaczącym działaniu lub maksymalnie co 10 min (krótszy z tych okresów); także przed i po długim buildzie, testach, commicie i przy przerwaniu. Nie twierdź, że rejestr działa poza aktywnym procesem.
- Małe zmiany, małe commity, testy, dowody. Nigdy nie oznaczaj jako wykonane rzeczy, której nie zbudowano lub nie zweryfikowano. Jeżeli w CI nie ma silnika, jawnie oznacz brak testu runtime.
- Brak fałszywych testów; nie wyłączaj asercji i gate'ów. Nie zastępuj rzeczywistej fizyki atrapą bez jasnego statusu prototypu.
- Nie wykonuj destrukcyjnych poleceń Git, nie usuwaj pracy innych osób, nie wypychaj do zewnętrznych usług bez zgody, nie publikuj sekretów. Nie pobieraj płatnych zasobów ani nie kupuj licencji samodzielnie.
- Zasoby binarne tylko oryginalne, prawidłowo licencjonowane lub wygenerowane; sprawdzaj źródło i wpisuj manifest. Nie kompiluj przy użyciu wymyślonych API; potwierdzaj w lokalnym silniku.
- Zapisuj stan kontekstowy przy pomocy agentctl. Każdy worker musi zakończyć etap poleceniem submit/pause/block. Koordynator sprawdza dowody, integruje, dopiero potem approve. Review jest obowiązkowe.
- Jeśli istnieje więcej szczegółowych instrukcji repozytorium, stosuj je we właściwych podkatalogach. Nie nadpisuj istniejących ustawień bez uzasadnienia.
