import random
import sqlite3
import pandas as pd

print("\n---------- Start Game ----------")

conn = sqlite3.connect('cricket.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS match_history (
        Innings INTEGER,
        Ball_Num INTEGER,
        Batter TEXT,
        Bowler TEXT,
        User_Choice INTEGER,
        Comp_Choice INTEGER,
        Outcome TEXT,
        Total_Score TEXT
    )
''')
conn.commit()

current_match_data = []

print("\nHere comes the Toss")
toss = (input("Choose heads or tails: ")).lower()
 
random_toss = random.randint(1,2)
random_opt = random.randint(1,2)
 
u_opt = ""
c_opt = ""
 
if (random_toss == 1 and toss == "heads") or (random_toss == 2 and toss == "tails"):
    print("\nYou won the toss")
    u_opt = (input("Choose bat or ball: ")).lower()
else:
    print("\nYou lost the toss")
    if random_opt == 1:
        c_opt = "bat"
        print("Computer chose to", c_opt)
    else:
        c_opt = "ball"
        print("Computer chose to", c_opt)

if u_opt == "bat" or c_opt == "ball":
    Bat_first = "You"
    Ball_first = "Computer"
else:
    Bat_first = "Computer"
    Ball_first = "You"

print(f"\n---------- First Innings Begins ({Bat_first} Batting) ----------")
 
runs_1 = 0
wickets_1 = 0
balls_1 = 0
TOTAL_BALLS = 30

while wickets_1 != 4 and balls_1 != TOTAL_BALLS:
    u_choice = int(input("\nChoose any number from 1 to 6 (or 7 to exit): "))
    if u_choice == 7:
        exit()
        
    if u_choice < 1 or u_choice > 6:
        print("Invalid choice! Enter a number between 1 and 6.")
        continue

    c_choice = random.randint(1,6)
    print("Your choice: ", u_choice, "\nComputer's choice: ", c_choice)
 
    if u_choice == c_choice:
        wickets_1 += 1
        outcome = "OUT"
    else:
        if Bat_first == "You":
            runs_1 += u_choice
            outcome = str(u_choice)
        else:
            runs_1 += c_choice
            outcome = str(c_choice)
            
    balls_1 += 1
    score_str = f"{runs_1}/{wickets_1}"
    print(f"\nScore = {score_str}")
    print("Balls remaining: ", TOTAL_BALLS - balls_1)

    current_match_data.append({
        "Innings": 1, "Ball_Num": balls_1, "Batter": Bat_first, "Bowler": Ball_first,
        "User_Choice": u_choice, "Comp_Choice": c_choice, "Outcome": outcome, "Total_Score": score_str
    })

print("\n---------- End of 1st Innings ----------") 
print(f"Final Score: Runs = {runs_1}, Wickets = {wickets_1}")
print(f"\n{Ball_first} needs {runs_1 + 1} runs to win.")
 
print(f"\n---------- Second Innings Begins ({Ball_first} Batting) ----------")
 
runs_2 = 0
wickets_2 = 0
balls_2 = 0
Bat_second = Ball_first
Ball_second = Bat_first
 
while wickets_2 != 4 and balls_2 != TOTAL_BALLS and runs_2 <= runs_1:
    u_choice = int(input("\nChoose any number from 1 to 6 (or 7 to exit): "))
    if u_choice == 7:
        exit()
        
    if u_choice < 1 or u_choice > 6:
        print("Invalid choice! Enter a number between 1 and 6.")
        continue

    c_choice = random.randint(1,6)
    print("Your choice: ", u_choice, "\nComputer's choice: ", c_choice)
 
    if u_choice == c_choice:
        wickets_2 += 1
        outcome = "OUT"
    else:
        if Bat_second == "You":
            runs_2 += u_choice
            outcome = str(u_choice)
        else:
            runs_2 += c_choice
            outcome = str(c_choice)
 
    balls_2 += 1
    score_str = f"{runs_2}/{wickets_2}"
    print(f"\nScore = {score_str}")
 
    if runs_2 <= runs_1 and balls_2 < TOTAL_BALLS and wickets_2 != 4:
        print(f"To win: {runs_1 - runs_2 + 1} runs needed from {TOTAL_BALLS - balls_2} balls.")

    current_match_data.append({
        "Innings": 2, "Ball_Num": balls_2, "Batter": Bat_second, "Bowler": Ball_second,
        "User_Choice": u_choice, "Comp_Choice": c_choice, "Outcome": outcome, "Total_Score": score_str
    })
 
print("\n---------- End of 2nd Innings ----------") 
print(f"Final Score: Runs = {runs_2}, Wickets = {wickets_2}")
 
print("\n~~~~~~~~~~ Result ~~~~~~~~~~")
if runs_1 > runs_2:
    if Bat_first == "You": 
        print(f"\nCongratulations! You won the Match by {runs_1 - runs_2} runs.")
    else:
        print(f"\nBetter luck next time! The Computer won the Match by {runs_1 - runs_2} runs.") 
elif runs_2 > runs_1:
    if Bat_second == "You":
        print(f"\nCongratulations! You won the Match by {4 - wickets_2} wickets.")
    else:
        print(f"\nBetter luck next time! The computer won the Match by {4 - wickets_2} wickets.")
else:
    print("The Match is a Tie.\nNo one Wins.")

print("\nTHANKS FOR PLAYING :) AND HAVE A NICE DAY")

df = pd.DataFrame(current_match_data)

print("\n[Pandas Data Framework Generated successfully!]")
print(df.head(5))

df.to_sql('match_history', conn, if_exists='append', index=False)
conn.close()
print("\n[Data successfully saved to permanent DBMS file: 'cricket.db']")
