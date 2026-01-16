"""
Settings handlers for the bot
Handles notifications, theme, privacy settings
"""
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from utils.decorators import handle_errors
from database import db
from language import get_text

@handle_errors
async def notifications_settings_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle notifications settings"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    # Get current notification settings (you can extend this with database storage)
    notifications_text = get_text('notifications_settings', lang)
    
    keyboard = [
        [
            InlineKeyboardButton(
                get_text('notif_enable', lang), 
                callback_data='notif_toggle_on'
            ),
            InlineKeyboardButton(
                get_text('notif_disable', lang), 
                callback_data='notif_toggle_off'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('notif_sound', lang), 
                callback_data='notif_sound_toggle'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('back_settings', lang), 
                callback_data='menu_settings'
            ),
        ],
    ]
    
    try:
        await query.edit_message_text(
            notifications_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    except:
        await query.message.reply_text(
            notifications_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

@handle_errors
async def theme_settings_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle theme settings"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    theme_text = get_text('theme_settings', lang)
    
    keyboard = [
        [
            InlineKeyboardButton(
                get_text('theme_light', lang), 
                callback_data='theme_set_light'
            ),
            InlineKeyboardButton(
                get_text('theme_dark', lang), 
                callback_data='theme_set_dark'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('theme_auto', lang), 
                callback_data='theme_set_auto'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('back_settings', lang), 
                callback_data='menu_settings'
            ),
        ],
    ]
    
    try:
        await query.edit_message_text(
            theme_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    except:
        await query.message.reply_text(
            theme_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

@handle_errors
async def privacy_settings_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle privacy settings"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    privacy_text = get_text('privacy_settings', lang)
    
    keyboard = [
        [
            InlineKeyboardButton(
                get_text('privacy_data', lang), 
                callback_data='privacy_view_data'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('privacy_delete', lang), 
                callback_data='privacy_delete_data'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('privacy_blocklist', lang), 
                callback_data='privacy_blocklist'
            ),
        ],
        [
            InlineKeyboardButton(
                get_text('back_settings', lang), 
                callback_data='menu_settings'
            ),
        ],
    ]
    
    try:
        await query.edit_message_text(
            privacy_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    except:
        await query.message.reply_text(
            privacy_text,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

@handle_errors
async def handle_notification_toggle(update: Update, context: ContextTypes.DEFAULT_TYPE, enable: bool):
    """Handle notification toggle"""
    query = update.callback_query
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    if enable:
        await query.answer(get_text('notif_enabled', lang), show_alert=True)
    else:
        await query.answer(get_text('notif_disabled', lang), show_alert=True)
    
    # Small delay before refreshing to ensure alert is shown
    import asyncio
    await asyncio.sleep(0.3)
    
    # Refresh notifications settings
    await notifications_settings_handler(update, context)

@handle_errors
async def handle_theme_change(update: Update, context: ContextTypes.DEFAULT_TYPE, theme: str):
    """Handle theme change"""
    query = update.callback_query
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    theme_names = {
        'light': get_text('theme_light', lang),
        'dark': get_text('theme_dark', lang),
        'auto': get_text('theme_auto', lang)
    }
    
    await query.answer(
        get_text('theme_changed', lang).format(theme=theme_names.get(theme, theme)),
        show_alert=True
    )
    
    # Small delay before refreshing to ensure alert is shown
    import asyncio
    await asyncio.sleep(0.3)
    
    # Refresh theme settings
    await theme_settings_handler(update, context)

@handle_errors
async def handle_privacy_action(update: Update, context: ContextTypes.DEFAULT_TYPE, action: str):
    """Handle privacy actions"""
    query = update.callback_query
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    if action == 'view_data':
        await query.answer()  # Answer callback first
        
        user_data = db.get_user(user_id)
        user_stats = db.get_user_stats(user_id)
        
        # Format username properly
        username = user_data.get('username', '') if user_data else ''
        if username and not username.startswith('@'):
            username = '@' + username
        elif not username:
            username = 'N/A'
        
        data_text = get_text('privacy_data_info', lang).format(
            user_id=user_id,
            username=username,
            message_count=user_stats.get('message_count', 0),
            file_count=user_stats.get('file_count', 0)
        )
        
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton(
                get_text('back_settings', lang),
                callback_data='menu_settings'
            )
        ]])
        
        try:
            await query.edit_message_text(
                data_text,
                parse_mode='HTML',
                reply_markup=keyboard
            )
        except Exception as e:
            try:
                await query.message.reply_text(
                    data_text,
                    parse_mode='HTML',
                    reply_markup=keyboard
                )
            except:
                pass
    
    elif action == 'delete_data':
        # Show confirmation alert
        await query.answer(get_text('privacy_delete_confirm', lang), show_alert=True)
        
        # After alert, show confirmation dialog
        import asyncio
        await asyncio.sleep(0.5)
        
        confirm_text = get_text('privacy_delete_dialog', lang)
        confirm_keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    get_text('privacy_delete_yes', lang),
                    callback_data='privacy_delete_confirm_yes'
                ),
                InlineKeyboardButton(
                    get_text('privacy_delete_no', lang),
                    callback_data='menu_settings'
                )
            ]
        ])
        
        try:
            await query.message.reply_text(
                confirm_text,
                parse_mode='HTML',
                reply_markup=confirm_keyboard
            )
        except:
            pass
    
    elif action == 'blocklist':
        await query.answer()
        
        blocklist_text = get_text('privacy_blocklist_display', lang)
        blocklist_keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    get_text('back_settings', lang),
                    callback_data='menu_settings'
                )
            ]
        ])
        
        try:
            await query.edit_message_text(
                blocklist_text,
                parse_mode='HTML',
                reply_markup=blocklist_keyboard
            )
        except:
            try:
                await query.message.reply_text(
                    blocklist_text,
                    parse_mode='HTML',
                    reply_markup=blocklist_keyboard
                )
            except:
                pass

