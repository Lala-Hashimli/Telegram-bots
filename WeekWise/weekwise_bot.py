import asyncio
import time
import json
import os

from keyboards import *
from datetime import datetime
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from config import *


bot = Bot(token = TELEGRAM_BOT_API_TOKEN)
dp = Dispatcher()



def get_greet():
    # current_time = int(datetime.now().strftime("%H"))
    current_time = datetime.now().hour
    if 5 <= current_time < 12:
        return "Good morning 🌇"
    elif 12 <= current_time < 18:
        return "Good afternoon 🌆"
    else:
        return "Good evening 🏙"

# greet
greet_list = ["salam", "salam aleykum", "hello", "hi"]

@dp.message(F.text.lower().in_(greet_list))
async def greet_start(message: Message):
    await message.answer(f"{get_greet()}")
    time.sleep(.7)
    await message.answer("How can I help you today? Choose one of the options below to get started:",
        reply_markup = catalog
    )


# /start
@dp.message(F.text == "/start")
async def start(message: Message):
    await message.reply(
        "How can I help you today? Choose one of the options below to get started:",
        reply_markup = catalog
    )


# Help
@dp.callback_query(F.data == "help")
async def show_help_callback(callback: CallbackQuery):
    await callback.message.answer(HELP_TEXT, parse_mode="Markdown")
    await callback.answer()

@dp.message(F.text == "/help")
async def show_help(message: Message):
    await message.answer(HELP_TEXT, parse_mode="Markdown")

temp_data = {}

