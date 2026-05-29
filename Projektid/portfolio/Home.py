import streamlit as st
import pandas


st.set_page_config(layout="wide")

empty_col, col1, col2 =st.columns([0.5,1.5,1.5])
with col1:
    st.image("images/photo.png", width=400)
    content2 = """
    Below you can see see projects what i have made in Python. 
    """
    st.write(content2)

with col2:
    st.title("Heiko Heinsalu")
    content ="""
    Kirjuta siia mingi pikem tekst enda kohta...
    
    """

    st.info(content)

col3, empty_col, col4 = st.columns([1.5, 0.5, 1.5])

df = pandas.read_csv("data.csv", sep=";")
with col3:
     for index, row in df[:10].iterrows():
         st.header(row["title"])
         st.write(row["description"])
         st.image("images/" +row["image"])
         st.write(f"[Source Code]({row['url']})")

with col4:
    for index, row in df[10:].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("images/" + row["image"])
        st.write(f"[Source Code]({row['url']})")