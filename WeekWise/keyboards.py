from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

catalog = InlineKeyboardMarkup(inline_keyboard= [
    [InlineKeyboardButton(text="➕ Create To-do List", callback_data="create_todo")],
    [InlineKeyboardButton(text="📋 View my To-do list", callback_data="view_todo")],
    [InlineKeyboardButton(text="🆘 Help", callback_data="help")]
    ])

ceate_day_plan = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Monday", callback_data="day_monday")],
    [InlineKeyboardButton(text="Tuesday", callback_data="day_tuesday")],
    [InlineKeyboardButton(text="Wednesday", callback_data="day_wednesday")],
    [InlineKeyboardButton(text="Thursday", callback_data="day_thursday")],
    [InlineKeyboardButton(text="Friday", callback_data="day_friday")],
    [InlineKeyboardButton(text="Saturday", callback_data="day_saturday")],
    [InlineKeyboardButton(text="Sunday", callback_data="day_sunday")]
])


view_day_plan = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Monday", callback_data="day_monday")],
    [InlineKeyboardButton(text="Tuesday", callback_data="day_tuesday")],
    [InlineKeyboardButton(text="Wednesday", callback_data="day_wednesday")],
    [InlineKeyboardButton(text="Thursday", callback_data="day_thursday")],
    [InlineKeyboardButton(text="Friday", callback_data="day_friday")],
    [InlineKeyboardButton(text="Saturday", callback_data="day_saturday")],
    [InlineKeyboardButton(text="Sunday", callback_data="day_sunday")],
    [InlineKeyboardButton(text="All days", callback_data="day_all")]
])