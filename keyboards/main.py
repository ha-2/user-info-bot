from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, RequestUser, RequestChat

def get_main_keyboard():
    """
    Create main keyboard with request buttons.
    
    NOTE: These buttons trigger Telegram's native picker.
    When user selects, Telegram sends the data to bot automatically.
    """
    
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="👤 User",
                    request_user=RequestUser(
                        request_id=1,
                        user_is_bot=False
                    )
                ),
                KeyboardButton(
                    text="⭐ Premium",
                    request_user=RequestUser(
                        request_id=2,
                        user_is_bot=False,
                        user_is_premium=True
                    )
                ),
                KeyboardButton(
                    text="🤖 Bot",
                    request_user=RequestUser(
                        request_id=3,
                        user_is_bot=True
                    )
                )
            ],
            [
                KeyboardButton(
                    text="👥 Group",
                    request_chat=RequestChat(
                        request_id=4,
                        chat_is_channel=False
                    )
                ),
                KeyboardButton(
                    text="📢 Channel",
                    request_chat=RequestChat(
                        request_id=5,
                        chat_is_channel=True
                    )
                ),
                KeyboardButton(
                    text="💬 Forum",
                    request_chat=RequestChat(
                        request_id=6,
                        chat_is_channel=False,
                        chat_is_forum=True
                    )
                )
            ],
            [
                KeyboardButton(
                    text="👥 My Group",
                    request_chat=RequestChat(
                        request_id=7,
                        chat_is_channel=False,
                        chat_is_created=True
                    )
                ),
                KeyboardButton(
                    text="📢 My Channel",
                    request_chat=RequestChat(
                        request_id=8,
                        chat_is_channel=True,
                        chat_is_created=True
                    )
                ),
                KeyboardButton(
                    text="💬 My Forum",
                    request_chat=RequestChat(
                        request_id=9,
                        chat_is_channel=False,
                        chat_is_forum=True,
                        chat_is_created=True
                    )
                )
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    
    return keyboard

def get_inline_share_keyboard(entity_id, entity_type="user"):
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