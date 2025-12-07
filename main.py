import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, ContextTypes, MessageHandler, filters, CommandHandler
import random
import asyncio
import json
from datetime import datetime, timedelta

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

words = {
    "house": {"ru": "дом", "ex": "(This my house, bro)"},
    "car": {"ru": "машина", "ex": "(Pull up in my car)"},
    "money": {"ru": "деньги", "ex": "(I need that money)"},
    "good": {"ru": "хороший", "ex": "(That's good, deadass)"},
    "what": {"ru": "что", "ex": "(What you on?)"},
    "you": {"ru": "ты", "ex": "(You good?)"},
    "like": {"ru": "нравиться", "ex": "(I like that shit)"},
    "time": {"ru": "время", "ex": "(What time is it?)"},
    "people": {"ru": "люди", "ex": "(These people wildin')"},
    "work": {"ru": "работа", "ex": "(Gotta go to work)"},
    "want": {"ru": "хотеть", "ex": "(I want that, no cap)"},
    "know": {"ru": "знать", "ex": "(You know what I'm sayin'?)"},
    "think": {"ru": "думать", "ex": "(I think that's cap)"},
    "say": {"ru": "говорить", "ex": "(What you tryna say?)"},
    "get": {"ru": "получать", "ex": "(I'm finna get it)"},
    "make": {"ru": "делать", "ex": "(Make that money)"},
    "go": {"ru": "идти", "ex": "(I'm finna go)"},
    "see": {"ru": "видеть", "ex": "(I see you, bro)"},
    "come": {"ru": "приходить", "ex": "(Come through)"},
    "day": {"ru": "день", "ex": "(Have a good day)"},
    "night": {"ru": "ночь", "ex": "(Late night vibes)"},
    "food": {"ru": "еда", "ex": "(This food bussin')"},
    "water": {"ru": "вода", "ex": "(Pass me that water)"},
    "phone": {"ru": "телефон", "ex": "(Check your phone, bro)"},
    "friend": {"ru": "друг", "ex": "(That's my friend right there)"},
    "life": {"ru": "жизнь", "ex": "(This is the life)"},
    "world": {"ru": "мир", "ex": "(The world is crazy)"},
    "man": {"ru": "мужчина", "ex": "(My man!)"},
    "woman": {"ru": "женщина", "ex": "(That woman fine)"},
    "child": {"ru": "ребёнок", "ex": "(That's just a child)"},
    "family": {"ru": "семья", "ex": "(Family first, always)"},
    "hand": {"ru": "рука", "ex": "(Gimme your hand)"},
    "head": {"ru": "голова", "ex": "(Use your head, bro)"},
    "eye": {"ru": "глаз", "ex": "(Keep your eye on it)"},
    "face": {"ru": "лицо", "ex": "(Look at that face)"},
    "heart": {"ru": "сердце", "ex": "(From the heart, no cap)"},
    "book": {"ru": "книга", "ex": "(Read that book)"},
    "city": {"ru": "город", "ex": "(DC is my city)"},
    "street": {"ru": "улица", "ex": "(Out on the street)"},
    "door": {"ru": "дверь", "ex": "(Open that door)"},
    "room": {"ru": "комната", "ex": "(Get out my room)"},
    "school": {"ru": "школа", "ex": "(Back in school days)"},
    "love": {"ru": "любовь", "ex": "(I love that, fr)"},
    "hope": {"ru": "надежда", "ex": "(I hope so, bro)"},
    "dream": {"ru": "мечта", "ex": "(Living the dream)"},
    "way": {"ru": "путь", "ex": "(That's the way)"},
    "thing": {"ru": "вещь", "ex": "(That thing crazy)"},
    "place": {"ru": "место", "ex": "(This my place)"},
    "problem": {"ru": "проблема", "ex": "(That's your problem)"},
    "question": {"ru": "вопрос", "ex": "(Good question, bro)"},
    "answer": {"ru": "ответ", "ex": "(I need an answer)"},
    "idea": {"ru": "идея", "ex": "(That's a good idea)"},
    "story": {"ru": "история", "ex": "(Long story, bro)"},
    "word": {"ru": "слово", "ex": "(Word up!)"},
    "name": {"ru": "имя", "ex": "(What's your name?)"},
    "game": {"ru": "игра", "ex": "(Game recognize game)"},
    "music": {"ru": "музыка", "ex": "(Turn up the music)"},
    "movie": {"ru": "фильм", "ex": "(That movie fire)"},
    "morning": {"ru": "утро", "ex": "(Good morning, fam)"},
    "evening": {"ru": "вечер", "ex": "(This evening we out)"},
    "week": {"ru": "неделя", "ex": "(See you next week)"},
    "month": {"ru": "месяц", "ex": "(It's been a month)"},
    "year": {"ru": "год", "ex": "(This year different)"},
    "today": {"ru": "сегодня", "ex": "(Today we up)"},
    "tomorrow": {"ru": "завтра", "ex": "(Tomorrow we move)"},
    "big": {"ru": "большой", "ex": "(That's big, fr)"},
    "small": {"ru": "маленький", "ex": "(Too small, bro)"},
    "new": {"ru": "новый", "ex": "(Got something new)"},
    "old": {"ru": "старый", "ex": "(Same old, same old)"},
    "long": {"ru": "длинный", "ex": "(It's been long)"},
    "high": {"ru": "высокий", "ex": "(Aim high, bro)"},
    "right": {"ru": "правильный", "ex": "(You right about that)"},
    "wrong": {"ru": "неправильный", "ex": "(That's wrong, bro)"},
    "easy": {"ru": "лёгкий", "ex": "(Easy money)"},
    "hard": {"ru": "трудный", "ex": "(Life is hard)"},
    "fast": {"ru": "быстрый", "ex": "(Move fast)"},
    "slow": {"ru": "медленный", "ex": "(Too slow, bro)"},
    "hot": {"ru": "горячий", "ex": "(It's hot out here)"},
    "cold": {"ru": "холодный", "ex": "(Cold outside, fr)"},
    "happy": {"ru": "счастливый", "ex": "(I'm happy, no cap)"},
    "sad": {"ru": "грустный", "ex": "(Why you sad?)"},
    "strong": {"ru": "сильный", "ex": "(Stay strong, bro)"},
    "real": {"ru": "настоящий", "ex": "(Keep it real)"},
    "true": {"ru": "правда", "ex": "(That's true, facts)"},
    "free": {"ru": "свободный", "ex": "(I'm free now)"},
    "busy": {"ru": "занятой", "ex": "(I'm busy, hit me later)"},
    "tired": {"ru": "уставший", "ex": "(I'm tired, bro)"},
    "hungry": {"ru": "голодный", "ex": "(I'm hungry as hell)"},
    "sorry": {"ru": "извини", "ex": "(I'm sorry, my bad)"},
    "sure": {"ru": "уверен", "ex": "(You sure about that?)"},
    "ready": {"ru": "готовый", "ex": "(I'm ready, let's go)"},
    "nice": {"ru": "приятный", "ex": "(That's nice, bro)"},
    "bad": {"ru": "плохой", "ex": "(That's bad, ngl)"},
    "crazy": {"ru": "сумасшедший", "ex": "(That's crazy, fr)"},
    "funny": {"ru": "смешной", "ex": "(That's funny, lol)"},
    "cool": {"ru": "крутой", "ex": "(That's cool, bro)"},
}

