# 🏏 Cricket Game (Python + MySQL)

This is a simple **Cricket Game** project built in **Class 12** using Python and MySQL.

At that time, I did not know about advanced practices like environment variables or secure credential management, so the project contains **hardcoded database credentials**. I now understand better practices, but I am uploading this project in its original form to reflect my learning journey.

## ⚡ Features
- Toss system (Heads/Tails)
- 2 overs per innings (12 balls max)
- Wickets system (max 2 per innings)
- Match result calculation (win/loss/tie)
- Match history stored in MySQL

## 🚀 Setup
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Ensure MySQL server is running.
3. Update database credentials inside `cricket.py` if needed.
4. Run the game:
   ```bash
   python cricket.py
   ```

## 📊 Example Match Log
```
SNO | DATE       | NAME     | RUN | STATUS
1   | 2025-08-16 | Tanu     | 34  | win
```


