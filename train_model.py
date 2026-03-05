"""
Email Spam Detection using Naive Bayes
========================================
This script trains a Multinomial Naive Bayes classifier to detect spam emails.

Steps:
  1. Load and preprocess the dataset
  2. Convert text to numerical features using CountVectorizer
  3. Train a Multinomial Naive Bayes model
  4. Evaluate the model on test data
  5. Save the trained model and vectorizer for later use

Author: Email Spam Detection Project
"""

import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

# ─────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "spam.csv")
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "spam_classifier.pkl")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")

TEST_SIZE = 0.2
RANDOM_STATE = 42


def ensure_dataset():
    """Ensure the dataset exists, create it if not."""
    if not os.path.exists(DATASET_PATH):
        print("📂 Dataset not found. Creating sample dataset...")
        from dataset.create_dataset import create_dataset
        create_dataset()
    else:
        print("✅ Dataset found.")


def load_data():
    """Load and preprocess the dataset."""
    print("\n" + "=" * 60)
    print("📊 STEP 1: Loading Dataset")
    print("=" * 60)

    data = pd.read_csv(DATASET_PATH, encoding='utf-8')

    # Keep only label and message columns
    data = data[['v1', 'v2']]
    data.columns = ['label', 'message']

    print(f"\n  Total messages: {len(data)}")
    print(f"  Ham messages:  {len(data[data['label'] == 'ham'])}")
    print(f"  Spam messages: {len(data[data['label'] == 'spam'])}")

    print("\n  Sample data:")
    print(data.head(10).to_string(index=False))

    return data


def preprocess_data(data):
    """Convert labels to numbers: ham=0, spam=1."""
    print("\n" + "=" * 60)
    print("🔧 STEP 2: Preprocessing Data")
    print("=" * 60)

    data['label'] = data['label'].map({'ham': 0, 'spam': 1})

    print(f"\n  Labels mapped: ham → 0, spam → 1")
    print(f"  Label distribution:")
    print(f"    Ham (0):  {len(data[data['label'] == 0])}")
    print(f"    Spam (1): {len(data[data['label'] == 1])}")

    return data


def split_data(data):
    """Split data into training and testing sets."""
    print("\n" + "=" * 60)
    print("✂️  STEP 3: Splitting Data (80% Train / 20% Test)")
    print("=" * 60)

    X_train, X_test, y_train, y_test = train_test_split(
        data['message'], data['label'],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE
    )

    print(f"\n  Training samples: {len(X_train)}")
    print(f"  Testing samples:  {len(X_test)}")

    return X_train, X_test, y_train, y_test


def extract_features(X_train, X_test):
    """Convert text to numerical features using CountVectorizer."""
    print("\n" + "=" * 60)
    print("🔢 STEP 4: Feature Extraction (CountVectorizer)")
    print("=" * 60)

    vectorizer = CountVectorizer()
    X_train_count = vectorizer.fit_transform(X_train)
    X_test_count = vectorizer.transform(X_test)

    print(f"\n  Vocabulary size: {len(vectorizer.vocabulary_)}")
    print(f"  Training feature matrix shape: {X_train_count.shape}")
    print(f"  Testing feature matrix shape:  {X_test_count.shape}")

    # Show some sample words from vocabulary
    sample_words = list(vectorizer.vocabulary_.keys())[:15]
    print(f"\n  Sample vocabulary words: {', '.join(sample_words)}")

    return vectorizer, X_train_count, X_test_count


def train_model(X_train_count, y_train):
    """Train the Multinomial Naive Bayes model."""
    print("\n" + "=" * 60)
    print("🧠 STEP 5: Training Naive Bayes Model")
    print("=" * 60)

    model = MultinomialNB()
    model.fit(X_train_count, y_train)

    print(f"\n  Model: Multinomial Naive Bayes")
    print(f"  Training completed successfully! ✅")

    return model


