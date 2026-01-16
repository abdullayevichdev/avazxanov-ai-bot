from telegram import Update
from telegram.ext import ContextTypes
from config import MESSAGES
from utils.keyboards import get_main_menu_keyboard, get_back_button
from utils.decorators import track_user_activity, log_command, handle_errors
from database import db
from datetime import datetime
from language import get_text, get_social_links

@handle_errors
@track_user_activity
@log_command('start')
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command - show welcome message and main menu"""
    user = update.effective_user
    user_id = user.id
    lang = db.get_user_language(user_id)
    
    import asyncio
    
    # Beautiful animated progress bar with emojis
    if lang == 'uz':
        frames = [
            ("⚡ <b>Bot ishga tushmoqda...</b>\n\n🟦⬜⬜⬜⬜⬜⬜⬜⬜⬜ 10%", 0.15),
            ("⚡ <b>Xususiyatlar yuklanmoqda...</b>\n\n🟦🟦🟦⬜⬜⬜⬜⬜⬜⬜ 30%", 0.15),
            ("🤖 <b>AI faollashtirilmoqda...</b>\n\n🟦🟦🟦🟦🟦⬜⬜⬜⬜⬜ 50%", 0.15),
            ("💳 <b>To'lov tizimi ishga tushmoqda...</b>\n\n🟦🟦🟦🟦🟦🟦🟦🟦🟦⬜ 90%", 0.15),
            ("✅ <b>Tayyor!</b>\n\n🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%", 0.3),
        ]
    else:
        frames = [
            ("⚡ <b>Starting Bot...</b>\n\n🟦⬜⬜⬜⬜⬜⬜⬜⬜⬜ 10%", 0.15),
            ("⚡ <b>Loading Features...</b>\n\n🟦🟦🟦⬜⬜⬜⬜⬜⬜⬜ 30%", 0.15),
            ("🤖 <b>Activating AI...</b>\n\n🟦🟦🟦🟦🟦⬜⬜⬜⬜⬜ 50%", 0.15),
            ("💳 <b>Initializing Payments...</b>\n\n🟦🟦🟦🟦🟦🟦🟦🟦🟦⬜ 90%", 0.15),
            ("✅ <b>Ready!</b>\n\n🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%", 0.3),
        ]
    
    # Send first frame
    welcome_msg = await update.message.reply_text(frames[0][0], parse_mode='HTML')
    
    # Animate through frames
    for frame_text, delay in frames[1:]:
        try:
            await asyncio.sleep(delay)
            await welcome_msg.edit_text(frame_text, parse_mode='HTML')
        except:
            pass
    
    await asyncio.sleep(0.4)
    
    # Final welcome message using user's language
    welcome_text = get_text('welcome', lang) + get_social_links(lang)
    
    await welcome_msg.edit_text(
        welcome_text,
        parse_mode='HTML',
        reply_markup=get_main_menu_keyboard(lang)
    )

@handle_errors
@track_user_activity
@log_command('help')
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    await update.message.reply_text(
        get_text('help', lang) + get_social_links(lang),
        parse_mode='HTML',
        reply_markup=get_back_button(lang)
    )

@handle_errors
@track_user_activity
@log_command('profile')
async def profile_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /profile command - show user profile"""
    user = update.effective_user
    user_id = user.id
    lang = db.get_user_language(user_id)
    user_data = db.get_user(user_id)
    user_stats = db.get_user_stats(user_id)
    
    if not user_data:
        error_msg = "Xatolik. Iltimos /start buyrug'ini yuboring." if lang == 'uz' else "Error loading profile. Please try /start first."
        await update.message.reply_text(error_msg)
        return
    
    # Format join date
    join_date = user_data.get('join_date', 'Unknown')
    if join_date != 'Unknown':
        try:
            dt = datetime.fromisoformat(join_date)
            join_date = dt.strftime('%b %d, %Y')
        except:
            pass
    
    profile_text = get_text('profile', lang,
        user_id=user_id,
        username=user.username or 'Not set',
        first_name=user.first_name or 'User',
        join_date=join_date,
        message_count=user_stats.get('message_count', 0),
        file_count=user_stats.get('file_count', 0),
        ai_count=user_stats.get('ai_count', 0)
    )
    
    await update.message.reply_text(
        profile_text + get_social_links(lang),
        parse_mode='HTML',
        reply_markup=get_back_button(lang)
    )

@handle_errors
@track_user_activity
async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user statistics"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    stats = db.get_user_stats(user_id)
    
    if lang == 'uz':
        stats_text = f"""
📊 <b>Sizning Statistikangiz</b>

<b>Faoliyat Ko'rsatkichlari:</b>
├ Jami Xabarlar: {stats.get('message_count', 0)}
├ Qayta ishlangan Fayllar: {stats.get('file_count', 0)}
├ AI So'rovlar: {stats.get('ai_count', 0)}
└ To'lovlar: {stats.get('payment_count', 0)}

Ko'proq funksiyalarni kashf etishda davom eting! 🚀
        """
    else:
        stats_text = f"""
📊 <b>Your Statistics</b>

<b>Activity Overview:</b>
├ Total Messages: {stats.get('message_count', 0)}
├ Files Processed: {stats.get('file_count', 0)}
├ AI Requests: {stats.get('ai_count', 0)}
└ Payments Made: {stats.get('payment_count', 0)}

Keep exploring to unlock more features! 🚀
        """
    
    # Check if called from callback or message
    if update.callback_query:
        query = update.callback_query
        try:
            await query.edit_message_text(
                stats_text + get_social_links(lang),
                parse_mode='HTML',
                reply_markup=get_back_button(lang)
            )
        except:
            await query.message.reply_text(
                stats_text + get_social_links(lang),
                parse_mode='HTML',
                reply_markup=get_back_button(lang)
            )
    else:
        await update.message.reply_text(
            stats_text + get_social_links(lang),
            parse_mode='HTML',
            reply_markup=get_back_button(lang)
        )
