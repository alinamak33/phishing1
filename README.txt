Demo phishing-simulation project (educational).
IMPORTANT: Only use this in an isolated lab or with explicit written consent from participants/owners.
Do NOT target the public or systems you don't own.

Files:
- app.py : Flask application (demo).
- templates/login.html : Simulated login page (shows clear simulation warning).
- templates/results.html : Simple results page showing hashed submissions.
- data/ : Directory where submissions.csv will be created.

Run on Windows:
1. Install Python 3.10+ and add to PATH: https://www.python.org/downloads/
2. Open PowerShell in this project folder.
3. Create virtual environment and install Flask:
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install --upgrade pip
   pip install flask
4. Run:
   python app.py
5. Open http://127.0.0.1:5000/ in your browser.

Ethics & legal:
- Get written permission before testing people or systems.
- Do not collect real credentials. This demo hashes inputs and stores only non-reversible hashes.
- Debrief participants and provide training after the exercise.
- Delete logs and data after the project ends.

If you want, I can:
- Add an admin dashboard, charts, or CSV exports.
- Package alternatives (e.g., Node.js version) or create a PowerShell launcher for Windows.