def evaluate_model(model, X_test_count, y_test):
    """Evaluate the model and print metrics."""
    print("\n" + "=" * 60)
    print("📈 STEP 6: Model Evaluation")
    print("=" * 60)

    predictions = model.predict(X_test_count)

    # Accuracy
    accuracy = accuracy_score(y_test, predictions)
    print(f"\n  🎯 Accuracy: {accuracy * 100:.2f}%")

    # Classification Report
    print(f"\n  Classification Report:")
    print("  " + "-" * 50)
    report = classification_report(y_test, predictions, target_names=['Ham', 'Spam'])
    for line in report.split('\n'):
        print(f"  {line}")

    # Confusion Matrix
    cm = confusion_matrix(y_test, predictions)
    print(f"\n  Confusion Matrix:")
    print(f"  " + "-" * 30)
    print(f"                Predicted")
    print(f"               Ham    Spam")
    print(f"  Actual Ham  [{cm[0][0]:4d}   {cm[0][1]:4d}]")
    print(f"  Actual Spam [{cm[1][0]:4d}   {cm[1][1]:4d}]")

    return accuracy, predictions


def save_model(model, vectorizer):
    """Save the trained model and vectorizer to disk."""
    print("\n" + "=" * 60)
    print("💾 STEP 7: Saving Model")
    print("=" * 60)

    os.makedirs(MODEL_DIR, exist_ok=True)

    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

    print(f"\n  Model saved to:      {MODEL_PATH}")
    print(f"  Vectorizer saved to: {VECTORIZER_PATH}")


def test_with_samples(model, vectorizer):
    """Test the model with sample email messages."""
    print("\n" + "=" * 60)
    print("🧪 STEP 8: Testing with Sample Emails")
    print("=" * 60)

    test_emails = [
        "Congratulations! You won a free lottery ticket. Click here now!",
        "Hey, can we meet for coffee tomorrow afternoon?",
        "URGENT: Your bank account has been compromised. Verify immediately!",
        "Don't forget about our meeting at 3 PM today.",
        "Win $5000 cash prize! Text WIN to 80808 right now!",
        "I'll send you the report by end of day.",
        "Make money fast! Earn $3000/week from home!",
        "Let's meet tomorrow for the project discussion.",
        "FREE iPhone giveaway! Claim yours before it's too late!",
        "Thanks for your help with the assignment yesterday.",
    ]

    for email in test_emails:
        email_vector = vectorizer.transform([email])
        prediction = model.predict(email_vector)[0]
        probability = model.predict_proba(email_vector)[0]

        label = "🚫 SPAM" if prediction == 1 else "✅ HAM "
        confidence = max(probability) * 100

        # Truncate long emails for display
        display_msg = email[:60] + "..." if len(email) > 60 else email
        print(f"\n  {label} ({confidence:.1f}%) → \"{display_msg}\"")


def main():
    """Main function to run the complete training pipeline."""
    print("\n" + "╔" + "═" * 58 + "╗")
    print("║" + " EMAIL SPAM DETECTION USING NAIVE BAYES ".center(58) + "║")
    print("║" + " Machine Learning Mini Project ".center(58) + "║")
    print("╚" + "═" * 58 + "╝")

    # Step 0: Ensure dataset
    ensure_dataset()

    # Step 1: Load data
    data = load_data()

    # Step 2: Preprocess
    data = preprocess_data(data)

    # Step 3: Split
    X_train, X_test, y_train, y_test = split_data(data)

    # Step 4: Feature extraction
    vectorizer, X_train_count, X_test_count = extract_features(X_train, X_test)

    # Step 5: Train
    model = train_model(X_train_count, y_train)

    # Step 6: Evaluate
    accuracy, predictions = evaluate_model(model, X_test_count, y_test)

    # Step 7: Save
    save_model(model, vectorizer)

    # Step 8: Test with samples
    test_with_samples(model, vectorizer)

    # Summary
    print("\n\n" + "╔" + "═" * 58 + "╗")
    print("║" + " TRAINING COMPLETE! ".center(58) + "║")
    print("║" + f" Final Accuracy: {accuracy * 100:.2f}% ".center(58) + "║")
    print("║" + " Run 'python app.py' to start the web demo ".center(58) + "║")
    print("╚" + "═" * 58 + "╝\n")


if __name__ == "__main__":
    main()
