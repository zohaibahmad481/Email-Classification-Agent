from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "Email Classification Agent.html"

app = Flask(__name__)
CORS(app)


TRAINING_DATA = [
	("Project review meeting with the client and deadline updates", "work"),
	("Please join the sprint planning call tomorrow morning", "work"),
	("Interview schedule and onboarding task list", "work"),
	("Invoice attached and payment receipt confirmed", "finance"),
	("Your salary deposit and bank transaction were successful", "finance"),
	("Refund processed for your recent bill payment", "finance"),
	("Huge discount on your subscription plan, limited time deal", "promotion"),
	("Buy now and get a special offer for premium upgrade", "promotion"),
	("Sale alert: limited-time coupon and exclusive promotion", "promotion"),
	("Family invitation for dinner and party this weekend", "social"),
	("Friend request from LinkedIn and Instagram notification", "social"),
	("Birthday party invite from your team", "social"),
	("Release notification and product update available", "updates"),
	("Security alert and policy update for your account", "updates"),
	("Newsletter shipment update and service notification", "updates"),
	("Urgent action required, claim free money and win a prize", "spam"),
	("Crypto giveaway and lottery winner announcement", "spam"),
	("You won a free reward, click now", "spam"),
	("General message without clear topic", "other"),
	("Hello there, just checking in", "other"),
	("Quick note from the inbox", "other"),
]


CLASSIFICATION_MODEL = Pipeline(
	[
		("vectorizer", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
		("classifier", MultinomialNB()),
	]
)

CLASSIFICATION_MODEL.fit([text for text, _ in TRAINING_DATA], [label for _, label in TRAINING_DATA])


def classify_email(subject: str, body: str, sender: str) -> dict:
	text = f"{subject} {body} {sender}".strip()
	predicted = CLASSIFICATION_MODEL.predict([text])[0]
	probabilities = CLASSIFICATION_MODEL.predict_proba([text])[0]
	labels = CLASSIFICATION_MODEL.classes_
	confidence = float(max(probabilities))

	if predicted in {"spam", "other"}:
		is_relevant = False
	else:
		is_relevant = confidence >= 0.35

	return {
		"subject": subject or "(No subject)",
		"body": body or "",
		"sender": sender or "unknown@inbox.com",
		"category": predicted,
		"confidence": confidence,
		"isRelevant": is_relevant,
		"topLabel": labels[int(probabilities.argmax())],
	}


def summarize_results(items: list[dict]) -> dict:
	grouped: dict[str, list[dict]] = {
		"work": [],
		"finance": [],
		"promotion": [],
		"social": [],
		"updates": [],
		"spam": [],
		"other": [],
	}
	relevant_count = 0

	for item in items:
		grouped[item["category"]].append(item)
		if item["isRelevant"]:
			relevant_count += 1

	total_count = len(items)
	ignored_count = total_count - relevant_count

	return {
		"grouped": grouped,
		"relevantCount": relevant_count,
		"ignoredCount": ignored_count,
		"totalCount": total_count,
		"relevanceScore": 0 if total_count == 0 else round((relevant_count / total_count) * 100),
	}


@app.get("/")
def index() -> object:
	if HTML_FILE.exists():
		return send_file(HTML_FILE)
	return jsonify({"error": "Frontend file not found"}), 404


@app.get("/api/health")
def health() -> object:
	return jsonify({"status": "ok"})


@app.post("/api/classify")
def classify() -> object:
	payload = request.get_json(silent=True) or {}
	emails = payload.get("emails", [])

	classified = []
	for raw in emails:
		classified.append(
			classify_email(
				raw.get("subject", ""),
				raw.get("body", ""),
				raw.get("sender", ""),
			)
		)

	return jsonify(summarize_results(classified))


if __name__ == "__main__":
	app.run(host="127.0.0.1", port=5000, debug=True)
