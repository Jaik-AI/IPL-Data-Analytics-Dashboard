from database import create_database
from team_analysis import team_analysis
from player_analysis import player_analysis
from match_analysis import match_analysis

def main():
    create_database()
    
    while(True):
        print(f"\n{"="*10}  IPL DATA ANALYSIS {"="*10}\n")
        print("1. Team Analysis")
        print("2. Player Analysis")
        print("3. Match Analysis")
        print("4. Run All Analysis")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice:"))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if(choice==1):
            team_analysis()
        elif(choice==2):
            player_analysis()
        elif(choice==3):
            match_analysis()
        elif(choice==4):
            team_analysis()
            player_analysis()
            match_analysis()
        elif(choice==5):
            print("Thank you for using IPL Data Analyis.")
            break
        else:
            print("Invalid choice. Try again")

if __name__ == "__main__":
    main()

