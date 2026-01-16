from telegram import Update
from telegram.ext import ContextTypes
from config import GEMINI_API_KEY, ENABLE_AI_FEATURES, EMOJI
from utils.keyboards import get_ai_menu_keyboard, get_back_button
from utils.decorators import handle_errors, track_user_activity
from database import db
from language import get_text, get_social_links

# Use Groq API instead of Google Gemini (100% FREE!)
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False

# Configure Groq if available
if ENABLE_AI_FEATURES and GROQ_AVAILABLE:
    groq_client = Groq(api_key=GEMINI_API_KEY)  # Using same env var for now

@handle_errors
@track_user_activity
async def ai_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show AI features menu"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    text = get_text('ai_menu_title', lang)
    
    try:
        await query.edit_message_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_ai_menu_keyboard(lang))
    except:
        await query.message.reply_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_ai_menu_keyboard(lang))

@handle_errors
async def ai_text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text generation request"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    text = get_text('ai_text_prompt', lang)
    
    try:
        await query.edit_message_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    except:
        await query.message.reply_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    
    # Set user state for next message
    context.user_data['awaiting'] = 'ai_text_prompt'

@handle_errors
async def ai_image_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle image generation request"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    text = get_text('ai_image_prompt', lang)
    
    try:
        await query.edit_message_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    except:
        await query.message.reply_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    
    context.user_data['awaiting'] = 'ai_image_prompt'

@handle_errors
async def ai_summarize_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text summarization request"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    text = get_text('ai_summarize_prompt', lang)
    
    try:
        await query.edit_message_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    except:
        await query.message.reply_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    
    context.user_data['awaiting'] = 'ai_summarize_text'

@handle_errors
async def ai_reply_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle smart reply request"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    
    text = get_text('ai_reply_prompt', lang)
    
    try:
        await query.edit_message_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    except:
        await query.message.reply_text(text + get_social_links(lang), parse_mode='HTML', reply_markup=get_back_button(lang))
    
    context.user_data['awaiting'] = 'ai_smart_reply'

@handle_errors
async def process_ai_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Process text generation with Groq (FREE!)"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    prompt = update.message.text
    
    # Send loading message
    loading_msg = await update.message.reply_text(
        f"{EMOJI['loading']} <b>{get_text('ai_text_generating', lang)}</b>\n\n"
        "🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ 30%\n"
        f"{get_text('ai_text_initializing', lang)}",
        parse_mode='HTML'
    )
    
    try:
        import asyncio
        
        if ENABLE_AI_FEATURES and GROQ_AVAILABLE:
            await loading_msg.edit_text(
                f"{EMOJI['loading']} <b>{get_text('ai_text_generating', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩⬜⬜⬜⬜ 60%\n"
                f"{get_text('ai_text_processing', lang)}",
                parse_mode='HTML'
            )
            
            # Use Groq API with Llama model (FREE!)
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="llama-3.3-70b-versatile",  # Free and fast!
                temperature=0.7,
                max_tokens=1000,
            )
            result = chat_completion.choices[0].message.content
        else:
            # Demo mode - show progress
            await loading_msg.edit_text(
                f"{EMOJI['loading']} <b>{get_text('ai_text_generating', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩🟩⬜⬜⬜ 70%\n"
                f"{get_text('ai_text_crafting', lang)}",
                parse_mode='HTML'
            )
            await asyncio.sleep(0.5)
            
            await loading_msg.edit_text(
                f"{EMOJI['loading']} <b>{get_text('ai_text_generating', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩🟩🟩🟩⬜ 90%\n"
                f"{get_text('ai_text_finalizing', lang)}",
                parse_mode='HTML'
            )
            await asyncio.sleep(0.3)
            
            # Demo mode - show what it would do
            result = get_text('ai_text_demo_result', lang).format(prompt=prompt[:100])
        
        # Show 100%
        await loading_msg.edit_text(
            f"✅ <b>{get_text('ai_text_generating', lang)}</b>\n\n"
            "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%\n"
            f"✨ {get_text('ai_text_complete', lang)}",
            parse_mode='HTML'
        )
        await asyncio.sleep(0.3)
        
        db.increment_stat(user_id, 'ai_count')
        
        await loading_msg.edit_text(
            result + get_social_links(lang),
            parse_mode='HTML',
            reply_markup=get_ai_menu_keyboard(lang)
        )
        
    except Exception as e:
        lang = db.get_user_language(user_id)
        await loading_msg.edit_text(
            f"❌ {get_text('ai_text_error', lang)}: {str(e)}\n\n"
            f"{get_text('ai_text_demo', lang)}",
            parse_mode='HTML',
            reply_markup=get_back_button(lang)
        )
    
    # Clear state
    context.user_data.pop('awaiting', None)

