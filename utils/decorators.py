from functools import wraps
from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_USER_IDS, RATE_LIMIT_MESSAGES, RATE_LIMIT_SECONDS
from database import db
from datetime import datetime, timedelta
import time

# Import get_text - use direct import
try:
    from language import get_text
except ImportError:
    # Fallback if import fails
    def get_text(key: str, lang: str = 'uz', **kwargs):
        """Fallback get_text function"""
        return key

# Rate limiting storage
user_message_times = {}

def admin_only(func):
    """Decorator to restrict command to admin users only"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        
        if user_id not in ADMIN_USER_IDS:
            lang = db.get_user_language(user_id)
            await update.message.reply_text(
                get_text('access_denied', lang),
                parse_mode='HTML'
            )
            return
        
        return await func(update, context)
    return wrapper

def track_user_activity(func):
    """Decorator to track user activity"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        # Update user in database - default to Uzbek
        db.add_user(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            language_code=user.language_code or 'uz'  # Default to Uzbek
        )
        
        # Update last active
        db.update_last_active(user.id)
        
        return await func(update, context)
    return wrapper

def rate_limit(func):
    """Decorator to implement rate limiting"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        current_time = time.time()
        
        # Initialize user's message times if not exists
        if user_id not in user_message_times:
            user_message_times[user_id] = []
        
        # Remove old timestamps
        user_message_times[user_id] = [
            t for t in user_message_times[user_id] 
            if current_time - t < RATE_LIMIT_SECONDS
        ]
        
        # Check if rate limit exceeded
        if len(user_message_times[user_id]) >= RATE_LIMIT_MESSAGES:
            lang = db.get_user_language(user_id)
            await update.message.reply_text(
                get_text('rate_limit_exceeded', lang).format(
                    limit=RATE_LIMIT_MESSAGES,
                    seconds=RATE_LIMIT_SECONDS
                ),
                parse_mode='HTML'
            )
            return
        
        # Add current timestamp
        user_message_times[user_id].append(current_time)
        
        return await func(update, context)
    return wrapper

def log_command(command_name: str):
    """Decorator to log command usage"""
    def decorator(func):
        @wraps(func)
        async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
            user_id = update.effective_user.id
            db.log_message(user_id, command_name)
            db.increment_stat(user_id, 'message_count')
            return await func(update, context)
        return wrapper
    return decorator

def handle_errors(func):
    """Decorator to handle errors gracefully"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            return await func(update, context)
        except Exception as e:
            import traceback
            print(f"Error in {func.__name__}: {e}")
            print(traceback.format_exc())
            
            # Get user language for error message
            try:
                user_id = update.effective_user.id if update.effective_user else None
                lang = db.get_user_language(user_id) if user_id else 'uz'
            except:
                lang = 'uz'
            
            try:
                error_message = get_text('error_occurred', lang)
                error_alert = get_text('error_alert', lang)
            except:
                error_message = """❌ <b>Xatolik yuz berdi</b>

So'rovingizni qayta ishlashda muammo yuz berdi.
Iltimos, keyinroq qayta urinib ko'ring yoki qo'llab-quvvatlash xizmatiga murojaat qiling.

<i>Xatolik tafsilotlari logga yozildi.</i>"""
                error_alert = 'Xatolik yuz berdi. Iltimos, qayta urinib ko\'ring.'
            
            try:
                if update.message:
                    await update.message.reply_text(error_message, parse_mode='HTML')
                elif update.callback_query:
                    await update.callback_query.answer(error_alert, show_alert=True)
                    try:
                        await update.callback_query.message.reply_text(error_message, parse_mode='HTML')
                    except:
                        pass  # If we can't send, at least we answered the callback
            except Exception as send_error:
                print(f"Failed to send error message: {send_error}")
    return wrapper
