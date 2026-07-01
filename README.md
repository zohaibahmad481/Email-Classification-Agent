# Email Classification Agent

Email Classification Agent is an AI-powered inbox management project built with a real machine-learning backend and a modern browser dashboard. It classifies emails into categories such as work, finance, promotion, social, updates, spam, and other, then lets users organize messages with drag-and-drop folders and check live email content instantly.

## Features

- Real ML backend using Flask and scikit-learn
- Live email classification from sender, subject, and body
- Animated login and dashboard UI
- Drag-and-drop folder organization for classified emails
- Confidence scoring and category summaries
- Browser-based frontend built with HTML, CSS, and JavaScript
- CORS support for frontend-backend communication

## Tech Stack

- Python
- Flask
- Flask-CORS
- scikit-learn
- HTML5
- CSS3
- JavaScript

## Project Structure

- `Email Classification Agent.py` - Flask backend and ML classifier
- `Email Classification Agent.html` - frontend dashboard and live email checker

## How It Works

The backend trains a small text classifier with `TfidfVectorizer` and `MultinomialNB`. When an email is submitted, the app combines the subject, body, and sender, predicts a category, and returns a confidence score.

The frontend provides:

- a login screen
- a dashboard with animated panels
- a live email checker
- drag-and-drop folder cards for organizing messages

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/email-classification-agent.git
cd email-classification-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install flask flask-cors scikit-learn
```

## Run the Project

Start the backend server:

```bash
python "Email Classification Agent.py"
```

Then open:

```text
http://127.0.0.1:5000/
```

## API Endpoints

### `GET /`

Serves the frontend dashboard.

### `GET /api/health`

Returns a simple health check.

Example response:

```json
{
  "status": "ok"
}
```

### `POST /api/classify`

Classifies one or more emails.

Example request:

```json
{
  "emails": [
    {
      "subject": "Project review tomorrow",
      "body": "Please join the meeting at 10 AM.",
      "sender": "hr@company.com"
    }
  ]
}
```

Example response:

```json
{
  "grouped": {
    "work": [],
    "finance": [],
    "promotion": [],
    "social": [],
    "updates": [],
    "spam": [],
    "other": []
  },
  "relevantCount": 1,
  "ignoredCount": 0,
  "totalCount": 1,
  "relevanceScore": 100
}
```

## Categories

- work
- finance
- promotion
- social
- updates
- spam
- other

## Live Email Checker

The dashboard includes a live email checker where users can paste:

- sender email
- subject line
- email body

The backend returns the predicted category, confidence, and relevance status in real time.

## Drag and Drop Workflow

Emails can be dragged into category folders on the dashboard. This provides a visual workflow for inbox sorting and makes it easy to manually move items after classification.

## Future Improvements

- connect to a real inbox provider such as Gmail or Outlook
- add authentication and user sessions
- save classified emails in a database
- replace the demo model with a larger trained dataset or external AI API
- export classification history and reports

## Screenshots

Add project screenshots here after uploading to GitHub.

## License

Add your preferred license before publishing if you want to share the project publicly.

## Author

Created as an AI-powered email classification and inbox management demo.