# create to do list
@dp.callback_query(F.data == "create_todo")
async def create_plans(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    temp_data[user_id] = {"mode": "add"}
    
    await callback.message.answer(
        "Please, Chooese a day for plans:",
        reply_markup = ceate_day_plan
    )
    await callback.answer()
    

# choose day
@dp.callback_query(F.data.startswith("day_"))
async def day_callback(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    selected_day = callback.data.split("_")[1]
    day = selected_day.capitalize()

    mode = temp_data.get(user_id, {}).get("mode")

    if mode == "add":
        temp_data[user_id]["day"] = day
        await callback.message.answer(f"Now write plan for {day}:")
        await callback.answer()
        return

    elif mode == "view":
        if not os.path.exists("user_plans.json") or os.path.getsize("user_plans.json") == 0:
            await callback.message.answer("You don't have any saved plans.")
            await callback.answer()
            return

        with open("user_plans.json", "r") as f:
            data = json.load(f)

        if user_id not in data:
            await callback.message.answer("You don't have any saved plans.")
            await callback.answer()
            return

        if selected_day == "all":
            msg = "Your plans for all days:\n\n"
            for day_name, tasks in data[user_id].items():
                msg += f"📅 {day_name.capitalize()}:\n"
                if tasks:
                    for index, task in enumerate(tasks, start=1):
                        msg += f"{index}. ⏰{task['time']} {task['task']}\n"
                else:
                    msg += "No tasks.\n"
                msg += "\n"
        else:
            if day not in data[user_id] or not data[user_id][day]:
                await callback.message.answer(f"You don't have any plans for {day}.")
                await callback.answer()
                return

            msg = f"Your plans for {day}:\n"
            for index, task in enumerate(data[user_id][day], start=1):
                msg += f"{index}. ⏰{task['time']} {task['task']}\n"

        await callback.message.answer(msg)
        await callback.answer()
        return

    else:
        await callback.answer()
        return

# add plann
@dp.message(F.text.startswith("/add"))
async def add_plan(message: Message):
    user_id = str(message.from_user.id)
    text = message.text.replace("/add", "").strip()
    
    if user_id not in temp_data:
        await message.answer("Please select a day first")
        await message.answer("Please, Chooese a day for plans:",
            reply_markup = ceate_day_plan
        )
        return
    day = temp_data[user_id]["day"]
    
    if os.path.exists("user_plans.json") and os.path.getsize("user_plans.json") > 0:
        with open("user_plans.json", "r") as f:
            data = json.load(f)
    else:
        data = {}


    data.setdefault(user_id, {})
    data[user_id].setdefault(day, [])

    plan_id = len(data[user_id][day]) + 1

    parts = text.split("--")
    plan_text = parts[0].strip()
    
    time_str, *task_words = plan_text.split()
    time_str = time_str.replace('.', ':')
    task_time = datetime.strptime(time_str, "%H:%M").strftime("%H:%M")
    task_text = " ".join(task_words)



    data[user_id][day].append({
        "id": plan_id,
        "time": task_time,
        "task": task_text
    })


    msg = f"Your plan for {day} added successfully!✅\n\n"
    for index, plan in enumerate(data[user_id][day], start=1):
        msg += f"{index}. ⏰{plan['time']} {plan['task']}\n"
        
    await message.answer(msg)
    
    with open("user_plans.json", "w") as f:
            json.dump(data, f, indent=2)



# /done
@dp.message(F.text == "/done")
async def stop_plan(message: Message):
    user_id = str(message.from_user.id)
    if user_id in temp_data:
        del temp_data[user_id]
        await message.answer("Your plan is saved successfully")


# view
@dp.callback_query(F.data == "view_todo")
async def view_todo_handler(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    temp_data[user_id] = {"mode": "view"}  
    await callback.message.answer("Please, choose a day to view your plans:",
                reply_markup=view_day_plan)
    await callback.answer()




@dp.message(F.text == "/view")
async def view_plan(message: Message):
    user_id = str(message.from_user.id)
    temp_data[user_id] = {"mode": "view"}
    
    await message.answer("Please choose a day to view your plans:",
        reply_markup=view_day_plan
    )



# clear  all
@dp.message(F.text == "/clearall")
async def clear_all(message: Message):
    with open("user_plans.json", "w") as f:
        json.dump({}, f, indent=2)
    await message.answer("🗑 All saved plans have been deleted successfully")



# today

@dp.message(F.text == "/today")
async def today_plan(message: Message):
    user_id = str(message.from_user.id)
    today = datetime.now().strftime("%A")

    if not os.path.exists("user_plans.json") or os.path.getsize("user_plans.json") == 0:
        await message.answer("You don't have any saved plans.")
        return
    
    with open("user_plans.json", "r") as f:
        data = json.load(f)

    if user_id not in data or today not in data[user_id] or not data[user_id][today]:
        await message.answer(f"You don't have any plans for today ({today}).")
        return
    
    msg = f"📋 Your plans for today ({today}):\n\n"
    for index, plan in enumerate(data[user_id][today], start=1):
        msg += f"{index}. ⏰{plan['time']} {plan['task']}\n"

    await message.answer(msg)



# list monday
@dp.message(F.text.startswith("/list"))
async def list_day_tasks(message: Message):
    user_id = str(message.from_user.id)
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("Please specify the day, like: /list Monday")
        return
    day = parts[1].capitalize()
    
    if not os.path.exists("user_plans.json") or os.path.getsize("user_plans.json") == 0:
        await message.answer("You don't have any saved plans.")
        return
    
    with open("user_plans.json", "r") as f:
        data = json.load(f)


    if user_id not in data or day not in data[user_id] or not data[user_id][day]:
        await message.answer(f"You don't have any plans for today ({day}).")
        return
    
    msg = f"📋 Your plans for {day}:\n\n"
    for index, plan in enumerate(data[user_id][day], start=1):
        msg += f"{index}. ⏰{plan['time']} {plan['task']}\n"

    await message.answer(msg)


# remove ID

@dp.message(F.text.startswith("/remove"))
async def remove_task(message: Message):
    user_id = str(message.from_user.id)
    parts = message.text.split(maxsplit=1)

    if len(parts) < 2 or not parts[1].isdigit():
        await message.answer("Please provide the task ID to remove. Exp: /remove 2")
        return
    
    task_id = int(parts[1])

    if not os.path.exists("user_plans.json") or os.path.getsize("user_plans.json") == 0:
        await message.answer("You don't have any saved plans.")
        return
    
    with open("user_plans.json", "r") as f:
        data = json.load(f)

    if user_id not in data:
        await message.answer("You don't have any plans saved.")
        return
    
    found = False
    for day, tasks in data[user_id].items():
        for i, task in enumerate(tasks):
            if task.get("id") == task_id:
                del tasks[i]
                found = True
                break
        if found:
            for index, tsk in enumerate(tasks, start=1):
                tsk["id"] = index
            break
            


    if not found:
        await message.anwer(f"Task with {task_id} ID did not found")
        return
    

    with open("user_plans.json", "w") as f:
        json.dump(data, f, indent=2)

    await message.answer(f"🗑 Task with {task_id} ID has been removed successfully!")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())