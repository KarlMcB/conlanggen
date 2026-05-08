# ConlangGen - Constructed Language Generator

## Project Overview

A Python-based constructed language (conlang) generator based on the Vulgarlang model. Features both CLI and web interfaces.

## Directory Structure

```
conlang_web/
├── app.py                 # Flask web application
├── static/
│   ├── css/style.css      # Main stylesheet
│   └── js/app.js          # Frontend JavaScript
├── templates/
│   ├── index.html         # Main page template
│   └── export.html        # HTML export template
│
# Core modules (copy from conlang_generator/):
├── __init__.py
├── ipa_data.py            # IPA phoneme database + 26 language presets
├── phonology.py           # Phoneme selection, syllable structure, sound changes
├── vocabulary.py          # Word generation with spelling rules
├── grammar.py             # Word order, genders, cases, pronouns, verb conjugation
├── word_list.py           # ~500 English base vocabulary
├── latex_output.py        # LaTeX document generation (optional for web)
├── config.py              # Save/load JSON configurations
└── CLAUDE.md              # This file
```

## Tech Stack

- **Backend**: Python 3.9+, Flask
- **Frontend**: Vanilla JavaScript, CSS (no frameworks)
- **No database**: Languages stored in memory (can add SQLite/Redis later)

## Running Locally

```bash
# Install Flask
pip install flask

# Run the development server
python app.py

# Open http://localhost:5000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Main page |
| GET | `/api/presets` | List language presets |
| GET | `/api/ipa-chart` | Full IPA inventory |
| POST | `/api/generate` | Generate new language |
| GET | `/api/language/<id>/words` | Get all words |
| GET | `/api/language/<id>/export/json` | Export as JSON |
| GET | `/api/language/<id>/export/html` | Export as HTML |
| POST | `/api/translate` | Translate a word |

## Key Features

1. **Phonology Generation**
   - 26 language presets (Arabic, Japanese, German, etc.)
   - Custom phoneme selection via IPA picker
   - Random generation with frequency controls
   - Diphthongs, long vowels, tones

2. **Grammar Generation**
   - Word order (SVO, SOV, VSO, etc.)
   - Noun genders and cases
   - Pronoun paradigms
   - Verb conjugation

3. **Vocabulary**
   - ~500 base English words
   - Automatic syllable-based word generation
   - Derivational affixes
   - Real-time word translation

4. **Export**
   - JSON (for reimporting)
   - HTML (printable document)
   - LaTeX (professional typesetting)

## Development Notes

- macOS environment (zsh shell)
- User prefers minimal frameworks
- Core modules are shared between CLI and web
- Web interface should mirror Vulgarlang's UI patterns

## Next Steps / TODO

- [ ] Add PDF export (using WeasyPrint or similar)
- [ ] Persistent storage (SQLite)
- [ ] User accounts / saved languages
- [ ] Sound change rule editor
- [ ] Sample sentence generator
- [ ] IPA audio playback
- [ ] Dark mode support
