from aiogram import Router, types, F
from aiogram.filters import Command
from utils.formatter import format_user_info
from keyboards.main import get_main_keyboard

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """Handle /start command"""
    
    user = message.from_user
    name = user.first_name or "User"
    username = user.username
    user_id = user.id
    chat_id = message.chat.id
    lang = user.language_code or "en"
    
    # Format message
    msg = format_user_info(name, username, user_id, chat_id, lang)
    msg += "\n\n👇 *Select an option below:*"
    
    # Send with keyboard
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    """Handle /help command"""
    
    help_msg = (
        "Hi Welcome To User Info Bot 🖐\n\n"
        "The bot is free to use\n\n"
        "This robot can help you get Telegram ID from the following:\n\n"
        "• Send any message to get your ID\n"
        "• Forward a message to get the sender's ID\n"
        "• Use the keyboard buttons to share users/chats and get their IDs\n\n"
        "🔔 Bot News: @example"
    )
    
    await message.answer(help_msg)