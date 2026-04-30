import streamlit as st
import pandas as pd

# ----------------------------
# ROUTE DATABASE
# ----------------------------
HISTORICAL_ROUTE_DB = {
    ("BR", "A"): ["SANTOS → LAS PALMAS → ANTWERP"],
    ("CO", "A"): ["CARTAGENA → ANTWERP"],
    ("CN", "C"): ["SHANGHAI → SINGAPORE → ANTWERP"],
}

def route_score(country, shipping, route):
    key = (country, shipping)
    routes = HISTORICAL_ROUTE_DB.get(key, [])

    if not routes:
        return 15

    if route in routes:
        return 0

    return 25


def risk(country, shipping, cargo, route):
    score = 0

    if country in ["BR", "CO", "NG"]:
        score += 25

    if cargo == "unknown":
        score += 20

    score += route_score(country, shipping, route)

    return min(score, 100)


# ----------------------------
# UI
# ----------------------------
st.title("Container Risk App")

uploaded_file = st.file_uploader("Upload Excel", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    scores = []

    for _, row in df.iterrows():
        score = risk(
            row["country"],
            row["shipping"],
            row["cargo"],
            row["route"]
        )
        scores.append(score)

    df["risk"] = scores

    st.dataframe(df)

    st.download_button(
        "Download results",
        df.to_csv(index=False),
        "results.csv",
        "text/csv"
    )