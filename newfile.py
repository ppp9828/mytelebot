import telebot
from datetime import datetime

TOKEN = "8925505013:AAH8wUclsDJI51ga1y1zyivaolkNTY4rjMI"
bot = telebot.TeleBot(TOKEN)

# Data storage
rate = 108
quantity = 0
paid = 0
history = []

def now():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "UB Billing Bot Ready ✅\nCommands:\n/add qty\n/pay amount\n/bill\n/setrate value")

# ADD QUANTITY
@bot.message_handler(commands=['add'])
def add(msg):
    global quantity
    try:
        q = int(msg.text.split()[1])
        quantity += q
        history.append(f"[{now()}] Added UB: {q}")
        bot.reply_to(msg, f"UB Added: {q}\nTotal UB: {quantity}")
    except:
        bot.reply_to(msg, "Use: /add 10")

# PAYMENT
@bot.message_handler(commands=['pay'])
def pay(msg):
    global paid
    try:
        p = int(msg.text.split()[1])
        paid += p
        history.append(f"[{now()}] Payment: {p}")
        bot.reply_to(msg, f"Payment Received: ₹{p}")
    except:
        bot.reply_to(msg, "Use: /pay 500")

# BILL
@bot.message_handler(commands=['bill'])
def bill(msg):
    total = quantity * rate
    balance = total - paid

    bot.reply_to(msg,
        f"📦 UB BILL\n"
        f"Quantity: {quantity}\n"
        f"Rate: ₹{rate}\n"
        f"Total: ₹{total}\n"
        f"Paid: ₹{paid}\n"
        f"Balance: ₹{balance}"
    )

# RATE CHANGE
@bot.message_handler(commands=['setrate'])
def setrate(msg):
    global rate
    try:
        r = int(msg.text.split()[1])
        rate = r
        bot.reply_to(msg, f"Rate Updated: ₹{rate}")
    except:
        bot.reply_to(msg, "Use: /setrate 120")

# HISTORY
@bot.message_handler(commands=['history'])
def hist(msg):
    bot.reply_to(msg, "\n".join(history[-20:]))

bot.polling()