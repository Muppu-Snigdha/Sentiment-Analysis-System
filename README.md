# 📊 Sentiment Analysis System

A professional, clean, and interactive Natural Language Processing (NLP) web application built to analyze the emotional tone of user reviews, social media text, and custom inputs. This project was developed as part of the **Pinnacle Labs Virtual Internship Program**. 🚀


## 📌 Project Overview
This application processes custom text inputs (sentences, feedback logs, or product reviews) and leverages rule-based keyword classification patterns to clean and categorize them into three core emotional outputs:
* 😊 **Positive Sentiment:** Triggered when the text contains expressions of satisfaction, joy, appreciation, or high validation keywords.
* 😡 **Negative Sentiment:** Triggered when the text displays expressions of frustration, disappointment, complaints, or critical keywords.
* 😐 **Neutral Sentiment:** Default classification when the text contains objective statements, balanced observations, or safe structural phrase filters.

---

## 🛠️ Tech Stack & Architecture
* **Core Language:** `Python 3.x` 🐍
* **Frontend UI Framework:** `Streamlit` (Interactive Web Application & Analytics Dashboard Builder) 🎨
* **Core Packages:** `Pandas`, `NumPy` data alignment checks.


## 🚀 Step-by-Step Local Setup & Execution

Follow these straightforward steps to run the application on your local machine:

### 1. Clone or Create Project Folder
Open your terminal or command prompt, create a dedicated project directory, and navigate into it:
```bash
mkdir Sentiment_Analysis_System
cd Sentiment_Analysis_System

```
### 2. Install Dependencies
Run the following package manager command to install all the required Python libraries for this project framework:
```bash
pip install streamlit pandas numpy openpyxl

```
### 3. Launch the Web Application
Execute the Streamlit application runner script locally to launch the interactive live browser dashboard server:
```bash
streamlit run sentiment_app.py

```
## 📸 Key Features & Functional Metrics
 * **Real-time Evaluation:** Instantly analyzes user-entered text strings and updates result statuses immediately upon button interaction.
 * **Modern Minimalist UI Design:** Utilizes Streamlit native cards and structural input paradigms for a clean, professional user experience.
 * **Distinct Visual Alerts:** Features colored feedback status dashboards (Success green, Error red, and Info blue) to clearly flag identified text tones.
