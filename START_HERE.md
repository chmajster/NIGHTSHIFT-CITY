# Projekt NIGHTSHIFT CITY — pakiet autonomicznej produkcji

Pakiet nie zawiera gotowej gry ani plików Unreal Engine. Zawiera komplet instrukcji, plan, kryteria odbioru oraz działające narzędzie koordynacji i wznawiania pracy agentów. Projekt ma być oryginalnym symulatorem otwartego miasta z akcją, swobodą poruszania się i wiarygodną fizyką. Nie kopiujemy żadnej konkretnej gry, mapy, postaci, interfejsu ani zasobów.

## Uruchomienie

1. Rozpakuj zawartość ZIP do katalogu głównego repozytorium (pamiętaj o ukrytym katalogu `.game-agents`). Jeśli istnieje `AGENTS.md`, połącz jego instrukcje z dostarczonym plikiem zamiast nadpisywać. Nie usuwaj istniejących plików projektu.
2. Przygotuj Git, Python 3.10+ oraz zainstalowany Unreal Engine 5 z odpowiednim kompilatorem C++. Nie zakładaj konkretnej wersji UE: agent musi wykryć ją w środowisku. Na pustym repo utwórz pierwszy commit. Pierwsze uruchomienie nie wymaga uruchamiania edytora przez człowieka, jeżeli silnik i narzędzia są dostępne.
3. Zacommituj pakiet na bieżącej gałęzi integracyjnej. W katalogu głównym uruchom:

   `python .game-agents/tools/agentctl.py init`

   `python .game-agents/tools/agentctl.py status`

4. W VS Code/Codex albo innym agencie z dostępem do terminala i repo wklej instrukcję z `.game-agents/prompts/00_ORCHESTRATOR.md` lub jedno polecenie:

   > Przeczytaj AGENTS.md i .game-agents/prompts/00_ORCHESTRATOR.md. Wykonaj je od początku. Zainicjuj rejestr zadań, wykryj środowisko, uruchom dostępnych agentów specjalistycznych, wybieraj gotowe zadania, testuj, dokumentuj i integruj. Po każdym etapie aktualizuj trwały dziennik. Nie kończ na samym planie.

5. Gdy platforma nie potrafi uruchamiać podagentów, użyj jednego agenta — pełni role kolejno. Można dać osobnym instancjom LLM instrukcję z `01_WORKER.md`, nadawać każdej unikatowy identyfikator i przypisywać gotowe zadania. Nie uruchamiaj niezależnych agentów na jednym katalogu roboczym.
6. W nowej sesji wklej: „Przeczytaj AGENTS.md i .game-agents/prompts/02_RESUME.md. Wznów projekt na podstawie dziennika, gałęzi i plików, bez ponownego rozpoczynania ukończonych etapów”.

## Decyzje startowe

- PC Windows jako pierwsza platforma; konsole dopiero po stabilizacji i uzyskaniu odpowiednich SDK.
- Unreal Engine 5, C++ dla systemów, Blueprint do konfiguracji i prototypów, Chaos jako punkt wyjścia dla pojazdów i dynamiki.
- Pierwszy cel: grywalny pionowy wycinek fikcyjnej dzielnicy, jeden pojazd, pieszy gracz, ruch uliczny, piesi, pogoda, zadanie i zapis gry. Dalsza rozbudowa etapami.
- Realizm jest mierzony i kalibrowany, nie obietnicą fotorealizmu ani symulacją wszystkich obiektów na świecie.
- Nazwa robocza, sceneria, target sprzętowy i parametry fizyki są decyzjami domyślnymi; zapisuj ich zmiany w ADR.

## Ważne zasady

Pakiet nie jest procesem, który sam uruchamia modele. Autonomia zależy od funkcji hosta, dostępu do plików, terminala, limitów sesji i kompilatora. Współbieżna koordynacja narzędziem agentctl dotyczy worktree jednego lokalnego repozytorium. Nie udostępniaj niezależnym maszynom prawa do samodzielnego przejmowania pracy; w środowisku zdalnym potrzebny jest wspólny koordynator.

Szczegóły protokołu: `.game-agents/specs/07_WORKFLOW.md`. Plan: `.game-agents/tasks.json`. Projekt nie kończy się dopóki kryteria odbioru danego wydania i weryfikacja integracji nie są spełnione.