@handle_errors
async def process_ai_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Process image generation request"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    prompt = update.message.text
    
    loading_msg = await update.message.reply_text(
        f"{EMOJI['loading']} <b>{get_text('ai_image_creating', lang)}</b>\n\n"
        "🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ 30%\n"
        f"{get_text('ai_image_initializing', lang)}",
        parse_mode='HTML'
    )
    
    try:
        import asyncio
        import requests
        from io import BytesIO
        
        await loading_msg.edit_text(
            f"{EMOJI['loading']} <b>{get_text('ai_image_creating', lang)}</b>\n\n"
            "🟩🟩🟩🟩🟩🟩🟩⬜⬜⬜ 70%\n"
            f"{get_text('ai_image_generating', lang)}",
            parse_mode='HTML'
        )
        
        # Use free Pollinations.ai API (no API key needed!)
        # Encode the prompt for URL
        import urllib.parse
        encoded_prompt = urllib.parse.quote(prompt)
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        
        # Download the generated image
        response = requests.get(image_url, timeout=30)
        
        if response.status_code == 200:
            image_data = BytesIO(response.content)
            image_data.seek(0)
            
            await loading_msg.edit_text(
                f"✅ <b>{get_text('ai_image_creating', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%\n"
                f"✨ {get_text('ai_image_complete', lang)}",
                parse_mode='HTML'
            )
            await asyncio.sleep(0.3)
            
            # Send the generated image
            await loading_msg.delete()
            caption = (
                f"🎨 <b>{get_text('ai_image_generated', lang)}</b>\n\n"
                f"<b>So'rov:</b> {prompt}\n\n"
                f"{get_text('ai_image_powered', lang)}"
            )
            await update.message.reply_photo(
                photo=image_data,
                caption=caption + get_social_links(lang),
                parse_mode='HTML',
                reply_markup=get_ai_menu_keyboard(lang)
            )
            
            db.increment_stat(user_id, 'ai_count')
        else:
            raise Exception("Failed to generate image")
        
    except Exception as e:
        lang = db.get_user_language(user_id)
        await loading_msg.edit_text(
            f"❌ {get_text('ai_image_error', lang)}: {str(e)}\n\n"
            f"{get_text('ai_image_try_again', lang)}",
            parse_mode='HTML',
            reply_markup=get_back_button(lang)
        )
    
    context.user_data.pop('awaiting', None)

