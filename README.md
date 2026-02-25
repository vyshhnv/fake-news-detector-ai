# Fake News Detector

A simple AI-based web application for classifying news text as Real or Fake using pre-trained language models.

This project was built as part of my learning journey in Machine Learning and Natural Language Processing.

---

## Overview

The application takes a news article or headline as input and predicts whether it is likely to be real or fake.

It uses pre-trained models from Hugging Face that analyze language patterns and context.

Note: This project does not perform real-time fact verification. Predictions are based only on learned text patterns.

---

## Features

- Fake news classification using AI models
- Web interface built with Streamlit
- Modular and clean project structure
- Virtual environment support

---

## Tech Stack

- Python  
- Hugging Face Transformers  
- Streamlit  
- PyTorch  

---

## Project Structure

fake-news-detector/
- app/
  - main.py
  - model.py
- run.py
- requirements.txt
- README.md
- .gitignore

---

## Setup and Run

1. Clone the repository

   git clone https://github.com/vyshhnv/fake-news-detector.git

2. Go to project directory

   cd fake-news-detector

3. Create and activate virtual environment

   python -m venv env  
   env\Scripts\activate

4. Install dependencies

   pip install -r requirements.txt

5. Run the application

   python run.py

---

## Limitations

- The model does not verify facts from external sources.
- Short or unclear text may be misclassified.
- Well-written fake news may be predicted as real.

---

## Learning Objectives

This project focuses on learning:

- Integration of pre-trained NLP models
- Building AI-powered web applications
- Organizing ML projects
- Using Git and GitHub effectively

---

