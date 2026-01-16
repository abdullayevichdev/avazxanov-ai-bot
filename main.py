import logging
import pytz
import warnings
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    PreCheckoutQueryHandler,
    ContextTypes
)
from config import BOT_TOKEN, EMOJI, DATABASE_PATH
from database import db

# Import handlers
from handlers.start import start_command, help_command, profile_command, stats_command
from handlers.ai_features import (
    ai_menu_handler, ai_text_handler, ai_image_handler,
    ai_summarize_handler, ai_reply_handler, process_ai_text
)
from handlers.payment_demo import (
    payment_menu_handler, payment_premium_handler, payment_pro_handler,
    payment_enterprise_handler, precheckout_handler, successful_payment_handler,
    copy_card_handler
)
from handlers.admin_panel import (
    admin_command, admin_stats_handler, admin_users_handler,
    admin_broadcast_handler, process_broadcast
)
from handlers.settings import (
    notifications_settings_handler, theme_settings_handler, 
    privacy_settings_handler, handle_notification_toggle,
    handle_theme_change, handle_privacy_action
)

from utils.keyboards import get_main_menu_keyboard, get_settings_keyboard, get_language_keyboard
from utils.decorators import handle_errors
from language import get_text, get_social_links

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============================================================================
# CALLBACK QUERY ROUTER
# ============================================================================

@handle_errors
async def callback_query_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Route callback queries to appropriate handlers"""
    query = update.callback_query
    data = query.data
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    # Helper function to safely edit or send new message
    async def safe_send_or_edit(text, markup):
        """Try to edit message, if fails send new one"""
        try:
            await query.edit_message_text(
                text,
                parse_mode='HTML',
                reply_markup=markup
            )
        except:
            # If edit fails (e.g. message is photo/document), send new message
            await query.message.reply_text(
                text,
                parse_mode='HTML',
                reply_markup=markup
            )
    
    # Menu navigation
    if data == 'back_main':
        await query.answer()
        await safe_send_or_edit(
            get_text('welcome', lang),
            get_main_menu_keyboard(lang)
        )
    
    elif data == 'menu_ai':
        await ai_menu_handler(update, context)
    
    
    elif data == 'menu_payment':
        await payment_menu_handler(update, context)
    
    elif data == 'menu_stats':
        await query.answer()
        await stats_command(update, context)
    
    elif data == 'menu_help':
        await query.answer()
        await safe_send_or_edit(
            get_text('help', lang),
            get_main_menu_keyboard(lang)
        )
    
    elif data == 'menu_settings':
        await query.answer()
        await safe_send_or_edit(
            get_text('settings_title', lang),
            get_settings_keyboard(lang)
        )
    
    
    # AI Features
    elif data == 'ai_text':
        await ai_text_handler(update, context)
    elif data == 'ai_image':
        await ai_image_handler(update, context)
    elif data == 'ai_summarize':
        await ai_summarize_handler(update, context)
    elif data == 'ai_reply':
        await ai_reply_handler(update, context)
    
    
    # Payment
    elif data == 'copy_card':
        await copy_card_handler(update, context)
    elif data == 'pay_premium':
        await payment_premium_handler(update, context)
    elif data == 'pay_pro':
        await payment_pro_handler(update, context)
    elif data == 'pay_enterprise':
        await payment_enterprise_handler(update, context)
    
    # Settings - Language Selection
    elif data == 'settings_lang':
        await query.answer()
        await safe_send_or_edit(
            get_text('language_select', lang),
            get_language_keyboard(lang)
        )
    elif data == 'lang_uz':
        db.set_user_language(user_id, 'uz')
        await query.answer("✅ Til o'zbekchaga o'zgartirildi!", show_alert=True)
        await safe_send_or_edit(
            get_text('welcome', 'uz'),
            get_main_menu_keyboard('uz')
        )
    elif data == 'lang_en':
        db.set_user_language(user_id, 'en')
        await query.answer("✅ Language changed to English!", show_alert=True)
        await safe_send_or_edit(
            get_text('welcome', 'en'),
            get_main_menu_keyboard('en')
        )
    
    # Settings - Notifications
    elif data == 'settings_notif':
        await notifications_settings_handler(update, context)
    elif data == 'notif_toggle_on':
        await handle_notification_toggle(update, context, enable=True)
    elif data == 'notif_toggle_off':
        await handle_notification_toggle(update, context, enable=False)
    elif data == 'notif_sound_toggle':
        await query.answer(get_text('notif_enabled', lang), show_alert=True)
        await notifications_settings_handler(update, context)
    
    # Settings - Theme
    elif data == 'settings_theme':
        await theme_settings_handler(update, context)
    elif data == 'theme_set_light':
        await handle_theme_change(update, context, 'light')
    elif data == 'theme_set_dark':
        await handle_theme_change(update, context, 'dark')
    elif data == 'theme_set_auto':
        await handle_theme_change(update, context, 'auto')
    
    # Settings - Privacy
    elif data == 'settings_privacy':
        await privacy_settings_handler(update, context)
    elif data == 'privacy_view_data':
        await handle_privacy_action(update, context, 'view_data')
    elif data == 'privacy_delete_data':
        await handle_privacy_action(update, context, 'delete_data')
    elif data == 'privacy_blocklist':
        await handle_privacy_action(update, context, 'blocklist')
    elif data == 'privacy_delete_confirm_yes':
        await query.answer()
        user_id = update.effective_user.id
        lang = db.get_user_language(user_id)
        
        # Delete user data (in real implementation, you would delete from database)
        deleted_text = get_text('privacy_delete_success', lang)
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton(
                get_text('back_main', lang),
                callback_data='back_main'
            )
        ]])
        
        try:
            await query.edit_message_text(
                deleted_text,
                parse_mode='HTML',
                reply_markup=keyboard
            )
        except:
            await query.message.reply_text(
                deleted_text,
                parse_mode='HTML',
                reply_markup=keyboard
            )
    
    # Admin
    elif data == 'admin_stats':
        await admin_stats_handler(update, context)
    elif data == 'admin_users':
        await admin_users_handler(update, context)
    elif data == 'admin_broadcast':
        await admin_broadcast_handler(update, context)
    elif data == 'admin_settings':
        await query.answer()
        admin_text = get_text('admin_panel', lang, total_users=0, active_today=0, total_messages=0, total_files=0, new_users_24h=0, messages_24h=0, peak_hour='N/A') if lang == 'uz' else "⚙️ <b>Admin Settings</b>\n\nConfigure bot settings, rate limits, and features here.\n\n<i>This is a demo admin interface</i>"
        await safe_send_or_edit(
            admin_text,
            get_main_menu_keyboard(lang)
        )

# ============================================================================
# MESSAGE HANDLERS
# ============================================================================

@handle_errors
async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages based on current state"""
    
    # Check if waiting for specific input
    awaiting = context.user_data.get('awaiting')
    
    if awaiting == 'ai_text_prompt':
        await process_ai_text(update, context)
    elif awaiting == 'ai_image_prompt':
        from handlers.ai_features import process_ai_image
        await process_ai_image(update, context)
    elif awaiting == 'ai_summarize_text':
        from handlers.ai_features import process_ai_summarize
        await process_ai_summarize(update, context)
    elif awaiting == 'ai_smart_reply':
        from handlers.ai_features import process_ai_reply
        await process_ai_reply(update, context)
    elif awaiting == 'broadcast_message':
        await process_broadcast(update, context)
    else:
        # Default response
        user_id = update.effective_user.id
        lang = db.get_user_language(user_id)
        await update.message.reply_text(
            get_text('welcome', lang),
            parse_mode='HTML',
            reply_markup=get_main_menu_keyboard(lang)
        )