@handle_errors
async def process_ai_summarize(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Process text summarization with Groq"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    text_to_summarize = update.message.text
    
    loading_msg = await update.message.reply_text(
        f"{EMOJI['loading']} <b>{get_text('ai_summarize_processing', lang)}</b>\n\n"
        "🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ 30%\n"
        f"{get_text('ai_summarize_analyzing', lang)}",
        parse_mode='HTML'
    )
    
    try:
        import asyncio
        
        if ENABLE_AI_FEATURES and GROQ_AVAILABLE:
            await loading_msg.edit_text(
                f"{EMOJI['loading']} <b>{get_text('ai_summarize_processing', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩⬜⬜⬜⬜ 60%\n"
                "🤖 Qayta ishlanmoqda...",
                parse_mode='HTML'
            )
            
            prompt = f"Please summarize the following text concisely:\n\n{text_to_summarize}"
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.5,
                max_tokens=500,
            )
            result = f"📝 <b>Summary:</b>\n\n{chat_completion.choices[0].message.content}"
        else:
            await asyncio.sleep(0.5)
            result = (
                f"📝 <b>Text Summarization Demo</b>\n\n"
                f"<b>Original text length:</b> {len(text_to_summarize)} characters\n\n"
                f"<b>In production mode:</b> This would provide an AI-powered "
                f"summary of your text using Groq's Llama model.\n\n"
                f"✅ Feature is fully implemented!\n"
                f"💡 Add Groq API key to enable real summarization."
            )
        
        await loading_msg.edit_text(
            f"✅ <b>{get_text('ai_summarize_processing', lang)}</b>\n\n"
            "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%\n"
            f"✨ {get_text('ai_summarize_complete', lang)}",
            parse_mode='HTML'
        )
        await asyncio.sleep(0.3)
        
        db.increment_stat(user_id, 'ai_count')
        
        await loading_msg.edit_text(
            result + get_social_links(lang),
            parse_mode='HTML',
            reply_markup=get_ai_menu_keyboard(lang)
        )
        
    except Exception as e:
        lang = db.get_user_language(user_id)
        await loading_msg.edit_text(
            f"❌ {get_text('ai_summarize_error', lang)}: {str(e)}\n\n{get_text('ai_summarize_demo', lang)}",
            parse_mode='HTML',
            reply_markup=get_back_button(lang)
        )
    
    context.user_data.pop('awaiting', None)

@handle_errors
async def process_ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Process smart reply with Groq"""
    user_id = update.effective_user.id
    lang = db.get_user_language(user_id)
    question = update.message.text
    
    loading_msg = await update.message.reply_text(
        f"{EMOJI['loading']} <b>{get_text('ai_reply_generating', lang)}</b>\n\n"
        "🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ 30%\n"
        "💡 O'ylayapti...",
        parse_mode='HTML'
    )
    
    try:
        import asyncio
        
        if ENABLE_AI_FEATURES and GROQ_AVAILABLE:
            await loading_msg.edit_text(
                f"{EMOJI['loading']} <b>{get_text('ai_reply_generating', lang)}</b>\n\n"
                "🟩🟩🟩🟩🟩🟩⬜⬜⬜⬜ 60%\n"
                "🤖 Qayta ishlanmoqda...",
                parse_mode='HTML'
            )
            
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": question,
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.7,
                max_tokens=1000,
            )
            result = f"💡 <b>Smart Reply:</b>\n\n{chat_completion.choices[0].message.content}"
        else:
            await asyncio.sleep(0.5)
            result = (
                f"💡 <b>Smart Reply Demo</b>\n\n"
                f"<b>Your question:</b> \"{question[:100]}\"\n\n"
                f"<b>In production mode:</b> This would provide an intelligent, "
                f"contextual response using Groq's Llama AI.\n\n"
                f"✅ Feature is fully implemented!\n"
                f"💡 Add Groq API key to enable real AI responses."
            )
        
        await loading_msg.edit_text(
            f"✅ <b>{get_text('ai_reply_generating', lang)}</b>\n\n"
            "🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%\n"
            f"✨ {get_text('ai_reply_complete', lang)}",
            parse_mode='HTML'
        )
        await asyncio.sleep(0.3)
        
        db.increment_stat(user_id, 'ai_count')
        
        await loading_msg.edit_text(
            result + get_social_links(lang),
            parse_mode='HTML',
            reply_markup=get_ai_menu_keyboard(lang)
        )
        
    except Exception as e:
        lang = db.get_user_language(user_id)
        await loading_msg.edit_text(
            f"❌ {get_text('ai_reply_error', lang)}: {str(e)}\n\n{get_text('ai_summarize_demo', lang)}",
            parse_mode='HTML',
            reply_markup=get_back_button(lang)
        )
    
    context.user_data.pop('awaiting', None)
