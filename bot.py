import logging
import os

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command."""
    if update.message:
        await update.message.reply_text("你好，我是你的机器人")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo user text messages."""
    if update.message and update.message.text:
        await update.message.reply_text(f"收到：{update.message.text}")


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("环境变量 TELEGRAM_BOT_TOKEN 未设置")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    logger.info("Bot is starting...")
    application.run_polling()


if __name__ == "__main__":
    main()
