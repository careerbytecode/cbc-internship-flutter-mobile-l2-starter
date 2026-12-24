# Day 6: Deep links and navigation

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day6.png)

> How: open Day 6 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day6.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- /bookings/42 opens booking 42
- Patterns turn links into screens
- A bad link is Not found, never a crash

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-flutter-mobile-l2` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-flutter-mobile-l2.git` (first time only), then `%cd cbc-internship-flutter-mobile-l2` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-06` (it is fine if it is already there).
3. Make the file `day-06/router.dart`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-06/router.dart =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/router.dart`. Colab: start a new cell with the line `%%writefile day-06/router.dart`, paste the script under it and run the cell.
4. Make the file `day-06/router_screen.dart`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-06/router_screen.dart =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/router_screen.dart`. Colab: start a new cell with the line `%%writefile day-06/router_screen.dart`, paste the script under it and run the cell.
5. Make the file `day-06/run.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-06/run.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/run.py`. Colab: start a new cell with the line `%%writefile day-06/run.py`, paste the script under it and run the cell.
6. Run day-06/router_screen.dart in DartPad: tap a booking, then Back.
7. Run it from the repo folder: `python day-06/run.py`. Colab: `!python day-06/run.py`.
8. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day6.png`.
9. Open your Level 2 repo in GitHub Codespaces or VS Code and pull the latest files (`git pull`).
10. Make day-06/router.dart, day-06/router_screen.dart and day-06/run.py, then run: `python day-06/run.py`
11. Finish `day-06/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day6.png` and add the line `![output](output_day6.png)`.
12. Save it on GitHub: `git add .` then `git commit -m "Day 6: Deep links and navigation"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
13. Open https://github.com/<your-username>/cbc-internship-flutter-mobile-l2/tree/main/day-06 and check your files are there. Copy that address, paste it in the Day 6 box below and press Send. Day 7 opens at once.
14. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-flutter-mobile-l2` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Open the right screen from any link.

## Run
```
python day-06/run.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
