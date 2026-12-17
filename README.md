# SmartStudy
An AI Agent for Personalized Exam Preparation

## Run locally
Use Python 3.12. Open a terminal in the extracted folder containing app.py.

macOS or Linux
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run app.py
```
Windows PowerShell
```
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe -m streamlit run app.py
```

## Reproduce the demo
Open a fresh session. Networks.pdf loads automatically. Try "What is packet switching?", "What is DNS?", and "What is photosynthesis?". Enter "Make a quiz". Choose Bandwidth, TCP, Circuit switching for a score of 2/3. Open Review mistakes and start a New quiz. Latency appears first. For a different document, upload a selectable-text PDF with at least four clear definitions on separate lines. English definitions work best. Keep files under 10 MB and 80 pages. Use trusted documents only.

## Design
app.py handles Streamlit forms and session state. engine.py handles PDF extraction, lexical search, keyword routing, quiz generation, grading and optional generation. The latest missed terms are prioritized on retry. There is no permanent storage of scores. A new session resets progress. Tests use the included PDF. tests.txt records the local run.

## Optional AI generation
Set OPENAI_API_KEY in your local process environment before starting Streamlit. OPENAI_MODEL can override gpt-4.1-mini. Never commit credentials. Enable OpenAI answers in the sidebar to send questions and up to three passages to the Responses API. API costs may apply. Only share materials you have permission to send. Verify answers against the source. Without a key the app displays matching text. Live generation was not evaluated. The quiz and routing tools use local rules in both modes.

## Limitations
Scans need OCR before upload. Line breaks may split passages. Synonyms may be missed. Distractors and masked words can be ambiguous. This prototype is intended for local classroom demonstrations.
