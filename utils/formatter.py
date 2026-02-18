def format_user_info(name, username, user_id, chat_id=None, lang="en"):
    """Format user information message"""
    uname = f"@{username}" if username else "Not set"
    
    msg = f"*Name:* {name}\n"
    msg += f"*Username:* {uname}\n"
    msg += f"*User ID:* `{user_id}`"
    
    if chat_id:
        msg += f"\n*Chat ID:* `{chat_id}`"
    
    msg += f"\n*Language:* {lang}"
    
    return msg

def format_forwarded_user_info(first_name, last_name, username, user_id):
    """Format forwarded user information"""
    full_name = f"{first_name} {last_name}".strip() if last_name else first_name
    uname = f"@{username}" if username else "Not set"
    
    msg = "*Forwarded From User*\n\n"
    msg += f"*Name:* {full_name}\n"
    msg += f"*Username:* {uname}\n"
    msg += f"*ID:* `{user_id}`"
    
    return msg

def format_forwarded_chat_info(title, username, chat_id, chat_type="Channel"):
    """Format forwarded channel/group information"""
    uname = f"@{username}" if username else "Private"
    
    msg = f"*Forwarded From {chat_type}*\n\n"
    msg += f"*Name:* {title}\n"
    msg += f"*Username:* {uname}\n"
    msg += f"*Chat ID:* `{chat_id}`"
    
    return msg

def format_shared_user_info(first_name, last_name, username, user_id):
    """Format shared user information"""
    full_name = f"{first_name} {last_name}".strip() if last_name else first_name
    uname = f"@{username}" if username else "Not set"
    
    msg = "*Shared User Info*\n\n"
    msg += f"*Name:* {full_name}\n"
    msg += f"*Username:* {uname}\n"
    msg += f"*ID:* `{user_id}`"
    
    return msg

def format_shared_chat_info(title, username, chat_id, chat_type="Chat"):
    """Format shared chat information"""
    uname = f"@{username}" if username else "Private"
    
    msg = f"*Shared {chat_type} Info*\n\n"
    msg += f"*Name:* {title}\n"
    msg += f"*Username:* {uname}\n"
    msg += f"*Chat ID:* `{chat_id}`"
    
    return msg

def create_share_keyboard(entity_id, entity_type="user"):
    """Create inline keyboard with share button"""
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    
    if entity_type == "user":
        share_text = f"ID: {entity_id}"
    else:
        share_text = f"Chat ID: {entity_id}"
    
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📤 Share",
            url=f"https://t.me/share/url?text={share_text}"
        )]
    ])
    
    return keyboard