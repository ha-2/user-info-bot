from aiogram import Router, types, F
from utils.formatter import format_user_info
from keyboards.main import get_inline_share_keyboard

router = Router()

@router.message(~F.forward_from & ~F.forward_from_chat & ~F.user_shared & ~F.chat_shared & ~F.command)
async def handle_regular_message(message: types.Message):
    """Handle regular messages (not forwarded, not shared, not commands)"""
    
    user = message.from_user
    name = user.first_name or "User"
    username = user.username
    user_id = user.id
    chat_id = message.chat.id
    lang = user.language_code or "en"
    
    # Format message
    msg = format_user_info(name, username, user_id, chat_id, lang)
    
    # Send with share button
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_inline_share_keyboard(user_id, "user")
    )