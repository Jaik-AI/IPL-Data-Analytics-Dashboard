import sqlite3
import pandas as pd


def create_database():
    matches = pd.read_csv("data/matches.csv")
    deliveries = pd.read_csv("data/deliveries.csv")
    
    team_mapping = {
    "Royal Challengers Bangalore": "Royal Challengers Bangalore",
    "Royal Challengers Bengaluru": "Royal Challengers Bangalore",
    "Delhi Daredevils": "Delhi Capitals",
    "Delhi Capitals": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Punjab Kings": "Punjab Kings",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Rising Pune Supergiant": "Rising Pune Supergiant"
    }

    for col in ['team1', 'team2', 'toss_winner', 'winner']:
        matches[col] = matches[col].map(team_mapping).fillna(matches[col])

    for col in ['batting_team', 'bowling_team']:
        deliveries[col] = deliveries[col].map(team_mapping).fillna(deliveries[col])
        conn = sqlite3.connect("database/ipl.db")

    matches.to_sql("matches",conn,if_exists="replace",index=False)
    deliveries.to_sql("deliveries",conn,if_exists="replace",index=False)

    conn.close()

def get_connection():
    conn = sqlite3.connect("database/ipl.db")
    return conn