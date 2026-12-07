
import streamlit as st
import pandas as pd
import json
import re
from groq import Groq

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Cricket Player Stats Analyst",
    page_icon="🏏",
    layout="wide"
)

st.title("🏏 Cricket Player Stats Analyst")
st.write(
    "Ask questions about cricket players and analyse their performance using AI."
)

# -------------------------------
# GROQ API KEY
# -------------------------------

try:
    api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    api_key = None

if api_key:
    st.success("Groq API key connected!")
else:
    st.warning(
        "Groq API key not found. Check .streamlit/secrets.toml"
    )

# -------------------------------
# LOAD DATASET
# -------------------------------

st.header("📂 Cricket Dataset")

uploaded_file = st.file_uploader(
    "Upload player_stats.csv",
    type=["csv"]
)

df = None

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("data/player_stats.csv")

except FileNotFoundError:
    st.info("Please upload your player_stats.csv file.")

except Exception as e:
    st.error(f"CSV loading error: {e}")

# -------------------------------
# REQUIRED COLUMNS
# -------------------------------

required_columns = [
    "player",
    "team",
    "format",
    "matches",
    "runs",
    "strike_rate",
    "wickets",
    "economy"
]

numeric_columns = [
    "matches",
    "runs",
    "strike_rate",
    "wickets",
    "economy"
]

# -------------------------------
# DATASET PROCESSING
# -------------------------------

