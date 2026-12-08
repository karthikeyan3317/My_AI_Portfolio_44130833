# 🏏 Cricket Player Stats Analyst

An AI-powered cricket statistics dashboard built using **Python, Streamlit, Pandas, and Groq API**.

## 🚀 Live Demo & Deployment

**Deploy this project using Streamlit Community Cloud:**

https://myaiportfolio44130833-ucmvuyppn4h9hbkoc2hhrt.streamlit.app/


## 🎯 Project Objective

To develop an AI-powered application that helps cricket fans and analysts understand player performance through statistics, leaderboards, and natural-language questions.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- GPT-OSS-20B model
- CSV Dataset

## ✨ Features

- Upload cricket statistics using CSV.
- Preview the uploaded dataset.
- Filter players by T20, ODI, and Test formats.
- Display total players, runs, and wickets.
- Top 5 Run Scorers.
- Top 5 Wicket Takers.
- AI-powered cricket questions and answers.
- Convert questions into JSON filters.
- Filter records using Pandas.
- Generate answers using Groq AI.

## 📊 Dataset Details

Dataset filename: `player_stats.csv`

| Column | Description |
|---|---|
| player | Player name |
| team | Team name |
| format | T20, ODI, or Test |
| matches | Matches played |
| runs | Runs scored |
| strike_rate | Batting strike rate |
| wickets | Wickets taken |
| economy | Bowling economy |

The project requires a minimum of 100 records. The current generated sample data contains synthetic demonstration statistics.

## ⚙️ Project Structure

```text
Cricket_Player_Stats_Analyst/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
│
├── data/
│   └── player_stats.csv
│
└── .streamlit/
    └── secrets.toml
```

## 💻 Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Cricket_Player_Stats_Analyst
```

### 3. Install dependencies

```bash
python -m pip install streamlit pandas groq
```

### 4. Configure Groq API key

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "YOUR_GROQ_API_KEY"
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Local application URL:

`http://localhost:8501`

## 🤖 AI Workflow

1. User enters a cricket question.
2. Groq AI converts the question into JSON filters.
3. Pandas filters the cricket dataset.
4. Filtered records are sent to Groq.
5. AI generates an answer using the supplied records.
6. The application displays the answer and results.

## 💬 Sample Questions

- Who are the top 5 run scorers in T20?
- Who took the most wickets?
- Show players with economy below 5.
- Compare two cricket players.
- Which player scored the most runs?

## ☁️ Deploy on Streamlit Community Cloud

1. Upload your project files to a GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Click **Create app**.
5. Select your GitHub repository.
6. Choose branch `main`.
7. Select `app.py` as the main file.
8. Open Advanced settings and add your Groq API key in the Secrets section:

```toml
GROQ_API_KEY = "YOUR_GROQ_API_KEY"
```

9. Click **Deploy**.
10. Copy your live application URL and replace the placeholder in this README.

## 🔐 Responsible AI

- API keys are stored securely using Streamlit secrets.
- Pandas handles dataset filtering.
- AI answers are based on the supplied CSV records.
- Synthetic statistics are not verified real-world records.

## 🔮 Future Enhancements

- Player-to-player comparison.
- Team-to-team comparison.
- AI-generated match previews.
- Interactive performance charts.
- Verified cricket data integration.

## 👨‍💻 Project Information

**Project:** Cricket Player Stats Analyst  
**Project Type:** AI Mini Project  
**Domain:** Generative AI and Data Analytics  
**Framework:** Streamlit  
**AI API:** Groq API

## 📌 Conclusion

The Cricket Player Stats Analyst demonstrates how Generative AI and data analytics can make cricket statistics easier to understand through an interactive dashboard and natural-language questions.

---

**Data as per uploaded file.**
