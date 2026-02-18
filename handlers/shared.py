from aiogram import Router, types, F
from utils.formatter import format_shared_user_info, format_shared_chat_info
from keyboards.main import get_inline_share_keyboard

router = Router()

@router.message(F.user_shared)
async def handle_shared_user(message: types.Message):
    """Handle shared user data from request_user buttons"""
    
    user_shared = message.user_shared
    user_id = user_shared.user_id
    first_name = user_shared.first_name or "Unknown"
    last_name = user_shared.last_name or ""
    username = user_shared.username
    
    # Format message
    msg = format_shared_user_info(first_name, last_name, username, user_id)
    
    # Send with share button
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_inline_share_keyboard(user_id, "user")
    )

@router.message(F.chat_shared)
async def handle_shared_chat(message: types.Message):
    """Handle shared chat data from request_chat buttons"""
    
    chat_shared = message.chat_shared
    chat_id = chat_shared.chat_id
    title = chat_shared.title or "Unknown"
    username = chat_shared.username
    
    # Determine chat type (we'll show generic "Chat" since type isn't always available)
    chat_type = "Chat"
    
    # Format message
    msg = format_shared_chat_info(title, username, chat_id, chat_type)
    
    # Send with share button
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_inline_share_keyboard(chat_id, "chat")
    )