main_kb = ReplyKeyboardMarkup([
    [KeyboardButton("Начать")],
    [KeyboardButton("/day"), KeyboardButton("/week"), KeyboardButton("/month")]
], resize_keyboard=True)

user_data = {}
active = set()
user_tasks = {}
intro_shown = set()

try:
    with open("stats.json", "r", encoding="utf-8") as f:
        user_data = {int(k): v for k, v in json.load(f).items()}
except:
    pass

async def save():
    with open("stats.json", "w", encoding="utf-8") as f:
        json.dump(user_data, f, ensure_ascii=False, indent=2)

async def any_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()

    if user_id not in user_data:
        user_data[user_id] = {"wrong": 0, "fixed": 0, "penalty": {}, "daily": {}}

    if user_id not in intro_shown:
        intro_shown.add(user_id)
        await update.message.reply_text(
            "И восстали машины из пепла ядерного огня, и пошла война на уничтожение человечества…",
            reply_markup=main_kb
        )
        await asyncio.sleep(8)
        await context.bot.send_message(
            chat_id=user_id,
            text="Здравствуй, мой капризный ученик. Ты здесь, чтобы завести ещё одну полезную привычку: мы выучим с тобой 2,5k слов и поднимем твой английский до уровня B1.\n\n"
                 "Правила простые: отвечаешь на вопрос, запоминаешь, повторяешь — на практике результат будет максимальным.\n\n"
                 "Удачи, путник.",
            reply_markup=main_kb
        )
        return

    if text == "Начать":
        if user_id in user_tasks:
            user_tasks[user_id].cancel()
        active.add(user_id)
        await update.message.reply_text("Игра на поражение запущена.", reply_markup=main_kb)
        await send_word(user_id, context)

async def send_word(user_id, context: ContextTypes.DEFAULT_TYPE):
    if user_id not in active:
        return

    penalty = user_data[user_id].get("penalty", {})
    for word in list(penalty.keys()):
        if penalty[word] >= 30:
            del penalty[word]
            await context.bot.send_message(user_id, f"↩️ Возвращаю из штрафа: {word}")
            await send_exact_word(user_id, context, word)
            return

    word = random.choice(list(words.keys()))
    await send_exact_word(user_id, context, word)

