<<<<<<< HEAD
# YojnaAI - Government Schemes Discovery Platform

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open browser
```
http://localhost:5000
```

## Features
- AI-powered search in Hindi & English
- Voice search (Web Speech API)
- 12 government schemes across 8 categories
- User profile for personalized results
- AI explanation in Hindi/English with text-to-speech
- One-click apply links to official portals
- Category-wise filtering

## Tech Stack
- **Frontend**: HTML5 + CSS3 + Bootstrap 5 + Vanilla JS
- **Backend**: Python Flask
- **AI**: Google Gemini 2.0 Flash API
- **Voice**: Web Speech API (browser built-in)
- **Database**: In-memory (schemes embedded in app.py)

## API Endpoints
- `POST /api/search` - Search schemes with AI response
- `POST /api/explain` - Get AI explanation for a scheme
- `GET /api/schemes/all?category=` - List all/filtered schemes
- `GET /api/scheme/<id>` - Get scheme detail
- `GET /api/categories` - Get all categories with counts

## Notes
- Voice search works in Chrome/Edge (best support)
- Text-to-speech reads AI explanations aloud
- No database setup needed - all data is in app.py
=======
# Sahayk-AI
>>>>>>> 2ae77b9f8e3324cd504a4895ffe1a29d58fe5e02
