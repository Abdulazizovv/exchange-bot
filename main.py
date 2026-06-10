from telebot import TeleBot
from telebot import types
from utils import get_data

TOKEN = "8527793712:AAGW-XAsoDGICv581PjQfOuGeYSfwVBwELc"


bot = TeleBot(token=TOKEN)

@bot.message_handler(commands=["start"])
def start_handler(message: types.Message):
    greeting_text = f"Assalomu alaykum👋 {message.from_user.full_name}\n" \
    "Valyutalar kursi botimizga xush kelibsiz\n" \
    "Hammasini ko'rish uchun /all\n" \
    "Dollar - /usd\n" \
    "Euro - /eur\n" \
    "Rubl - /rub\n" 

    bot.send_message(
        message.from_user.id,
        greeting_text
    )



@bot.message_handler(commands=["all"])
def all_handler(message: types.Message):
    text = "Bugungi valyutalari kursi\n"
    data = get_data()
    
    for i in data:
        text += f"1 {i[0]} - {i[1]}\n"

    bot.send_message(
        message.from_user.id,
        text
    )


@bot.message_handler(commands=["usd"])
def usd_handler(message: types.Message):
    args = message.text.split()

    if not len(args) > 1:
        args = None
    
    if not args:
        count = 1
    else:
        if not args[1].isdigit():
            count = 1
        else:
            count = int(args[1])
    
    usd = get_data()[0][1]

    bot.send_message(
        message.from_user.id,
        f"{count} $ = {int(usd) * count} UZS"
    )



print("Bot ishga tushdi")
bot.infinity_polling()