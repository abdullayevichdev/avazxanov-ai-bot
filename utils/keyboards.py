from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import EMOJI
from language import get_text

def get_main_menu_keyboard(lang='uz'):
    """Main menu keyboard"""
    keyboard = [
        [
            InlineKeyboardButton(get_text('menu_ai', lang), callback_data='menu_ai'),
        ],
        [
            InlineKeyboardButton(get_text('menu_payment', lang), callback_data='menu_payment'),
            InlineKeyboardButton(get_text('menu_stats', lang), callback_data='menu_stats'),
        ],
        [
            InlineKeyboardButton(get_text('menu_settings', lang), callback_data='menu_settings'),
            InlineKeyboardButton(get_text('menu_help', lang), callback_data='menu_help'),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_ai_menu_keyboard(lang='uz'):
    """AI features menu"""
    keyboard = [
        [
            InlineKeyboardButton(get_text('ai_text', lang), callback_data='ai_text'),
            InlineKeyboardButton(get_text('ai_image', lang), callback_data='ai_image'),
        ],
        [
            InlineKeyboardButton(get_text('ai_summarize', lang), callback_data='ai_summarize'),
            InlineKeyboardButton(get_text('ai_reply', lang), callback_data='ai_reply'),
        ],
        [InlineKeyboardButton(get_text('back_main', lang), callback_data='back_main')],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_payment_menu_keyboard(lang='uz'):
    """Payment menu with card info"""
    keyboard = [
        [
            InlineKeyboardButton(get_text('copy_card', lang), callback_data='copy_card'),
        ],
        [
            InlineKeyboardButton(get_text('open_payme', lang), url='https://payme.uz'),
        ],
        [InlineKeyboardButton(get_text('back_main', lang), callback_data='back_main')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_admin_keyboard(lang='uz'):
    """Admin panel keyboard"""
    keyboard = [
        [
            InlineKeyboardButton(get_text('admin_stats', lang), callback_data='admin_stats'),
            InlineKeyboardButton(get_text('admin_users', lang), callback_data='admin_users'),
        ],
        [
            InlineKeyboardButton(get_text('admin_broadcast', lang), callback_data='admin_broadcast'),
            InlineKeyboardButton(get_text('admin_settings', lang), callback_data='admin_settings'),
        ],
        [InlineKeyboardButton(get_text('back_main', lang), callback_data='back_main')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_back_button(lang='uz'):
    """Simple back button"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(get_text('back_main', lang), callback_data='back_main')]
    ])

def get_confirm_keyboard(action: str, lang='uz'):
    """Confirmation keyboard"""
    keyboard = [
        [
            InlineKeyboardButton(f"{EMOJI['success']} Confirm", callback_data=f'confirm_{action}'),
            InlineKeyboardButton(f"{EMOJI['error']} Cancel", callback_data='back_main'),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_settings_keyboard(lang='uz'):
    """Settings menu keyboard"""
    keyboard = [
        [
            InlineKeyboardButton(get_text('settings_notifications', lang), callback_data='settings_notif'),
            InlineKeyboardButton(get_text('settings_language', lang), callback_data='settings_lang'),
        ],
        [
            InlineKeyboardButton(get_text('settings_theme', lang), callback_data='settings_theme'),
            InlineKeyboardButton(get_text('settings_privacy', lang), callback_data='settings_privacy'),
        ],
        [InlineKeyboardButton(get_text('back_main', lang), callback_data='back_main')],
    ]
    return InlineKeyboardMarkup(keyboard)

def get_language_keyboard(lang='uz'):
    """Language selection keyboard"""
    back_text = get_text('back_settings', lang)
    keyboard = [
        [
            InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data='lang_uz'),
            InlineKeyboardButton("🇬🇧 English", callback_data='lang_en'),
        ],
        [InlineKeyboardButton(back_text, callback_data='menu_settings')],
    ]
    return InlineKeyboardMarkup(keyboard)
