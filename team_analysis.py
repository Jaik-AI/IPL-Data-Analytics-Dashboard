from database import get_connection
import pandas as pd
import matplotlib.pyplot as plt

def team_analysis():
    def create_bar_chart(data,labels,values,title,xlabel,color):
        bars = plt.barh(data[labels],data[values],color = color)
        plt.gca().invert_yaxis()
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel("Teams")
        plt.grid(axis='x', alpha = 0.3)
        plt.bar_label(bars)
        return bars

    conn = get_connection()
    plt.figure(figsize=(18,15))
    plt.suptitle(
        "IPL Team Analysis Dashboard",
        fontsize=18,
        fontweight="bold",
        y = 0.98
    )
    team_names = {
        "Mumbai Indians": "MI",
        "Chennai Super Kings": "CSK",
        "Royal Challengers Bangalore": "RCB",
        "Royal Challengers Bengaluru": "RCB",
        "Kolkata Knight Riders": "KKR",
        "Sunrisers Hyderabad": "SRH",
        "Delhi Capitals": "DC",
        "Delhi Daredevils": "DD",
        "Kings XI Punjab": "KXIP",
        "Punjab Kings": "PBKS",
        "Rajasthan Royals": "RR",
        "Lucknow Super Giants": "LSG",
        "Gujarat Titans": "GT",
        "Gujarat Lions": "GL",
        "Deccan Chargers": "DCG",
        "Pune Warriors": "PW",
        "Rising Pune Supergiants": "RPS",
        "Rising Pune Supergiant": "RPSG",
        "Kochi Tuskers Kerala": "KTK"
    }

    print(f"\n{"="*10} TOTAL MATCHES PLAYED {"="*10}\n")
    query_1 = """SELECT team , COUNT(*) as matches_played
                 FROM (SELECT team1 AS team FROM matches
                       UNION ALL
                       SELECT team2 AS team FROM matches
                       )AS all_teams
                GROUP BY team
                ORDER BY matches_played DESC"""
    df_1 = pd.read_sql(query_1,conn)

    print(f"{"Team":<28}   {"Match Played":<10}")
    print("-----------------------------------------------------")
    for index , row in df_1.iterrows():
        print(f"{row["team"]:<28}:   {row['matches_played']:<10}")

    print(f"\n{"="*10} TOTAL MATCHES WON {"="*10}\n")
    query_2 = """SELECT winner, COUNT(*) AS Total_wins 
                  FROM matches
                  WHERE winner IS NOT NULL 
                  GROUP BY winner 
                ORDER BY Total_wins DESC ;"""
    df_2 = pd.read_sql(query_2,conn)
    print(f"{"Team":<28}   {"Match Won":<10}")
    print("-----------------------------------------------------")
    for i,row in df_2.iterrows():
        print(f"{row['winner']:<28}:   {row['Total_wins']:<10}")


    print(f"\n{"="*10} WIN PERCENTAGE {"="*10}\n")
    query_3 = """SELECT team , COUNT(*) AS played,
                    SUM(CASE WHEN winner = team THEN 1 ELSE 0 END) AS wins,
                    ROUND(CAST(SUM(CASE WHEN winner = team THEN 1 ELSE 0 END)AS FLOAT)/COUNT(*)*100,2) AS win_percentage
              FROM (SELECT team1 AS team , winner FROM matches
                    UNION ALL
                    SELECT team2 AS team , winner FROM matches
                    )AS all_teams
              GROUP BY team 
              ORDER BY win_percentage DESC ;"""
    df_3 = pd.read_sql(query_3,conn)
    print(f"{"Team":<28} {"Played":<5} {"Won":<5} {"Win Percentage":<5}")
    print("-----------------------------------------------------")
    for index , row in df_3.iterrows():
        print(f"{row["team"]:<28} {row['played']:<5}  {row['wins']:<5}  {row['win_percentage']:<5}%")


    print(f"\n{"="*10} TOSS WINS {"="*10}\n")
    query_4 = """SELECT toss_winner , COUNT(*) AS toss_wins
             FROM matches
             GROUP BY toss_winner
             ORDER BY toss_wins DESC ;"""
    df_4 = pd.read_sql(query_4,conn)
    print(f"{"Team":<28}  {"Toss Wins":<5}")
    print("-----------------------------------------------------")
    for index , row in df_4.iterrows():
        print(f"{row["toss_winner"]:<28}:  {row['toss_wins']:<5}")


    print(f"\n{"="*10} TOSS IMPACT {"="*10}\n")
    query_5 = """SELECT COUNT(*) AS Total_matches,
             SUM(CASE WHEN winner = toss_winner THEN 1 ELSE 0 END) AS Toss_winner_won,
             COUNT(*)-SUM(CASE WHEN winner = toss_winner THEN 1 ELSE 0 END) AS Toss_winner_lost,
             ROUND(CAST(SUM(CASE WHEN winner = toss_winner THEN 1 ELSE 0 END)AS FLOAT)/COUNT(*)*100,2)AS Winning_percentage,
             ROUND(CAST(SUM(CASE WHEN winner != toss_winner THEN 1 ELSE 0 END)AS FLOAT)/COUNT(*)*100,2)AS Losing_percentage
             FROM matches
             WHERE winner IS NOT NULL ;"""
    df_5 = pd.read_sql(query_5,conn)
    print(f"{"Total Matches":<20}: {df_5['Total_matches'].iloc[0]}")
    print(f"{"Toss Winner Won":<20}: {df_5['Toss_winner_won'].iloc[0]}")
    print(f"{"Toss Winner Lost":<20}: {df_5['Toss_winner_lost'].iloc[0]}")
    print(f"{"Winning Percentage":<20}: {df_5['Winning_percentage'].iloc[0]}%")
    print(f"{"Losing Percentage":<20}: {df_5['Losing_percentage'].iloc[0]}%")

    print(f"\n{"="*10} TEAM-WISE AVERAGE SCORE {"="*10}\n")
    query_6 = """SELECT batting_team,
                    COUNT(*) AS innings_played,
             ROUND(AVG(total_runs),2) AS avg_inning_score
             FROM (SELECT match_id , inning, batting_team, SUM(total_runs) AS total_runs  
                   FROM deliveries
                   WHERE inning IN (1,2)
                   GROUP BY match_id,inning,batting_team
                    )AS innings_score
            GROUP BY batting_team
            ORDER BY avg_inning_score DESC ;"""
    df_6 = pd.read_sql(query_6,conn)
    print(f"{"Team":<30} {"Innings":<10}{"Average Score":<15}")
    print("-----------------------------------------------------")
    for i ,row in df_6.iterrows():
        print(f"{row['batting_team']:<30} {row['innings_played']:<10} {row['avg_inning_score']}")

    print(f"\n{"="*10} MOST SUCCESSFUL TEAM {"="*10}\n")
    print(f"Team : {df_2['winner'].iloc[0]}")
    print(f"Wins : {df_2['Total_wins'].iloc[0]}")

    print(f"\n{"="*10} BEST WIN PERCENTAGE TEAM {"="*10}\n")
    print(f"{"Team":<14} : {df_3['team'].iloc[0]}")
    print(f"{"Matches Played":<14} : {df_3['played'].iloc[0]}")
    print(f"{"Matches Won":<14} : {df_3['wins'].iloc[0]}")
    print(f"{"Win Percentage":<14} : {df_3['win_percentage'].iloc[0]}%")
    #Bar 1
    plt.subplot(3,2,1)
    df_1["team"] = df_1["team"].replace(team_names)
    create_bar_chart(df_1.head(10),'team','matches_played',"Total Matches Played ","Matches Played",'blue')
    #Bar 2
    plt.subplot(3,2,2)
    df_2["winner"] = df_2["winner"].replace(team_names)
    create_bar_chart(df_2.head(10),'winner','Total_wins',"Total Matches Won ","Matches Won",'green')
    #Bar 3
    plt.subplot(3,2,3)
    df_3['team'] = df_3['team'].replace(team_names)
    create_bar_chart(df_3.head(10),'team','win_percentage',"Win Percentage By Teams","Win Percentage",'orange')
    #Bar 4
    plt.subplot(3,2,4)
    df_4["toss_winner"] = df_4['toss_winner'].replace(team_names)
    create_bar_chart(df_4.head(10),'toss_winner','toss_wins',"Toss Wins by Team","Number of Toss Wins",'purple')

    #Bar 5
    plt.subplot(3,2,5)
    df_6["batting_team"] = df_6["batting_team"].replace(team_names)
    create_bar_chart(df_6.head(10),'batting_team','avg_inning_score',"Average Innings Score","Average Scores",'red')
    plt.tight_layout()
    plt.subplots_adjust(hspace=0.6, wspace=0.3)
    plt.savefig("charts/team_analysis.png", dpi=150, bbox_inches='tight')
    plt.show()
    conn.close()

if __name__ == "__main__":
    team_analysis()