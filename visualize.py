import sqlite3
import pandas as pd
import plotly.express as px

conn = sqlite3.connect("logs.db")
df = pd.read_sql_query("SELECT * FROM logs", conn)
conn.close()

fig = px.histogram(df, x="Service", color="Severity", title="Error Frequency by Service")
fig.show()