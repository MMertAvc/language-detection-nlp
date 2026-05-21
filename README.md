# Language Detection — NLP Multi-Class Classification

An NLP project that automatically detects the language of input text from 22 languages using TF-IDF feature extraction and a Multinomial Naive Bayes classifier, with a Streamlit web application for real-time language identification.

---

## English

### About

This project trains a multi-class text classifier to identify the language of a given text snippet from 22 supported languages. Character n-gram TF-IDF features are extracted from text and fed into a Multinomial Naive Bayes classifier. The trained model (46 MB) and vectorizer are served through a Streamlit app where users can type or paste any text and receive an instant language prediction.

### Features

- 22-class language classification
- Supported languages: English, Malayalam, Hindi, Tamil, Portuguese, French, Dutch, Spanish, Greek, Russian, Arabic, Turkish, German, Italian, Korean, Thai, Japanese, and more
- Character n-gram TF-IDF vectorization
- Multinomial Naive Bayes classifier (`language_model.joblib`, 46.62 MB)
- Streamlit web app for real-time language detection

### Dataset

| File | Size | Status |
|---|---|---|
| `dataset.csv` | 12.39 MB | ✅ Included |

~22,000 text samples across 22 language classes.

### Model Architecture / Tech Stack

```
Input Text
→ Character N-gram TF-IDF Vectorization
→ Multinomial Naive Bayes Classifier
→ Detected Language (22 classes)
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Type or paste any text in the Streamlit app to identify its language.

### Requirements

```
numpy
pandas
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, desteklenen 22 dilden herhangi birindeki metnin dilini tanımlamak için çok sınıflı bir metin sınıflandırıcı eğitir. Karakter n-gram TF-IDF özellikleri metinden çıkarılır ve bir Multinomial Naive Bayes sınıflandırıcıya beslenir. Eğitilen model (46 MB) ve vektörleştirici, kullanıcıların herhangi bir metin yazarak veya yapıştırarak anında dil tahmini alabileceği bir Streamlit uygulamasıyla sunulur.

### Özellikler

- 22 sınıflı dil sınıflandırması
- Desteklenen diller: Türkçe, İngilizce, Fransızca, Almanca, İspanyolca, İtalyanca, Portekizce, Arapça, Rusça, Hintçe, Japonca, Korece ve daha fazlası
- Karakter n-gram TF-IDF vektörleştirme
- Multinomial Naive Bayes sınıflandırıcısı (`language_model.joblib`, 46,62 MB)
- Gerçek zamanlı dil tespiti için Streamlit web uygulaması

### Veri Seti

| Dosya | Boyut | Durum |
|---|---|---|
| `dataset.csv` | 12,39 MB | ✅ Dahil |

22 dil sınıfında ~22.000 metin örneği.

### Model Mimarisi / Teknoloji Yığını

```
Giriş Metni
→ Karakter N-gram TF-IDF Vektörleştirme
→ Multinomial Naive Bayes Sınıflandırıcısı
→ Tespit Edilen Dil (22 sınıf)
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

Dilini belirlemek için Streamlit uygulamasına herhangi bir metin yazın veya yapıştırın.

### Gereksinimler

```
numpy
pandas
scikit-learn
streamlit
joblib
```
