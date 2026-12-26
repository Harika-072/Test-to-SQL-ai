import streamlit as st
import sqlite3
import pandas as pd
from google import genai

st.title("Text-to-SQL AI")
st.write("English lo question adugu, SQL answer isthundi")

api_key = st.sidebar.text_input("Gemini API Key", type="password")

conn = sqlite3.connect(":memory:", check_same_thread=False)
conn.execute("CREATE TABLE students (id INTEGER, name TEXT, marks INTEGER, city TEXT)")
conn.executemany("INSERT INTO students VALUES (?, ?, ?, ?)", [
    (1, "Harika", 92, "Hyderabad"),
    (2, "Rahul", 76, "Chennai"),
    (3, "Priya", 88, "Hyderabad"),
    (4, "Arjun", 64, "Bangalore"),
    (5, "Sneha", 95, "Hyderabad"),
])
conn.commit()

st.subheader("Students Table")
st.dataframe(pd.read_sql("SELECT * FROM students", conn))

question = st.text_input("Question", placeholder="Show students with marks above 80")

if st.button("Get Answer"):
    if not api_key:
        st.warning("Mundhu sidebar lo API key paste chey")
    elif not question:
        st.warning("Question type chey")
    else:
        client = genai.Client(api_key=api_key)
        prompt = f"""
        Table: students(id, name, marks, city)
        Convert this question to one SQLite SELECT query.
        Return only the SQL query, no explanation.
        Question: {question}
        """
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        sql = response.text.strip().replace("```sql", "").replace("```", "").strip()
        st.code(sql, language="sql")
        try:
            result = pd.read_sql(sql, conn)
            st.dataframe(result)
        except Exception as e:
            st.error(e)