## Grammar & Spell Checker (Flask)

I built this Flask web app to check spelling (offline) and grammar (via LanguageTool public API) with a simple, clean UI.

### Features
- **Spelling correction**: Offline using `pyspellchecker`
- **Grammar checking**: Uses the LanguageTool public HTTP API (no Java required)
- **Simple UI**: Bootstrap-based forms and results

### Tech Stack
- Python 3.9+
- Flask
- pyspellchecker
- LanguageTool (public API over HTTPS)

### Project Structure
```
Spell Checker/
├─ app.py
├─ model.py
├─ requirements.txt
└─ templates/
   └─ index.html
```

### Setup

#### 1) Get the code
If you are viewing this on GitHub, clone the repository locally:
```bash
git clone <this-repo-url>.git
cd "Spell Checker"
```
(Replace `<this-repo-url>` with the URL of this repository.)

#### 2) Create and activate a virtual environment
Windows PowerShell:
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### 3) Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 4) Run the app
```bash
python app.py
```
Open `http://127.0.0.1:5000/` in your browser.

### Usage
- Use the first form to correct spelling.
- Use the second form to check grammar.
- The results card displays:
  - Spelling-corrected text
  - A list of grammar issues (with suggestions)
  - A fully grammar-corrected text (best-effort)

### Endpoints (optional testing)
- Spell (form field `text`):
```bash
curl -X POST http://127.0.0.1:5000/spell -d "text=i like maschine learning.appple"
```
- Grammar (form field `file`):
```bash
curl -X POST http://127.0.0.1:5000/grammar -d "file=i like maschine learning.appple"
```

### Configuration
- Default language: `en-US`
- No environment variables are required.

### Notes & Limitations
- **Internet required for grammar**: Grammar checks call `https://api.languagetool.org/v2/check`.
- **Rate/size limits**: The public API may throttle or reject large requests. If you see a message like "Grammar service unavailable", wait and retry.
- **No Java needed**: Because this uses the public API. If you prefer a fully offline setup, run a local LanguageTool server (requires Java) and point the requests there.

### Troubleshooting
- Import errors (e.g., `spellchecker`): Ensure you installed deps inside the virtual environment: `pip install -r requirements.txt`.
- PowerShell activation issues: Run PowerShell as Administrator and:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then re-run the activation command.

### How It Works (High-Level)
- `model.py`:
  - `correct_spell(text)`: token-by-token corrections via `pyspellchecker`, preserving basic capitalization.
  - `correct_grammar(text)`: POSTs to LanguageTool public API, formats issues with top suggestions.
  - `correct_grammar_text(text)`: applies first suggestions to produce a best-effort corrected string.
- `app.py`: Flask routes that render `templates/index.html`.

### Author
Created by **Sumit Singh**.


