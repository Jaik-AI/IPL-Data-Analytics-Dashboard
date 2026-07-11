from database import get_connection
import pandas as pd
import matplotlib.pyplot as plt

def match_analysis():

        conn = get_connection()

        total_match_query = """SELECT COUNT(*) AS total_matches
                        FROM matches"""

        total_match_df = pd.read_sql(total_match_query,conn)
        print(f"\n{"="*10} TOTAL MATCHES {"="*10}\n")
        print(f"Total Matches : {total_match_df['total_matches'].iloc[0]}")

        season_match_query = """SELECT season , COUNT(*) AS matches
                                FROM matches
                                GROUP BY season
                                ORDER BY season"""

        season_match_df = pd.read_sql(season_match_query,conn)
        print(f"\n{"="*10}  MATCHES PLAYED EACH SEASON {"="*10}\n")
        print(f"{'Season':<10}   {"Matches":<10}")
        print("---------------------")
        for i, row in season_match_df.iterrows():
                print(f"{row['season']:<10}:   {row['matches']:<10}")

        toss_decision_query = """SELECT toss_decision , COUNT(*) AS matches
                                FROM matches
                                GROUP BY toss_decision;"""

        toss_decision_df = pd.read_sql(toss_decision_query,conn)
        print(f"\n{"="*10}  TOSS DECISION ANALYSIS {"="*10}\n")
        print(f"{'Decision':<10}   {"Matches":<10}")
        print("----------------------")
        for i, row in toss_decision_df.iterrows():
                print(f"{row['toss_decision']:<10}:   {row['matches']:<10}")

        bat_chase_query = """SELECT 
                                SUM(CASE WHEN result = 'runs' THEN 1 ELSE 0 END) AS bat_wins,
                                SUM(CASE WHEN result = 'wickets' THEN 1 ELSE 0 END)AS chase_wins,
                                SUM(CASE WHEN result = 'no result' THEN 1 ELSE 0 END )AS no_result
                                FROM matches;"""

        bat_chase_df = pd.read_sql(bat_chase_query,conn)
        print(f"\n{"="*10}  BAT FIRST VS CHASE WINS {"="*10}\n")
        print(f"{"Bat First Wins":<15} : {bat_chase_df['bat_wins'].iloc[0]}")
        print(f"{"Chasing Wins":<15} : {bat_chase_df['chase_wins'].iloc[0]}")
        print(f"{"No result":<15} : {bat_chase_df['no_result'].iloc[0]}")

        highest_team_query = """SELECT d.batting_team AS team,
                                d.inning,
                                m.season AS 'season',
                                m.venue AS 'venue',
                                SUM(d.total_runs) AS runs,
                                d.match_id AS id
                        FROM deliveries d
                        JOIN matches m ON m.id = d.match_id
                        WHERE inning IN(1,2)
                        GROUP BY d.match_id,d.inning,d.batting_team
                        ORDER BY runs DESC
                        LIMIT 1;"""

        highest_team_df = pd.read_sql(highest_team_query,conn)
        print(f"\n{"="*10}  HIGHEST TEAM SCORE {"="*10}\n")
        print(f"{"Team":<10} : {highest_team_df['team'].iloc[0]}")
        print(f"{"Runs":<10} : {highest_team_df['runs'].iloc[0]}")
        print(f"{"Match ID":<10} : {highest_team_df['id'].iloc[0]}")
        print(f"{"Season":<10} : {highest_team_df['season'].iloc[0]}")
        print(f"{"Venue":<10} : {highest_team_df['venue'].iloc[0]}")

        lowest_team_query = """SELECT d.batting_team AS team,
                                d.inning,
                                m.season AS 'season',
                                m.venue AS 'venue',
                                SUM(d.total_runs) AS runs,
                                d.match_id AS id
                        FROM deliveries d
                        JOIN matches m ON m.id = d.match_id
                        WHERE inning IN(1,2)
                        GROUP BY d.match_id,d.inning,d.batting_team
                        ORDER BY runs ASC
                        LIMIT 1;"""

        lowest_team_df = pd.read_sql(lowest_team_query,conn)
        print(f"\n{"="*10}  LOWEST TEAM SCORE {"="*10}\n")
        print(f"{"Team":<10} : {lowest_team_df['team'].iloc[0]}")
        print(f"{"Runs":<10} : {lowest_team_df['runs'].iloc[0]}")
        print(f"{"Match ID":<10} : {lowest_team_df['id'].iloc[0]}")
        print(f"{"Season":<10} : {lowest_team_df['season'].iloc[0]}")
        print(f"{"Venue":<10} : {lowest_team_df['venue'].iloc[0]}")

        run_margin_query = """SELECT winner , result_margin
                                FROM matches
                                WHERE result = 'runs'
                                ORDER BY result_margin DESC
                                LIMIT 1"""

        run_margin_df = pd.read_sql(run_margin_query,conn)
        print(f"\n{"="*10}  BIGGEST WIN BY RUNS {"="*10}\n")
        print(f"{"Winner":<10} : {run_margin_df['winner'].iloc[0]}")
        print(f"{"Margin":<10} : {run_margin_df['result_margin'].iloc[0]}")

        wicket_margin_query = """SELECT winner , result_margin
                                FROM matches
                                WHERE result = 'wickets'
                                ORDER BY result_margin DESC
                                LIMIT 1"""

        wicket_margin_df = pd.read_sql(wicket_margin_query,conn)
        print(f"\n{"="*10}  BIGGEST WIN BY WICKETS {"="*10}\n")
        print(f"{"Winner":<10} : {wicket_margin_df['winner'].iloc[0]}")
        print(f"{"Margin":<10} : {wicket_margin_df['result_margin'].iloc[0]}")

        most_venue_query = """SELECT venue , COUNT(*) AS total_matches
                                FROM matches
                                GROUP BY venue
                                ORDER BY total_matches DESC
                                LIMIT 10;"""

        most_venue_df = pd.read_sql(most_venue_query,conn)
        print(f"\n{"="*10}  MOST MATCHES BY VENUE {"="*10}\n")
        print(f"{"Venue":<45} {"Matches"}")
        print("------------------------------------------------------")
        for i , row in most_venue_df.iterrows():
                print(f"{row['venue']:<45}  {row['total_matches']}")

        plt.figure(figsize=(16,12))
        plt.suptitle(
        "IPL Match Analysis Dashboard",
        fontsize=18,
        fontweight="bold",
        y=0.98
        )
        #Chart 1
        plt.subplot(2,2,1)
        plt.bar(season_match_df['season'],season_match_df['matches'],color = 'royalblue')
        plt.title("Matches Played Per Season")
        plt.xlabel("Seasons")
        plt.ylabel("Matches")
        plt.xticks(rotation=45)
        plt.grid(axis="y", alpha=0.3)

        #Chart 2
        plt.subplot(2,2,2)
        toss_colors = ['orange','green']
        plt.pie(toss_decision_df['matches'],labels=toss_decision_df['toss_decision'],autopct='%1.1f%%',startangle=90,colors = toss_colors)
        plt.title("Toss Decision")

        #Chart 3
        plt.subplot(2,2,3)
        bat_colors = ["tomato","dodgerblue","gray"]
        labels = ['Bat First','Chasing','No Result']
        bat_chase = [bat_chase_df['bat_wins'].iloc[0],bat_chase_df['chase_wins'].iloc[0],bat_chase_df['no_result'].iloc[0]]
        plt.pie(bat_chase,labels=labels,autopct='%1.1f%%',startangle=90,colors=bat_colors)
        plt.title("Bat First vs Chasing Wins")

        #Chart 4
        plt.subplot(2,2,4)
        plt.barh(most_venue_df['venue'],most_venue_df['total_matches'],color ='darkgreen')
        plt.gca().invert_yaxis()
        plt.grid(axis='x',alpha = 0.3)
        plt.title("Top 10 Venues")
        plt.xlabel("Total Matches")
        plt.ylabel("Venue")
        plt.tight_layout()
        plt.subplots_adjust(hspace=0.4, wspace=0.35)
        plt.savefig("charts/match_analysis.png", dpi=150, bbox_inches='tight')
        plt.show()
        conn.close()

if __name__ == "__main__":
        match_analysis()