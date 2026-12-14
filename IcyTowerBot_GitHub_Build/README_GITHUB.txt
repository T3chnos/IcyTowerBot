ICY TOWER BOT — automatyczne budowanie EXE przez GitHub

Nie potrzebujesz Pythona na swoim komputerze. GitHub zbuduje EXE w chmurze.

KROKI:
1. Zaloguj się na https://github.com
2. Kliknij + (prawy górny róg) -> New repository.
3. Nazwij repozytorium: IcyTowerBot. Ustaw Public albo Private i kliknij Create repository.
4. Na stronie repozytorium wybierz Add file -> Upload files.
5. Rozpakuj ten ZIP na komputerze i przeciągnij CAŁĄ jego zawartość do okna GitHuba.
   Ważne: dodaj też ukryty folder .github (w nim jest workflow build.yml).
6. Kliknij Commit changes.
7. Wejdź w zakładkę Actions. Otwórz workflow "Build Windows EXE".
8. Po zakończeniu zielonym statusem otwórz wykonany workflow i pobierz artifact
   "IcyTowerBot-Windows". W środku będzie IcyTowerBot.exe.

UWAGA:
- Ten prototyp nie gwarantuje 1000 platform; wykrywanie postaci i skoki są heurystyczne.
- Do obsługi wirtualnego pada może być potrzebny sterownik ViGEmBus.
- Windows może wyświetlić ostrzeżenie dla samodzielnie zbudowanego EXE.
- Kod wysyła sterowanie przez wirtualny kontroler Xbox; sprawdź, czy gra go widzi.
- F6 start/pauza, F8 awaryjne zatrzymanie, ESC zamyka program.
