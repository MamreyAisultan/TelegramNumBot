import telebot
import random
from telebot import types

TOKEN = "8277537308:AAGj8NzbMv-3RJJZCrtmWkDzJNrWNZF1k7w"
bot = telebot.TeleBot(TOKEN)

games = {}

def make_keyboard():
    kb = types.InlineKeyboardMarkup()
    row = []
    for n in range(1, 10):
        btn = types.InlineKeyboardButton(str(n), callback_data=f"guess:{n}")
        row.append(btn)
        if len(row) == 3:
            kb.row(*row)
            row = []
    if row:
        kb.row(*row)
    kb.add(types.InlineKeyboardButton("Play again", callback_data="play_again"))
    kb.add(types.InlineKeyboardButton("My info", callback_data="my_info"))
    return kb

@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    games[chat_id] = random.randint(1, 9)  # бот загадывает число
    bot.send_message(
        chat_id,
        "Hello! I have secreted a number from 1 to 9. Try to guess!",
        reply_markup=make_keyboard()
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id
    data = call.data

    if data.startswith("guess:"):
        guess = int(data.split(":")[1])
        target = games.get(chat_id)
        if target is None:
            bot.answer_callback_query(call.id, "Game is not started, type /start.")
            return

        if guess == target:
            bot.edit_message_text(
                f"You've guessed! 🎉 It was {target}.",
                chat_id,
                call.message.message_id,
                reply_markup=make_keyboard()
            )
            games.pop(chat_id, None)
        elif guess < target:
            bot.answer_callback_query(call.id, "My number is bigger.")
        else:
            bot.answer_callback_query(call.id, "My number is lower.")

    elif data == "play_again":
        games[chat_id] = random.randint(1, 9)
        bot.edit_message_text(
            "I’ve thought of a new number! Try to guess:",
            chat_id,
            call.message.message_id,
            reply_markup=make_keyboard()
        )

    elif data == "my_info":
        user = call.from_user
        bot.answer_callback_query(call.id)
        bot.send_message(
            chat_id,
            f"Your name: {user.first_name}\nYour ID: {user.id}\nYour Username: {user.username}"
        )

print("Bot started...")
bot.polling(none_stop=True)


# @bot.message_handler(commands=['start'])
# def start_bot(message):
#     markup = types.ReplyKeyboardMarkup(resize_keyboard = True)
#     btn1 = types.KeyboardButton("Toss the cube")
#     btn2 = types.KeyboardButton("Randomizer")
#     btn3 = types.KeyboardButton("Toss the coin")

#     markup.add(btn1, btn2, btn3)
#     bot.send_message(message.chat.id, "Hello i can toss the cube and randomize the number", reply_markup=markup)

# @bot.message_handler(func=lambda message:True)
# def reply(message):
#     if message.text == "Toss the cube":
#         num = random.randint(1, 6)
#         bot.send_message(message.chat.id, f" Вам выпало: {num}")
#     elif message.text == "Randomizer":
#         num1 = random.randint(1,1000000)
#         bot.send_message(message.chat.id, f" Random digit: {num1}")
#     elif message.text == "Toss the coin":
#         sides = ["Heads", "Tails"]
#         result = random.choice(sides)
#         bot.send_message(message.chat.id, f"Вам выпало {sides}")

# bot.polling(none_stop=True)