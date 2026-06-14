import logging
import random
from datetime import datetime
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ"  # Получить у @BotFather

# ── Контент ──────────────────────────────────────────────────────────────────

DAILY_SIGNS = [
    ("🐴 Серебряный Конь", "Время смелых решений. Действуй — удача на твоей стороне."),
    ("🦅 Орёл Небес", "Посмотри на ситуацию сверху. Решение придёт само."),
    ("🐺 Серый Волк", "Держись стаи — сегодня сила в единстве."),
    ("🌙 Ночная Луна", "Тихий день. Слушай больше, говори меньше."),
    ("🌿 Зелёная Степь", "День для новых начинаний. Земля принимает семена."),
    ("🔥 Священный Огонь", "Энергия высокая. Не трать её на споры."),
    ("💧 Живая Вода", "Будь гибким. Вода находит путь там, где камень не пройдёт."),
]

FORTUNES = [
    "🔮 Огонь горит ровно — твои планы получат поддержку оттуда, откуда не ждёшь.",
    "🔮 Вода течёт к морю — и ты найдёшь свой путь, даже если сейчас не видишь его.",
    "🔮 Ветер меняется — будь готов изменить направление. Это не слабость, а мудрость.",
    "🔮 Звёзды говорят: терпение сегодня — победа завтра.",
    "🔮 Предки смотрят на тебя с улыбкой. Ты на верном пути.",
    "🔮 Луна убывает — время отпустить старое. Что держишь — мешает расти.",
]

PROVERBS = [
    ("Кто уважает старших — тот находит дорогу даже в темноте.", "Позвони кому-то мудрому сегодня."),
    ("Умный человек сначала думает, потом говорит.", "Прежде чем ответить — подожди три вдоха."),
    ("Не бойся медленно идти — бойся стоять на месте.", "Маленький шаг сегодня лучше большого плана завтра."),
    ("Добро, которое ты делаешь — это хлеб, брошенный в воду: вернётся.", "Сделай кому-то приятное без причины."),
    ("Сила не в кулаках, а в словах.", "Твоё слово сегодня — либо меч, либо целительный бальзам."),
]

OMENS = [
    "🌿 Если утром слышишь птицу — день будет добрым. Прислушайся к природе.",
    "🌿 Кошка умывается — жди гостей. Отнесись к ним с теплом.",
    "🌿 Левая ладонь чешется — к неожиданным деньгам. Правая — к тратам.",
    "🌿 Споткнулся на ровном месте — кто-то вспоминает тебя добрым словом.",
    "🌿 Первый человек, которого встретил утром — задаёт тон дню. Улыбнись ему.",
]

# ── Клавиатура ────────────────────────────────────────────────────────────────

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton("🌅 Гороскоп на сегодня"), KeyboardButton("🔮 Гадание")],
        [KeyboardButton("🌿 Примета дня"),          KeyboardButton("📜 Мудрость предков")],
        [KeyboardButton("ℹ️ О боте")],
    ],
    resize_keyboard=True,
)

# ── Хендлеры ─────────────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.effective_user.first_name or "дустым"
    await update.message.reply_text(
        f"🌙 Сәлам, {name}!\n\n"
        "Я — *Татар Йолдызнамэ*, бот татарского гороскопа.\n"
        "Гадаю по старинным татарским приметам и народной мудрости.\n\n"
        "Выбери что тебя интересует 👇",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def horoscope(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sign, desc = random.choice(DAILY_SIGNS)
    day = datetime.now().strftime("%d.%m.%Y")
    await update.message.reply_text(
        f"🌅 *Твой день {day}*\n\n"
        f"Знак: *{sign}*\n\n"
        f"_{desc}_\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"❤️ В любви: будь искренним — звёзды видят всё.\n"
        f"💼 В делах: начатое сегодня принесёт плоды через 3 дня.\n"
        f"🌿 Совет: выйди на воздух и посмотри на небо.",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def fortune(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🔮 *Гадание по огню*\n\n"
        f"{random.choice(FORTUNES)}\n\n"
        f"_Татарские предки верили: огонь не лжёт._",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def omen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"*Татарская примета дня:*\n\n"
        f"{random.choice(OMENS)}\n\n"
        f"_Народные приметы собирались веками — в них живёт опыт предков._",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def wisdom(update: Update, context: ContextTypes.DEFAULT_TYPE):
    proverb, advice = random.choice(PROVERBS)
    await update.message.reply_text(
        f"📜 *Мудрость предков:*\n\n"
        f"_«{proverb}»_\n\n"
        f"🎯 Совет на сегодня: {advice}",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ *О боте Татар Йолдызнамэ*\n\n"
        "Бот создан с любовью к татарской культуре 🌙\n\n"
        "Гороскопы основаны на народных приметах, татарских поверьях "
        "и мудрости, передававшейся из поколения в поколение.\n\n"
        "📢 Поделись ботом с друзьями и семьёй!",
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌙 Звёзды услышали тебя...\n\n"
        "Выбери действие на клавиатуре ниже 👇",
        reply_markup=MAIN_KEYBOARD,
    )

# ── Запуск ────────────────────────────────────────────────────────────────────

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("Гороскоп"), horoscope))
    app.add_handler(MessageHandler(filters.Regex("Гадание"), fortune))
    app.add_handler(MessageHandler(filters.Regex("Примета"), omen))
    app.add_handler(MessageHandler(filters.Regex("Мудрость"), wisdom))
    app.add_handler(MessageHandler(filters.Regex("О боте"), about))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    print("🌙 Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
