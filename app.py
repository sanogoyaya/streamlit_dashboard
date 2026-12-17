import pandas as pd
import streamlit as st

st.set_page_config(page_title="Software Projects Dashboard", layout="wide")

st.title("Major Software Projects Dashboard")

data = {
    "Project": ["Linux Kernel", "Kubernetes", "TensorFlow", "React", "Django", "Docker CLI"],
    "Main Language": ["C", "Go", "C++", "JavaScript", "Python", "Go"],
    "Category": ["Operating System", "Orchestration", "Machine Learning", "Frontend", "Web Framework", "Containers"],
    "First Release": [1991, 2014, 2015, 2013, 2005, 2013],
    "Contributors": [15000, 3500, 3400, 1600, 2500, 700],
}
df = pd.DataFrame(data)

st.sidebar.header("Filter")
languages = ["All"] + sorted(df["Main Language"].unique())
choice = st.sidebar.selectbox("Main Language", languages)

if choice == "All":
    filtered = df
else:
    filtered = df[df["Main Language"] == choice]

st.write(f"Projects displayed: {len(filtered)}")
st.dataframe(filtered)
