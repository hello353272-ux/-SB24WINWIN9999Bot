import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Load configuration from environment variables
BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://example.com")
SUPPORT_URL = os.getenv("SUPPORT_URL", "https://t.me/YourSupportUsername")
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/YourChannelUsername")


def get_main_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("🎮 ចូលលេងហ្គេម (Play Now)", url=WEBAPP_URL)],
        [
            InlineKeyboardButton("🎁 ប្រូម៉ូសិន (Promotions)", callback_data="promotions"),
            InlineKeyboardButton("💬 ជំនួយ 24/7 (Support)", url=SUPPORT_URL),
        ],
        [
            InlineKeyboardButton("📢 ឆានែលផ្លូវការ (Channel)", url=CHANNEL_URL),
            InlineKeyboardButton("ℹ️ គោលការណ៍ (Terms)", callback_data="terms"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome_text = (
        "🏆 *សូមស្វាគមន៍មកកាន់ SB24*\n\n"
        "សេវាកម្ម 24 ម៉ោង ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    await update.message.reply_text(
        welcome_text,
        parse_mode="Markdown",
        reply_markup=get_main_menu(),
    )


async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📌 សូមជ្រើសរើសសេវាកម្មខាងក្រោម៖",
        reply_markup=get_main_menu(),
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    help_text = (
        "💬 *ត្រូវការជំនួយ?*\n\n"
        "ក្រុមការងាររបស់យើងរង់ចាំបម្រើ 24/7។\n"
        "សូមចុចប៊ូតុង *Support* ខាងក្រោមដើម្បីទាក់ទងមកកាន់ Admin។"
    )
    keyboard = [[InlineKeyboardButton("💬 ទាក់ទង Admin (24/7)", url=SUPPORT_URL)]]
    await update.message.reply_text(
        help_text,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def terms_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    terms_text = (
        "ℹ️ *គោលការណ៍ និងលក្ខខណ្ឌ*\n\n"
        "• សេវាកម្មនេះសម្រាប់តែអ្នកដែលមានអាយុ 18+ ប៉ុណ្ណោះ។\n"
        "• សូមលេងដោយការទទួលខុសត្រូវ។\n"
        "• ទិន្នន័យអតិថិជនត្រូវបានរក្សាទុកជាសម្ងាត់ 100%។"
    )
    await update.message.reply_text(
        terms_text,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("⬅️ ត្រឡប់ក្រោយ (Back)", callback_data="back_main")]]
        ),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "promotions":
        promo_text = (
            "🎁 *ប្រូម៉ូសិនពិសេស SB24*\n\n"
            "• ប្រាក់រង្វាន់ស្វាគមន៍សមាជិកថ្មី\n"
            "• ប្រូម៉ូសិនដាក់ប្រាក់ប្រចាំថ្ងៃ\n"
            "• ប្រាក់បង្វិលសងប្រចាំសប្តាហ៍\n\n"
            "ចុច *Support* ដើម្បីសាកសួរព័ត៌មានលម្អិត!"
        )
        keyboard = [
            [InlineKeyboardButton("💬 ទាក់ទង Admin", url=SUPPORT_URL)],
            [InlineKeyboardButton("⬅️ ត្រឡប់ក្រោយ (Back)", callback_data="back_main")],
        ]
        await query.edit_message_text(
            promo_text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    elif query.data == "terms":
        terms_text = (
            "ℹ️ *គោលការណ៍ និងលក្ខខណ្ឌ*\n\n"
            "• សេវាកម្មនេះសម្រាប់តែអ្នកដែលមានអាយុ 18+ ប៉ុណ្ណោះ។\n"
            "• សូមលេងដោយការទទួលខុសត្រូវ។\n"
            "• ទិន្នន័យអតិថិជនត្រូវបានរក្សាទុកជាសម្ងាត់ 100%។"
        )
        await query.edit_message_text(
            terms_text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton("⬅️ ត្រឡប់ក្រោយ (Back)", callback_data="back_main")]]
            ),
        )

    elif query.data == "back_main":
        welcome_text = (
            "🏆 *សូមស្វាគមន៍មកកាន់ SB24*\n\n"
            "សេវាកម្ម 24 ម៉ោង ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n"
            "សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
        )
        await query.edit_message_text(
            welcome_text,
            parse_mode="Markdown",
            reply_markup=get_main_menu(),
        )


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("terms", terms_command))
    app.add_handler(CallbackQueryHandler(button_handler))

    logger.info("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