@handle_errors
async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle document uploads"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    await update.message.reply_text(
        get_text('welcome', lang),
        parse_mode='HTML',
        reply_markup=get_main_menu_keyboard(lang)
    )

@handle_errors
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle photo uploads"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    await update.message.reply_text(
        get_text('welcome', lang),
        parse_mode='HTML',
        reply_markup=get_main_menu_keyboard(lang)
    )

# ============================================================================
# ERROR HANDLER
# ============================================================================

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors caused by updates"""
    logger.error(f'Update {update} caused error {context.error}')

# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Start the bot"""
    
    # Suppress warnings
    warnings.filterwarnings('ignore', category=FutureWarning)
    warnings.filterwarnings('ignore', category=UserWarning)
    
    # Verify bot token
    if not BOT_TOKEN:
        print("❌ ERROR: BOT_TOKEN not found!")
        print("Please set your bot token in the .env file")
        return
    
    print("🤖 Starting Professional Showcase Bot...")
    print(f"📊 Database: {DATABASE_PATH}")
    
    # Set default timezone for APScheduler
    import os
    os.environ['TZ'] = 'UTC'
    
    # Create application with timezone fix  
    builder = Application.builder()
    builder.token(BOT_TOKEN)
    
    # Configure defaults with timezone
    try:
        from telegram.ext import Defaults
        defaults = Defaults(tzinfo=pytz.UTC)
        builder.defaults(defaults)
    except Exception as e:
        print(f"Warning: Could not set defaults: {e}")
    
    application = builder.build()
    
    # Command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("profile", profile_command))
    application.add_handler(CommandHandler("stats", stats_command))
    application.add_handler(CommandHandler("admin", admin_command))
    
    # Callback query handler (for inline buttons)
    application.add_handler(CallbackQueryHandler(callback_query_router))
    
    # Message handlers
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        handle_text_message
    ))
    application.add_handler(MessageHandler(
        filters.Document.ALL,
        handle_document
    ))
    application.add_handler(MessageHandler(
        filters.PHOTO,
        handle_photo
    ))
    
    # Payment handlers
    application.add_handler(PreCheckoutQueryHandler(precheckout_handler))
    application.add_handler(MessageHandler(
        filters.SUCCESSFUL_PAYMENT,
        successful_payment_handler
    ))
    
    # Error handler
    application.add_error_handler(error_handler)
    
    # Start bot
    print("✅ Bot started successfully!")
    print("📱 Send /start to begin")
    print("🛑 Press Ctrl+C to stop\n")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Bot stopped by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
    finally:
        db.close()
        print("👋 Goodbye!")
