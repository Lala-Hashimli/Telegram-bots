# 📝 Telegram To-Do List Bot  

This is a **Telegram To-Do List Bot** built with [Aiogram](https://docs.aiogram.dev/) that allows users to create, view, and manage their weekly plans easily.  
It stores tasks in a `user_plans.json` file and provides commands and inline keyboards for smooth interaction.  

---

## 🚀 Features  

✅ Greeting messages based on the time of day (Good morning/afternoon/evening)  
✅ `/start` – Show main menu  
✅ `/help` – Get help instructions  
✅ Create a daily to-do list with tasks  
✅ View saved plans by day or for today  
✅ Remove tasks by ID  
✅ Clear all saved plans  
✅ Inline keyboards for creating and viewing plans  

---

## 📂 Project Structure  
project/
│── config.py # Bot token & configurations
│── keyboards.py # Inline and reply keyboards
│── main.py # Bot main logic
│── user_plans.json # Stored user plans (auto-created)
│── README.md # Project documentation

# Create and activate virtual environment

python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

# Add your bot token in config.py
TELEGRAM_BOT_API_TOKEN = "YOUR_BOT_TOKEN_HERE"


# Run the Bot
python weekwise_bot.py

# Usage

/start → Open menu
/help → Show help message
/add HH:MM Task name → Add a task for the selected day
/done → Finish adding plans
/view → View plans by day
/today → Show today’s tasks
/list Monday → Show tasks for a specific day
/remove [id] → Remove task by ID
/clearall → Delete all saved plans