if df is not None:

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        st.error(f"Missing columns: {missing}")

    elif df.empty:
        st.error("The dataset is empty.")

    else:

        # Convert statistics into numeric values
        for col in numeric_columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

        # Remove rows without essential player information
        df = df.dropna(
            subset=["player", "team", "format"]
        )

        df["player"] = df["player"].astype(str).str.strip()
        df["team"] = df["team"].astype(str).str.strip()
        df["format"] = df["format"].astype(str).str.strip()

        st.success(
            f"Dataset loaded successfully! Total records: {len(df)}"
        )

        # -------------------------------
        # DATASET PREVIEW
        # -------------------------------

        st.subheader("📋 Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        # -------------------------------
        # FORMAT FILTER
        # -------------------------------

        st.subheader("🏏 Filter Cricket Format")

        formats = ["All"] + sorted(
            df["format"].dropna().unique().tolist()
        )

        selected_format = st.selectbox(
            "Select Format",
            formats
        )

        if selected_format == "All":
            filtered_df = df.copy()
        else:
            filtered_df = df[
                df["format"].str.lower()
                == selected_format.lower()
            ].copy()

        # -------------------------------
        # DASHBOARD METRICS
        # -------------------------------

        st.subheader("📊 Statistics Overview")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Players",
            filtered_df["player"].nunique()
        )

        c2.metric(
            "Total Runs",
            int(filtered_df["runs"].sum())
        )

        c3.metric(
            "Total Wickets",
            int(filtered_df["wickets"].sum())
        )

        # -------------------------------
        # TOP RUN SCORERS
        # -------------------------------

        st.subheader("🏆 Top 5 Run Scorers")

        top_runs = filtered_df.nlargest(
            5, "runs"
        )

        if not top_runs.empty:
            st.bar_chart(
                top_runs.set_index("player")["runs"]
            )

        # -------------------------------
        # TOP WICKET TAKERS
        # -------------------------------

        st.subheader("🎯 Top 5 Wicket Takers")

        top_wickets = filtered_df.nlargest(
            5, "wickets"
        )

        if not top_wickets.empty:
            st.bar_chart(
                top_wickets.set_index("player")["wickets"]
            )

        # -------------------------------
        # AI QUESTION AND ANSWER
        # -------------------------------

        st.divider()

        st.header("🤖 Ask Cricket AI")

        st.write(
            "Ask any question about players, teams, "
            "runs, wickets, strike rates and cricket formats."
        )

        question = st.text_input(
            "Enter your cricket question",
            placeholder="Example: Who are the top 5 run scorers in T20?"
        )

        if st.button("🚀 Get AI Answer"):

            if not question.strip():

                st.warning("Please enter a question.")

            elif not api_key:

                st.error(
                    "Groq API key is missing. "
                    "Add it to .streamlit/secrets.toml"
                )

            else:

                try:

                    client = Groq(api_key=api_key)

                    # -------------------------------
                    # STEP 1: AI UNDERSTANDS QUESTION
                    # -------------------------------

                    extraction_prompt = f"""
You are a cricket dataset filter assistant.

Convert the user's question into ONLY valid JSON.

Use exactly these keys:

{{
    "format": null,
    "team": null,
    "players": [],
    "min_runs": null,
    "min_wickets": null,
    "max_economy": null,
    "sort_by": null,
    "order": "desc",
    "limit": 10
}}

Rules:

- format: T20, ODI, Test or null.
- team: team name or null.
- players: list of mentioned player names.
- min_runs: minimum runs or null.
- min_wickets: minimum wickets or null.
- max_economy: maximum economy or null.
- sort_by: runs, wickets, strike_rate, economy, matches or null.
- order: asc or desc.
- limit: between 1 and 20.
- Top run scorers: runs, desc.
- Top wicket takers: wickets, desc.
- Lowest economy: economy, asc.
- Do not invent filters.
- If the user asks a general question, use null filters.

User question: {question}
"""

                    with st.spinner(
                        "🤖 AI is understanding your question..."
                    ):

                        extraction = client.chat.completions.create(
                            model="openai/gpt-oss-20b",
                            messages=[
                                {
                                    "role": "user",
                                    "content": extraction_prompt
                                }
                            ],
                            temperature=0
                        )

                    raw_json = extraction.choices[0].message.content

                    # Clean JSON response
                    raw_json = re.sub(
                        r"```(?:json)?|```",
                        "",
                        raw_json
                    ).strip()

                    # Extract JSON object if extra text exists
                    json_match = re.search(
                        r"\{.*\}",
                        raw_json,
                        re.DOTALL
                    )

                    if not json_match:
                        raise ValueError(
                            "AI did not return a valid JSON object."
                        )

                    filters = json.loads(json_match.group())

                    st.subheader("🔎 AI Generated Filters")
                    st.json(filters)

                    # -------------------------------
                    # STEP 2: PANDAS FILTERING
                    # -------------------------------

                    result_df = filtered_df.copy()

                    if filters.get("format"):
                        result_df = result_df[
                            result_df["format"].str.lower()
                            == str(filters["format"]).lower()
                        ]

                    if filters.get("team"):
                        result_df = result_df[
                            result_df["team"].str.lower()
                            == str(filters["team"]).lower()
                        ]

                    players = filters.get("players", [])

                    if players:
                        result_df = result_df[
                            result_df["player"].str.lower().isin(
                                [str(p).lower() for p in players]
                            )
                        ]

                    if filters.get("min_runs") is not None:
                        result_df = result_df[
                            result_df["runs"]
                            >= float(filters["min_runs"])
                        ]

                    if filters.get("min_wickets") is not None:
                        result_df = result_df[
                            result_df["wickets"]
                            >= float(filters["min_wickets"])
                        ]

                    if filters.get("max_economy") is not None:
                        result_df = result_df[
                            result_df["economy"]
                            <= float(filters["max_economy"])
                        ]

                    # -------------------------------
                    # STEP 3: SORT RESULTS
                    # -------------------------------

                    allowed_sort = [
                        "runs",
                        "wickets",
                        "strike_rate",
                        "economy",
                        "matches"
                    ]

                    sort_by = filters.get("sort_by")

                    if sort_by in allowed_sort:

                        ascending = (
                            filters.get("order") == "asc"
                        )

                        result_df = result_df.sort_values(
                            by=sort_by,
                            ascending=ascending,
                            na_position="last"
                        )

                    limit = max(
                        1,
                        min(int(filters.get("limit", 10)), 20)
                    )

                    result_df = result_df.head(limit)

                    # -------------------------------
                    # STEP 4: DISPLAY RESULTS
                    # -------------------------------

                    st.subheader("📋 Filtered Cricket Results")

                    if result_df.empty:

                        st.warning(
                            "No matching players found in your dataset."
                        )

                    else:

                        st.dataframe(
                            result_df,
                            use_container_width=True
                        )

                        # -------------------------------
                        # STEP 5: GROQ AI ANSWER
                        # -------------------------------

                        with st.spinner(
                            "💡 AI is preparing your answer..."
                        ):

                            data_for_ai = result_df[
                                required_columns
                            ].to_dict(orient="records")

                            answer_prompt = f"""
You are a cricket statistics analyst.

Answer the user's question using ONLY the verified
cricket dataset below.

User question:
{question}

Verified cricket data:
{json.dumps(data_for_ai, indent=2)}

Rules:
1. Use only the supplied data.
2. Never invent statistics.
3. Explain the answer in simple English.
4. Mention player names and relevant statistics.
5. If the data is insufficient, clearly say so.
6. Do not claim that the data represents official
   real-world statistics.
"""

                            answer = client.chat.completions.create(
                                model="openai/gpt-oss-20b",
                                messages=[
                                    {
                                        "role": "user",
                                        "content": answer_prompt
                                    }
                                ],
                                temperature=0.2
                            )

                        st.subheader("💡 AI Answer")

                        st.write(
                            answer.choices[0].message.content
                        )

                except json.JSONDecodeError:
                    st.error(
                        "AI returned invalid JSON. Please try again."
                    )

                except Exception as e:
                    st.error(
                        f"Something went wrong: {e}"
                    )

# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "🏏 Cricket Player Stats Analyst | "
    "Powered by Python, Pandas, Streamlit and Groq AI. "
    "Answers are based on the supplied CSV dataset."
)
