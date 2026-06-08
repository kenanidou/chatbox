# Claude Chatbox 🤖

Απλό chatbox που επικοινωνεί με το Claude API μέσω Flask backend.

## Δομή project

```
chatbox/
├── app.py              # Flask backend
├── requirements.txt    # Dependencies
├── templates/
│   └── index.html      # Frontend UI
└── README.md
```

## Εγκατάσταση

```bash
# 1. Δημιουργία virtual environment (προαιρετικό αλλά συνιστάται)
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# 2. Εγκατάσταση dependencies
pip install -r requirements.txt

# 3. Εκκίνηση server
python app.py
```

## Χρήση

1. Ανοίξτε το browser στο `http://localhost:5000`
2. Εισάγετε το Anthropic API key σας (ξεκινά με `sk-ant-...`)
3. Γράψτε το μήνυμά σας και πατήστε Enter

## API Endpoints

- `GET /` — Το frontend UI
- `POST /api/chat` — Αποστολή μηνύματος
  - Body: `{ "api_key": "sk-ant-...", "message": "Γεια σου!" }`
- `POST /api/clear` — Καθαρισμός ιστορικού

## Σημειώσεις

- Το ιστορικό αποθηκεύεται στη μνήμη (in-memory) — χάνεται αν γίνει restart ο server
- Κάθε browser session έχει ξεχωριστό ιστορικό
- Το API key **δεν αποθηκεύεται** στον server — αποστέλλεται με κάθε request
