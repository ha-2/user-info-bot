from aiogram import Router, types, F
from utils.formatter import format_forwarded_user_info, format_forwarded_chat_info
from keyboards.main import get_inline_share_keyboard

router = Router()

@router.message(F.forward_from)
async def handle_forwarded_user(message: types.Message):
    """Handle messages forwarded from users"""
    
    forward_from = message.forward_from
    
    user_id = forward_from.id
    first_name = forward_from.first_name or "Unknown"
    last_name = forward_from.last_name or ""
    username = forward_from.username
    
    # Format message
    msg = format_forwarded_user_info(first_name, last_name, username, user_id)
    
    # Send with share button
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_inline_share_keyboard(user_id, "user")
    )

@router.message(F.forward_from_chat)
async def handle_forwarded_chat(message: types.Message):
    """Handle messages forwarded from channels/groups"""
    
    forward_from_chat = message.forward_from_chat
    
    chat_id = forward_from_chat.id
    title = forward_from_chat.title or "Unknown"
    username = forward_from_chat.username
    chat_type = forward_from_chat.type
    
    # Determine chat type name
    type_name = "Channel" if chat_type == "channel" else "Group"
    
    # Format message
    msg = format_forwarded_chat_info(title, username, chat_id, type_name)
    
    # Send with share button
    await message.answer(
        text=msg,
        parse_mode="Markdown",
        reply_markup=get_inline_share_keyboard(chat_id, "chat")
    )