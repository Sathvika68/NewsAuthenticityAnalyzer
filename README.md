# 📰 Fake News Detection

This project detects and classifies news articles as **Fake** or **Real** using Natural Language Processing (NLP) and machine learning. With misinformation spreading rapidly through social media, automated detection has become essential.

The pipeline uses **TF-IDF vectorization** with a **Gradient Boosting Classifier** and achieves **99% accuracy** on test data.

![Fake News Detection](assets/fake-news-image.avif)

---

## 📌 Overview

Fake news is a major concern in today's digital world. This project leverages **Natural Language Processing (NLP)** techniques like **TF-IDF vectorization** and a supervised learning model (**Gradient Boosting**) to classify news articles as either **FAKE** or **REAL**.

A clean **Streamlit interface** makes the model easy to use for live news predictions.

---

## 🚀 Features

- 🧠 Machine Learning model with 99% accuracy
- 📄 TF-IDF vectorizer for transforming raw news text
- 📊 Confusion matrix and classification report
- 📝 Real-time prediction of custom news input
- ✅ Interactive and minimal GUI with Streamlit
- 🗂 Easy-to-read modular code

---

## 🛠 Tools and Technologies

- Python
- Scikit-learn
- Pandas
- NumPy
- Matplotlib / Seaborn
- TF-IDF Vectorizer
- Gradient Boosting Classifier
- Streamlit
- Joblib

---

## 🧠 How It Works

1. **Data Preprocessing**
   - Remove missing values, symbols, and stop words
   - Convert text to lowercase

2. **Feature Extraction with TF-IDF**
   - Converts news text into numerical features using **Term Frequency–Inverse Document Frequency (TF-IDF)**.

3. **Model Training**
   - A **Gradient Boosting Classifier** is trained on the TF-IDF features.
   - The trained pipeline is saved using `joblib`.

4. **Deployment**
   - The saved pipeline (TF-IDF + model) is used in a **Streamlit app** for real-time predictions.

---

## ▶️ Run Locally

```bash
git clone https://github.com/Sathvika68/NewsAuthenticityAnalyzer.git
cd NewsAuthenticityAnalyzer
pip install -r requirements.txt
streamlit run app.py
```

The trained model (`gbc_model.pkl`) and TF-IDF vectorizer (`vectorizer.pkl`) are included, so the app runs without retraining. To retrain, open `fake-news-detection.ipynb`.

---

## 📂 Dataset

- **Source:** [Fake and Real News Dataset – Kaggle](https://www.kaggle.com/datasets/jainpooja/fake-news-detection)
- **Features Used:** `title`, `text`, `subject`, `date`
- **Label Encoding:**
  - `1` → Real News
  - `0` → Fake News

---

## 📈 Results

### ✅ Model Performance

- **Algorithm:** Gradient Boosting Classifier
- **Accuracy:** `99%` on test data

### 📊 Evaluation Metrics

**Confusion Matrix:**

<img width="518" height="393" alt="Confusion Matrix" src="https://github.com/user-attachments/assets/a4158cbd-349a-44b6-a289-18ca42f9ed30" />


---

## 📚 References

- [Fake and Real News Dataset – Kaggle](https://www.kaggle.com/datasets/jainpooja/fake-news-detection)
- [Detecting Fake News with AI – Founderz](https://founderz.com/blog/detecting-fake-news-with-ai/)
