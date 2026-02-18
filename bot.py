import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from config import BOT_TOKEN, LOG_LEVEL

# Import handlers
from handlers import start, help, forwarded, shared, regular

# Setup logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/bot.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

async def main():
    """Main function to start the bot"""
    
    # Create bot instance
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
    )
    
    # Create dispatcher
    dp = Dispatcher()
    
    # Include routers
    dp.include_router(start.router)
    dp.include_router(help.router)
    dp.include_router(forwarded.router)
    dp.include_router(shared.router)
    dp.include_router(regular.router)
    
    # Get bot info
    bot_me = await bot.get_me()
    logger.info(f"Bot started: @{bot_me.username}")
    
    # Start polling
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")