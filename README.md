# Text-to-SQL AI

Ask questions in English and get answers from a database. The app converts natural language to SQL using Google Gemini.

## Tech Stack
- Python
- Streamlit
- SQLite
- Pandas
- Google Gemini API

## How it Works
1. User asks a question in English
2. Gemini converts it to a SQL query
3. Query runs on SQLite database
4. Result is shown as a table

## Example
Question: Show students from Hyderabad with marks above 85
SQL: SELECT * FROM students WHERE city = 'Hyderabad' AND marks > 85

## Run Locally
pip install streamlit pandas google-genai
streamlit run app.py
