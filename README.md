# 📧 Email Spam Detection using Naive Bayes

A Machine Learning mini project that classifies emails as **Spam** or **Ham (Normal)** using the **Multinomial Naive Bayes** algorithm.

## 🎯 Project Overview

This project demonstrates a complete ML pipeline:
1. **Dataset** → Load labeled email data (spam/ham)
2. **Preprocessing** → Clean and prepare text data
3. **Feature Extraction** → Convert text to numerical vectors using CountVectorizer
4. **Model Training** → Train a Multinomial Naive Bayes classifier
5. **Prediction** → Classify new emails as Spam or Ham
6. **Web Interface** → Beautiful Flask web app for live demonstration

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning (Naive Bayes, CountVectorizer) |
| Flask | Web Application Framework |
| NLTK | Natural Language Processing |
| Joblib | Model Serialization |

## 📁 Project Structure

```
email-spam-detection/
├── app.py                  # Flask web application
├── train_model.py          # Model training script
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── dataset/
│   ├── create_dataset.py   # Dataset generator
│   └── spam.csv            # Email dataset
├── model/
│   ├── spam_classifier.pkl # Trained model
│   └── vectorizer.pkl      # Fitted vectorizer
├── templates/
│   └── index.html          # Web UI template
└── static/
    └── style.css           # Stylesheet
```

## 🚀 How to Run

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model
```bash
python train_model.py
```
This will:
- Generate the dataset (if not exists)
- Train the Naive Bayes model
- Show accuracy and evaluation metrics
- Save the trained model to the `model/` directory

### Step 3: Run the Web Application
```bash
python app.py
```
Open **http://localhost:5000** in your browser.

## 📊 Model Performance

- **Algorithm:** Multinomial Naive Bayes
- **Feature Extraction:** CountVectorizer (Bag of Words)
- **Expected Accuracy:** 95% – 98%
- **Evaluation Metrics:** Accuracy, Precision, Recall, F1-Score

## 🧪 Sample Predictions

| Input Email | Prediction |
|-------------|------------|
| "Win $1000 now! Click here!" | 🚫 Spam |
| "Hey, can we meet tomorrow?" | ✅ Ham |
| "URGENT: Your bank account compromised" | 🚫 Spam |
| "Don't forget the meeting at 3 PM" | ✅ Ham |

## 📖 How Naive Bayes Works

Naive Bayes is a probabilistic classifier based on **Bayes' Theorem**:

```
P(Spam | Email) = P(Email | Spam) × P(Spam) / P(Email)
```

- It assumes all features (words) are **independent** of each other (hence "naive")
- **Multinomial NB** works well with word count features (bag-of-words)
- It calculates the probability of an email being spam given the words it contains

## 👤 Author

Machine Learning Mini Project — Email Spam Detection using Naive Bayes