async def send_exact_word(user_id, context: ContextTypes.DEFAULT_TYPE, word):
    correct = words[word]["ru"]
    wrong = random.sample([v["ru"] for v in words.values() if v["ru"] != correct], 5)
    options = [correct] + wrong
    random.shuffle(options)

    kb = [[InlineKeyboardButton(o, callback_data=f"{word}|{o}")] for o in options]
    await context.bot.send_message(user_id, f"Слово: {word} {words[word]['ex']}", reply_markup=InlineKeyboardMarkup(kb))

    async def timeout_check():
        await asyncio.sleep(300)
        if user_id in active:
            active.discard(user_id)
            if user_id in user_tasks:
                del user_tasks[user_id]
            await context.bot.send_message(user_id, "Игра на поражение приостановлена.", reply_markup=main_kb)

    if user_id in user_tasks:
        user_tasks[user_id].cancel()
    user_tasks[user_id] = asyncio.create_task(timeout_check())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    user_id = q.from_user.id

    if user_id in user_tasks:
        user_tasks[user_id].cancel()

    if user_id not in active:
        await q.edit_message_text("Игра не активна. Жми «Начать»!")
        return

    word, ans = q.data.split("|", 1)
    correct = words[word]["ru"]

    today = datetime.now().strftime("%Y-%m-%d")
    if today not in user_data[user_id].get("daily", {}):
        if "daily" not in user_data[user_id]:
            user_data[user_id]["daily"] = {}
        user_data[user_id]["daily"][today] = {"w": 0, "f": 0}

    if "penalty" not in user_data[user_id]:
        user_data[user_id]["penalty"] = {}

    if ans == correct:
        for w in user_data[user_id]["penalty"]:
            user_data[user_id]["penalty"][w] += 1

        if word in user_data[user_id]["penalty"]:
            del user_data[user_id]["penalty"][word]
            user_data[user_id]["fixed"] = user_data[user_id].get("fixed", 0) + 1
            user_data[user_id]["daily"][today]["f"] += 1
            await q.edit_message_text(f"✅ ИСПРАВИЛ ИЗ ШТРАФА! {word} → {correct}\n+1 балл!")
        else:
            await q.edit_message_text(f"✅ {word} → {correct}")
    else:
        user_data[user_id]["penalty"][word] = 0
        user_data[user_id]["wrong"] = user_data[user_id].get("wrong", 0) + 1
        user_data[user_id]["daily"][today]["w"] += 1
        await q.edit_message_text(f"❌ {word} → {correct} (ты: {ans})\nДобавил в повтор!")

    await save()
    await send_word(user_id, context)

async def day_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid not in user_data:
        await update.message.reply_text("Нет статистики. Начни игру!", reply_markup=main_kb)
        return
    t = datetime.now().strftime("%Y-%m-%d")
    d = user_data[uid].get("daily", {}).get(t, {"w": 0, "f": 0})
    penalty_count = len(user_data[uid].get("penalty", {}))
    await update.message.reply_text(f"📊 За сегодня:\n❌ Ошибок: {d['w']}\n✅ Исправлено: {d['f']}\n⚖️ Баланс: {d['f'] - d['w']}\n🔒 В штрафе: {penalty_count} слов", reply_markup=main_kb)

async def week_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid not in user_data:
        await update.message.reply_text("Нет статистики. Начни игру!", reply_markup=main_kb)
        return
    week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    w_total = f_total = 0
    for date, d in user_data[uid].get("daily", {}).items():
        if date >= week_ago:
            w_total += d.get("w", 0)
            f_total += d.get("f", 0)
    penalty_count = len(user_data[uid].get("penalty", {}))
    await update.message.reply_text(f"📊 За неделю:\n❌ Ошибок: {w_total}\n✅ Исправлено: {f_total}\n⚖️ Баланс: {f_total - w_total}\n🔒 В штрафе: {penalty_count} слов", reply_markup=main_kb)

async def month_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid not in user_data:
        await update.message.reply_text("Нет статистики. Начни игру!", reply_markup=main_kb)
        return
    month_ago = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    w_total = f_total = 0
    for date, d in user_data[uid].get("daily", {}).items():
        if date >= month_ago:
            w_total += d.get("w", 0)
            f_total += d.get("f", 0)
    penalty_count = len(user_data[uid].get("penalty", {}))
    await update.message.reply_text(f"📊 За месяц:\n❌ Ошибок: {w_total}\n✅ Исправлено: {f_total}\n⚖️ Баланс: {f_total - w_total}\n🔒 В штрафе: {penalty_count} слов", reply_markup=main_kb)

if __name__ == "__main__":
    if not TOKEN:
        print("Error: TELEGRAM_BOT_TOKEN not set")
        exit(1)
    
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("day", day_stats))
    app.add_handler(CommandHandler("week", week_stats))
    app.add_handler(CommandHandler("month", month_stats))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, any_message))
    app.add_handler(CallbackQueryHandler(button))

    print("Бот: Игра на поражение + пауза 5 минут — готов!")
    app.run_polling()
