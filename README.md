## Grammar & Spell Checker (Flask)

A simple Flask web app for checking spelling and grammar. Spelling is handled locally via `pyspellchecker` and grammar is checked using the LanguageTool public HTTP API (no Java required).

### Features
- **Spelling correction**: Offline, powered by `pyspellchecker`
- **Grammar checking**: Calls LanguageTool's public API
- **Clean UI**: Bootstrap-styled forms and results

### Tech Stack
- Python 3.9+
- Flask
- pyspellchecker
- LanguageTool (via public HTTP API)

### Project Structure
```
Spell Checker/
├─ app.py
├─ model.py
├─ requirements.txt
└─ templates/
   └─ index.html
```

### Getting Started

#### 1) Clone the repository
```bash
git clone <your-repo-url>.git
cd "Spell Checker"
```

#### 2) Create and activate a virtual environment (Windows PowerShell)
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

On macOS/Linux:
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

Then open `http://127.0.0.1:5000/` in your browser.

### Usage
- Use the first form to correct spelling.
- Use the second form to check grammar.
- The results card shows:
  - Corrected spelling output
  - List of grammar issues with suggested replacements
  - Fully grammar-corrected text (best-effort)

### API Endpoints (for testing)
Although primarily browser-based, you can test endpoints with curl.

- Spell check (form field `text`):
```bash
curl -X POST http://127.0.0.1:5000/spell -d "text=i like maschine learning.appple"
```

- Grammar check (form field `file`):
```bash
curl -X POST http://127.0.0.1:5000/grammar -d "file=i like maschine learning.appple"
```

### Configuration
No environment variables are required. Default language is `en-US` for both spellchecker and grammar.

### Notes and Limitations
- **Internet required for grammar**: Grammar uses the LanguageTool public API (`https://api.languagetool.org/v2/check`).
- **Rate limits**: The public API may enforce rate/size limits. If you see messages like "Grammar service unavailable", try again later or implement a retry/backoff strategy.
- **No Java required**: We use the public API directly. If you prefer fully offline grammar checking, switch to a local LanguageTool server (requires Java) and update the code to call that endpoint instead.

### Troubleshooting
- "Grammar service unavailable: ...": Likely a network issue or rate limit from the public API. Wait and retry.
- Import errors (e.g., `spellchecker` not found): Ensure `pip install -r requirements.txt` ran successfully inside your virtual environment.
- Windows PowerShell execution policy: If activation fails, run PowerShell as Administrator and:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then retry activation.

### How it Works (High-Level)
- `model.py`:
  - `correct_spell(text)`: uses `pyspellchecker` to propose single-word corrections, preserving simple capitalization.
  - `correct_grammar(text)`: calls LanguageTool public API, formats issues with top suggestions.
  - `correct_grammar_text(text)`: applies the first suggestion for each matched issue to produce a best-effort corrected string.
- `app.py` wires these into simple Flask routes and renders `templates/index.html`.

### Contributing
PRs are welcome. For larger changes, please open an issue first to discuss what you’d like to change.

### License
MIT (or your preferred license). Add a `LICENSE` file if needed.
