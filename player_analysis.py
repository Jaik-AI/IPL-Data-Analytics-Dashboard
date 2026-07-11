from database import get_connection
import pandas as pd
import matplotlib.pyplot as plt

def player_analysis():

    def create_bar_chart(data,labels,values,title,xlabel,color):
        bars = plt.barh(data[labels],data[values],color = color)
        plt.gca().invert_yaxis()
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel("Players")
        plt.grid(axis='x', alpha = 0.3)
        plt.bar_label(bars)
        return bars

    conn = get_connection()

    orange_cap_query = """SELECT batter , SUM(batsman_runs) AS runs
                        FROM deliveries
                        WHERE batter IS NOT NULL
                        GROUP BY batter
                        ORDER BY runs DESC;"""

    df_1 = pd.read_sql(orange_cap_query,conn)
    print(f"\n{"="*10} ORANGE CAP {"="*10}\n")
    print(f"{"Player":<6} : {df_1['batter'].iloc[0]}")
    print(f"{"Runs":<6} : {df_1['runs'].iloc[0]}")

    print(f"\n{"="*10} TOP 10 RUN SCORERS {"="*10}\n")
    print(f"{'Player':<15}    {'Runs'}")
    print("-----------------------------------------------------")
    for i,row in df_1.head(10).iterrows():
        print(f"{row['batter']:<15} :  {row['runs']}")

    purple_cap_query = """SELECT bowler,
                                SUM(CASE WHEN dismissal_kind IN (
                                'caught','bowled','lbw','stumped','caught and bowled','hit wicket')
                                THEN 1 
                                ELSE 0
                            END
                            )AS wickets
                        FROM deliveries
                        GROUP BY bowler
                        ORDER BY wickets DESC;"""

    df_2 = pd.read_sql(purple_cap_query,conn)
    print(f"\n{"="*10} PURPLE CAP {"="*10}\n")
    print(f"{"Player":<7} : {df_2['bowler'].iloc[0]}")
    print(f"{"Wickets":<7} : {df_2['wickets'].iloc[0]}")

    print(f"\n{"="*10} TOP 10 WICKET TAKERS {"="*10}\n")
    print(f"{'Player':<15}    {'Wickets'}")
    print("-----------------------------------------------------")
    for i,row in df_2.head(10).iterrows():
        print(f"{row['bowler']:<15} :  {row['wickets']}")

    sixes_query = """SELECT batter , COUNT(*) AS sixes
                    FROM deliveries
                    WHERE batsman_runs = 6
                    GROUP BY batter
                    ORDER BY sixes DESC"""
    df_3 = pd.read_sql(sixes_query,conn)
    print(f"\n{"="*10} MOST SIXES {"="*10}\n")
    print(f"{'Player':<15}    {'Sixes'}")
    print("-----------------------------------------------------")
    for i,row in df_3.head(10).iterrows():
        print(f"{row['batter']:<15} :  {row['sixes']}")

    fours_query = """SELECT batter , COUNT(*) AS fours
                    FROM deliveries
                    WHERE batsman_runs = 4
                    GROUP BY batter
                    ORDER BY fours DESC"""
    df_4 = pd.read_sql(fours_query,conn)
    print(f"\n{"="*10} MOST FOURS {"="*10}\n")
    print(f"{'Player':<15}    {'Fours'}")
    print("-----------------------------------------------------")
    for i,row in df_4.head(10).iterrows():
        print(f"{row['batter']:<15} :  {row['fours']}")

    strike_rate_query = """SELECT batter , SUM(CASE
                        WHEN extras_type = 'wides'
                        THEN 0 
                        ELSE 1
                        END
                        ) AS balls,
                    SUM(batsman_runs) AS runs,
                    ROUND(SUM(batsman_runs)*100.0/SUM(CASE WHEN extras_type = 'wides' THEN 0 ELSE 1 END),2) AS strike_rate
                    FROM deliveries
                    GROUP BY batter
                    HAVING balls >=200
                    ORDER BY strike_rate DESC;"""
    df_5 = pd.read_sql(strike_rate_query,conn)
    print(f"\n{"="*10} BEST STRIKE RATE {"="*10}\n")
    print(f"{'Player':<15}  {'Balls':<10} {'Runs':<10} {"Strike Rate":<10}")
    print("-----------------------------------------------------")
    for i,row in df_5.head(10).iterrows():
        print(f"{row['batter']:<15}   {row['balls']:<10} {row['runs']:<10} {row['strike_rate']:<10}")

    economy_rate_query = """SELECT bowler , 
                            ROUND(SUM(CASE WHEN extras_type IN ('wides','noballs') THEN 0 ELSE 1 END)/6.0,2) AS 'overs',
                            SUM(total_runs) AS runs,
                            ROUND(SUM(total_runs)*6.0/SUM(CASE WHEN extras_type IN ('wides','noballs') THEN 0 ELSE 1 END),2) AS economy_rate
                            FROM deliveries
                            GROUP BY bowler
                            HAVING
                                SUM(
                                    CASE
                                        WHEN extras_type IN ('wides','noballs')
                                        THEN 0
                                        ELSE 1
                                    END
                                ) >= 300
                            ORDER BY economy_rate ASC;"""
    economy_df = pd.read_sql(economy_rate_query,conn)
    print(f"\n{"="*10} BEST ECONOMY RATE {"="*10}\n")
    print(f"{'Player':<15}  {'Overs':<10} {'Runs':<10} {"Economy Rate":<10}")
    print("-----------------------------------------------------")
    for i,row in economy_df.head(10).iterrows():
        print(f"{row['bowler']:<15}   {row['overs']:<10} {row['runs']:<10} {row['economy_rate']:<10}")

    player_match_query = """SELECT player_of_match , COUNT(*) AS awards
                            FROM matches
                            GROUP BY player_of_match
                            ORDER BY awards DESC;"""
    player_df = pd.read_sql(player_match_query,conn)
    print(f"\n{"="*10} MOST PLAYER OF THE MATCH {"="*10}\n")
    print(f"{'Player':<15}  {'Awards':<10}")
    print("-----------------------------------------------------")
    for i,row in player_df.head(10).iterrows():
        print(f"{row['player_of_match']:<15}   {row['awards']:<10}")

    boundaries_query = """SELECT batter , 
                        SUM(CASE WHEN batsman_runs IN (6,4) THEN 1 ELSE 0 END) AS boundaries
                        FROM deliveries
                        GROUP BY batter
                        ORDER BY boundaries DESC;"""
    boundaries_df = pd.read_sql(boundaries_query,conn)
    print(f"\n{"="*10} MOST BOUNDARIES {"="*10}\n")
    print(f"{'Player':<15}  {'Boundaries':<10}")
    print("-----------------------------------------------------")
    for i,row in boundaries_df.head(10).iterrows():
        print(f"{row['batter']:<15}   {row['boundaries']:<10}")

    plt.figure(figsize=(16,12))
    plt.suptitle(
            "IPL Player Analysis Dashboard 1",
            fontsize=18,
            fontweight="bold",
            y = 0.98
        )
    #Chart 1
    plt.subplot(2,2,1)
    create_bar_chart(df_1.head(10),'batter','runs','Top 10 Run Scorers','Runs','orange')
    #Chart 2
    plt.subplot(2,2,2)
    create_bar_chart(df_5.head(10),'batter','strike_rate',"Top Strike Rate",'Strike Rate',"gold")

    #Chart 3
    plt.subplot(2,2,3)
    create_bar_chart(df_3.head(10),'batter','sixes',"Most Sixes",'Sixes','red')

    #Chart 4
    plt.subplot(2,2,4)
    create_bar_chart(df_4.head(10),'batter','fours','Most Fours','Fours','green')
    plt.tight_layout()
    plt.subplots_adjust(hspace=0.3, wspace=0.3)
    plt.savefig("charts/player_analysis-1.png", dpi=150, bbox_inches='tight')
    plt.show()

    plt.figure(figsize=(16,12))
    plt.suptitle(
            "IPL Player Analysis Dashboard 2",
            fontsize=18,
            fontweight="bold",
            y = 0.98
        )
    #Chart 5
    plt.subplot(2,2,1)
    create_bar_chart(df_2.head(10),'bowler','wickets','Top 10 Wicket Takers','Wickets',"purple")

    #Chart 6
    plt.subplot(2,2,2)
    create_bar_chart(economy_df.head(10),'bowler','economy_rate','Top Economy Rate',"Economy Rate","deepskyblue")

    #Chart 7
    plt.subplot(2,2,3)
    create_bar_chart(boundaries_df.head(10),'batter','boundaries','Top Boundaries','Boundaries','crimson')

    #Chart 8
    plt.subplot(2,2,4)
    create_bar_chart(player_df.head(10),'player_of_match','awards',"Most Player Of The Match",'Player of the Match','violet')
    plt.tight_layout()
    plt.subplots_adjust(hspace=0.3, wspace=0.3)
    plt.savefig("charts/player_analysis-2.png", dpi=150, bbox_inches='tight')
    plt.show()
    conn.close()

if __name__ == "__main__":
    player_analysis()