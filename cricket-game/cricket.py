import random
import mysql.connector

print("""
---
WELCOME TO CRICKET GAME
---
""")

mydb = mysql.connector.connect(host='localhost', user='root', passwd="7120")
mycursor = mydb.cursor()

# Database setup
mycursor.execute("CREATE DATABASE IF NOT EXISTS cricket")
mycursor.execute("USE cricket")
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS cricket (
        sno INT NOT NULL,
        date DATE NOT NULL,
        name VARCHAR(25) NOT NULL,
        run INT NOT NULL,
        status VARCHAR(25) NOT NULL
    )
""")
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS sno (id INT NOT NULL)
""")
mydb.commit()

# Initialize 'sno' table if empty
mycursor.execute("SELECT * FROM sno")
if not mycursor.fetchall():
    mycursor.execute("INSERT INTO sno VALUES (0)")
    mydb.commit()

while True:
    print("""
1. LOGIN
2. INSTRUCTIONS
3. DATA
4. EXIT
""")
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        name = input("Enter your name: ")
        print("\n--- Start Game ---")
        
        # Toss
        print("\nHere comes the Toss")
        toss = input("Choose heads or tails: ")
        random_toss = random.randint(1, 2)  # 1=Heads, 2=Tails
        random_opt = random.randint(1, 2)   # 1=Bat, 2=Ball
        
        if (random_toss == 1 and toss == "heads") or (random_toss == 2 and toss == "tails"):
            print("\nYou won the toss")
            u_opt = input("Choose bat or ball: ")
        else:
            print("\nYou lost the toss")
            u_opt = "bat" if random_opt == 1 else "ball"
            print("Computer chooses to %s" % u_opt)

        # First Innings
        print("\n--- First Innings Begins ---")
        runs_1 = wickets_1 = balls_1 = 0
        bat_first = "You" if u_opt == "bat" else "Computer"
        
        while wickets_1 < 2 and balls_1 < 12:
            u_choice = int(input("\nChoose any number from 1 to 6: "))
            c_choice = random.randint(1, 6)
            
            if u_choice < 1 or u_choice > 6:
                print("\nPlease choose a value from 1 to 6.")
                continue
                
            print("Your choice: %s\nComputer's choice: %s" % (u_choice, c_choice))
            
            if u_choice == c_choice:
                wickets_1 += 1
            else:
                runs_1 += u_choice if bat_first == "You" else c_choice
            
            print("\nScore = %s/%s" % (runs_1, wickets_1))
            balls_1 += 1
            
            if balls_1 in (6, 12):
                print("End of Over %s" % (balls_1 // 6))
        
        print("\n--- End of Innings ---")
        print("Final Score: %s/%s" % (runs_1, wickets_1))
        print("\n%s needs %s runs to win." % (bat_first, runs_1 + 1))

        # Second Innings
        print("\n--- Second Innings Begins ---")
        runs_2 = wickets_2 = balls_2 = 0
        target = runs_1 + 1
        
        while wickets_2 < 2 and balls_2 < 12 and runs_2 < target:
            u_choice = int(input("\nChoose any number from 1 to 6: "))
            c_choice = random.randint(1, 6)
            
            if u_choice < 1 or u_choice > 6:
                print("\nPlease choose a value from 1 to 6.")
                continue
                
            print("Your choice: %s\nComputer's choice: %s" % (u_choice, c_choice))
            
            if u_choice == c_choice:
                wickets_2 += 1
            else:
                runs_2 += u_choice if bat_first == "Computer" else c_choice
            
            print("\nScore = %s/%s" % (runs_2, wickets_2))
            balls_2 += 1
            
            if balls_2 in (6, 12):
                print("End of Over %s" % (balls_2 // 6))
            if runs_2 < target and balls_2 < 12 and wickets_2 < 2:
                print("To win: %s runs needed from %s balls." % (target - runs_2, 12 - balls_2))
        
        print("\n--- End of Innings ---")
        
        # Match Result
        print("\n~~~~~~~~ Result ~~~~~~")
        if runs_1 > runs_2:
            if bat_first == "You":
                print("\nCongratulations! You won by %s runs." % (runs_1 - runs_2))
                status = "win"
            else:
                print("\nBetter luck next time! Computer won by %s runs." % (runs_1 - runs_2))
                status = "loss"
            score = runs_1
        elif runs_2 > runs_1:
            if bat_first == "Computer":
                print("\nCongratulations! You won by %s wickets." % (2 - wickets_2))
                status = "win"
            else:
                print("\nBetter luck next time! Computer won by %s wickets." % (2 - wickets_2))
                status = "loss"
            score = runs_2
        else:
            print("\nThe Match is a Tie.")
            status = "tie"
            score = runs_1
        
        # Save to database
        mycursor.execute("SELECT * FROM sno")
        t_id = mycursor.fetchone()[0] + 1
        mycursor.execute("""
            INSERT INTO cricket VALUES (%s, NOW(), %s, %s, %s)
        """, (t_id, name, score, status))
        mycursor.execute("UPDATE sno SET id = %s", (t_id,))
        mydb.commit()
    
    elif ch == 2:
        print("""
>>>>>>> Game of Cricket <<<<<<<

Instructions:
1. Choose a number (1-6) when batting/bowling.
2. Matching numbers = wicket lost.
3. 2 overs (12 balls) per innings.
4. Max 2 wickets per innings.
""")
    
    elif ch == 3:
        print("SNO | DATE       | NAME     | RUN | STATUS")
        mycursor.execute("SELECT * FROM cricket")
        for row in mycursor:
            print("%s | %s | %s | %s | %s" % (row[0], row[1], row[2], row[3], row[4]))
    
    elif ch == 4:
        break

mycursor.close()
mydb.close()
