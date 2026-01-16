# Language configurations for the bot
# Supports Uzbek (uz) and English (en)

LANGUAGES = {
    'uz': {
        # Welcome and basic messages
        'welcome': """
🎉 <b>Professional Bot'ga xush kelibsiz!</b>

Bu bot zamonaviy imkoniyatlarni namoyish qiladi:

🤖 <b>AI Xususiyatlar</b>
├ Matn yaratish va tahlil
├ Rasm yaratish
└ Aqlli javoblar

📊 <b>Analitika va Admin</b>
├ Foydalanuvchi statistikasi
├ Xususiyatlarni kuzatish
└ Broadcast tizimi

💳 <b>To'lov Tizimi</b>
└ Karta orqali to'lov

ℹ️ <b>Eslatma:</b> Barcha funksiyalar to'liq ishlamoqda!

👇 <b>Quyidagi tugmalardan birini tanlang!</b>
        """,
        
        'help': """
📚 <b>Yordam va Buyruqlar</b>

<b>Asosiy Buyruqlar:</b>
/start - Asosiy menyu
/help - Yordam xabari
/profile - Profilingiz
/stats - Statistika

<b>Xususiyatlar:</b>
🤖 AI Asboblar - Matn va rasm yaratish
💳 To'lovlar - Karta orqali to'lov
⚙️ Sozlamalar - Sozlamalarni o'zgartirish

<b>Admin Buyruqlar:</b> (Faqat adminlar)
/admin - Admin paneli
/broadcast - Xabar yuborish
/users - Foydalanuvchilar boshqaruvi

Yordam kerakmi? Qo'llab-quvvatlash xizmatiga murojaat qiling!
        """,
        
        'profile': """
👤 <b>Sizning Profilingiz</b>

<b>Foydalanuvchi ID:</b> {user_id}
<b>Foydalanuvchi nomi:</b> @{username}
<b>Ism:</b> {first_name}
<b>A'zo bo'lgan sana:</b> {join_date}

📊 <b>Statistika:</b>
├ Yuborilgan xabarlar: {message_count}
└ AI so'rovlar: {ai_count}

⚙️ Sozlamalarni o'zgartirish uchun /settings dan foydalaning
        """,
        
        # Menu buttons
        'menu_ai': '🤖 AI Xususiyatlar',
        'menu_payment': '💳 To`lov',
        'menu_stats': '📊 Statistika',
        'menu_settings': '⚙️ Sozlamalar',
        'menu_help': '❓ Yordam',

        'back_main': '🔙 Asosiy Menyu',
        
        # AI Features
        'ai_menu_title': '🤖 <b>AI Xususiyatlar</b>\n\nQuyidagi AI asboblardan birini tanlang:',
        'ai_text': '✨ Matn Yaratish',
        'ai_image': '🎨 Rasm Yaratish',
        'ai_summarize': '📝 Matnni Qisqartirish',
        'ai_reply': '💡 Aqlli Javob',
        
        'ai_text_prompt': """
✨ <b>Matn Yaratish</b>

Menga so'rov yuboring va men sizga matn yarataman!

<i>Misol: Robot haqida qisqa hikoya yoz</i>
        """,
        
        'ai_image_prompt': """
🎨 <b>Rasm Yaratish</b>

Menga tavsif yuboring va men rasm yarataman!

<i>Misol: Kelajak shahri quyosh botishida</i>
        """,
        
        'ai_summarize_prompt': """
📝 <b>Matnni Qisqartirish</b>

Menga uzun matn yuboring va men uni qisqartiraman!

<i>Demo: Bu xususiyat AI yordamida uzun matnni qisqartiradi</i>
        """,
        
        'ai_reply_prompt': """
💡 <b>Aqlli Javob</b>

Menga savol bering va men sizga aqlli javob beraman!

<i>Misol: AI avtomatlashtirish qanday foydali?</i>
        """,
        
        'ai_text_generating': 'Matn yaratilmoqda...',
        'ai_text_initializing': '🤖 AI ishga tushirilmoqda...',
        'ai_text_processing': '💭 So\'rov qayta ishlanmoqda...',
        'ai_text_crafting': '✨ Javob tayyorlanmoqda...',
        'ai_text_finalizing': '📝 Yakunlanmoqda...',
        'ai_text_complete': 'Matn yaratish yakunlandi!',
        'ai_text_error': 'Matn yaratishda xatolik yuz berdi.',
        'ai_text_demo': 'Bu AI matn yaratish imkoniyatini namoyish qiluvchi demo versiya.',
        
        'ai_image_creating': 'AI bilan rasm yaratilmoqda...',
        'ai_image_initializing': '🎨 Ishga tushirilmoqda...',
        'ai_image_generating': '✨ Rasm yaratilmoqda...',
        'ai_image_complete': 'Rasm yaratish yakunlandi!',
        'ai_image_generated': 'AI tomonidan yaratilgan rasm',
        'ai_image_powered': '✨ <i>AI tomonidan quvvatlanadi</i>',
        'ai_image_error': 'Rasm yaratishda xatolik yuz berdi.',
        'ai_image_try_again': 'Iltimos, boshqa so\'rov bilan qayta urinib ko\'ring.',
        
        'ai_summarize_processing': 'Matn qisqartirilmoqda...',
        'ai_summarize_analyzing': '📊 Matn tahlil qilinmoqda...',
        'ai_summarize_complete': 'Matn qisqartirish yakunlandi!',
        'ai_summarize_error': 'Matn qisqartirishda xatolik yuz berdi.',
        'ai_summarize_demo': 'Bu demo xususiyat.',
        
        'ai_reply_generating': 'Aqlli javob yaratilmoqda...',
        'ai_reply_complete': 'Aqlli javob yaratish yakunlandi!',
        'ai_reply_error': 'Aqlli javob yaratishda xatolik yuz berdi.',
        
        'ai_text_demo_result': """📝 <b>Demo Javob</b>

Bu AI matn yaratish imkoniyatini namoyish qiluvchi demo versiya.

<b>Sizning so'rovingiz:</b> "{prompt}"

<b>Ishlab chiqarish rejimida:</b> Bu Google Gemini 1.5 Flash yordamida to'liq, AI bilan quvvatlangan javob yaratadi. Javob kontekstual, ijodiy va sizning ehtiyojlaringizga mos bo'ladi.

✅ Xususiyat to'liq amalga oshirildi va tayyor!
💡 Haqiqiy AI javoblarini yoqish uchun Google Gemini API kalitini (BEPUL) qo'shing.

🔗 Bepul API olish: https://makersuite.google.com/app/apikey""",
        
        
        # Payment
        'payment_menu_title': """
💳 <b>To'lov Tizimi</b>

Quyidagi karta raqamiga to'lov qiling:

💳 <b>Karta raqami:</b> <code>5614682209202581</code>
👤 <b>Karta egasi:</b> ABDULLA DEDAXANOV

<b>To'lov qilish uchun:</b>
1️⃣ Karta raqamini nusxalang
2️⃣ Payme yoki boshqa ilova orqali to'lov qiling
3️⃣ To'lov tasdiqini yuboring

<i>To'lovdan keyin bot xizmatlaridan foydalanishingiz mumkin</i>
        """,
        
        'copy_card': '📋 Karta Raqamini Nusxalash',
        'open_payme': '💰 Payme\'da Ochish',
        
        # Settings
        'settings_title': """
⚙️ <b>Sozlamalar</b>

Bot sozlamalarini o'zgartiring:

🔔 <b>Bildirishnomalar</b> - Ogohlantirishlarni boshqarish
🌐 <b>Til</b> - Tilni tanlang
🎨 <b>Mavzu</b> - Ko'rinishni sozlang
🔐 <b>Maxfiylik</b> - Xavfsizlik sozlamalari
        """,
        
        'settings_notifications': '🔔 Bildirishnomalar',
        'settings_language': '🌐 Til',
        'settings_theme': '🎨 Mavzu',
        'settings_privacy': '🔐 Maxfiylik',
        
        'language_select': """
🌐 <b>Til Sozlamalari</b>

Bot tilini tanlang:
        """,
        
        'language_uzbek': '🇺🇿 O\'zbekcha',
        'language_english': '🇬🇧 English',
        
        # Settings - Notifications
        'notifications_settings': """
🔔 <b>Bildirishnomalar Sozlamalari</b>

Botdan qanday bildirishnomalarni olishni tanlang:

<b>Joriy holat:</b>
├ Bildirishnomalar: ✅ Yoqilgan
├ Ovoz: ✅ Yoqilgan
└ Vaqt: 24/7

Quyidagi sozlamalarni o'zgartirishingiz mumkin:
        """,
        'notif_enable': '✅ Yoqish',
        'notif_disable': '❌ O\'chirish',
        'notif_sound': '🔊 Ovozni o\'zgartirish',
        'notif_enabled': '✅ Bildirishnomalar yoqildi!',
        'notif_disabled': '❌ Bildirishnomalar o\'chirildi!',
        'back_settings': '🔙 Sozlamalarga qaytish',
        
        # Settings - Theme
        'theme_settings': """
🎨 <b>Mavzu Sozlamalari</b>

Botning ko'rinishini tanlang:

<b>Mavjud mavzular:</b>
├ ☀️ Yengil mavzu - Oq fon, qora matn
├ 🌙 Qora mavzu - Qora fon, oq matn
└ 🤖 Avtomatik - Tizim sozlamasiga moslashadi

Quyidagi mavzulardan birini tanlang:
        """,
        'theme_light': '☀️ Yengil',
        'theme_dark': '🌙 Qora',
        'theme_auto': '🤖 Avtomatik',
        'theme_changed': '✅ Mavzu "{theme}" ga o\'zgartirildi!',
        
        # Settings - Privacy
        'privacy_settings': """
🔐 <b>Maxfiylik Sozlamalari</b>

Sizning ma'lumotlaringizni boshqarish:

<b>Xavfsizlik:</b>
├ Ma'lumotlarni ko'rish
├ Ma'lumotlarni o'chirish
└ Bloklanganlar ro'yxati

<b>Eslatma:</b> Barcha ma'lumotlaringiz xavfsiz saqlanadi va faqat sizga tegishli.

Quyidagi amallardan birini tanlang:
        """,
        'privacy_data': '👁️ Ma\'lumotlarni ko\'rish',
        'privacy_delete': '🗑️ Ma\'lumotlarni o\'chirish',
        'privacy_blocklist': '🚫 Bloklanganlar ro\'yxati',
        'privacy_data_info': """
👁️ <b>Sizning Ma'lumotlaringiz</b>

<b>Foydalanuvchi ID:</b> {user_id}
<b>Foydalanuvchi nomi:</b> @{username}

<b>Statistika:</b>
├ Yuborilgan xabarlar: {message_count}
└ Qayta ishlangan fayllar: {file_count}

<i>Barcha ma'lumotlaringiz xavfsiz saqlanadi</i>
        """,
        'privacy_delete_confirm': '⚠️ Ma\'lumotlarni o\'chirishni tasdiqlash kerak. Bu amalni qaytarib bo\'lmaydi!',
        'privacy_delete_dialog': """⚠️ <b>Ma'lumotlarni O'chirish</b>

Sizning barcha ma'lumotlaringiz o'chiriladi:
├ Profil ma'lumotlari
├ Statistika
├ Xabar tarixi
└ Barcha saqlangan ma'lumotlar

<b>⚠️ Eslatma:</b> Bu amalni qaytarib bo'lmaydi!

Ma'lumotlarni o'chirishni tasdiqlaysizmi?""",
        'privacy_delete_yes': '✅ Ha, o\'chirish',
        'privacy_delete_no': '❌ Yo\'q, bekor qilish',
        'privacy_delete_success': """✅ <b>Ma'lumotlar muvaffaqiyatli o'chirildi</b>

Sizning barcha ma'lumotlaringiz botdan o'chirildi.

Agar qayta foydalanmoqchi bo'lsangiz, /start buyrug'ini yuboring.""",
        'privacy_blocklist_info': '🚫 Sizda bloklangan foydalanuvchilar yo\'q.',
        'privacy_blocklist_display': """🚫 <b>Bloklanganlar Ro'yxati</b>

Sizda hozirda bloklangan foydalanuvchilar yo'q.

<b>Qanday ishlaydi:</b>
Bu bo'lim orqali siz botdan bloklangan foydalanuvchilarni ko'rishingiz va boshqarishingiz mumkin.

<i>Hozircha bloklanganlar yo'q</i>""",
        
        # Error messages
        'error_occurred': """❌ <b>Xatolik yuz berdi</b>

So'rovingizni qayta ishlashda muammo yuz berdi.
Iltimos, keyinroq qayta urinib ko'ring yoki qo'llab-quvvatlash xizmatiga murojaat qiling.

<i>Xatolik tafsilotlari logga yozildi.</i>""",
        'error_alert': 'Xatolik yuz berdi. Iltimos, qayta urinib ko\'ring.',
        'access_denied': """❌ <b>Kirish rad etildi</b>

Bu buyruq faqat administratorlar uchun mavjud.""",
        'rate_limit_exceeded': """⚠️ <b>Xabar yuborish cheklovidan oshib ketdi</b>

Iltimos, yana xabar yuborishdan oldin biroz kuting.
Cheklov: {limit} ta xabar {seconds} soniyada.""",
        
        # Admin
        'admin_panel': """
🛡️ <b>Admin Paneli</b>

📊 <b>Bot Statistikasi:</b>
├ Jami foydalanuvchilar: {total_users}
├ Bugun faol: {active_today}
├ Jami xabarlar: {total_messages}
└ AI so'rovlar: {total_ai_requests}

📈 <b>So\'nggi Faoliyat:</b>
├ Yangi foydalanuvchilar (24s): {new_users_24h}
├ Xabarlar (24s): {messages_24h}
└ Eng yuqori soat: {peak_hour}

Quyidagi admin amallardan birini tanlang:
        """,
        
        'admin_stats': '📊 Statistika',
        'admin_users': '👥 Foydalanuvchilar',
        'admin_broadcast': '📢 Xabar Yuborish',
        'admin_settings': '⚙️ Admin Sozlamalari',
        
    },
    
    'en': {
        # Welcome and basic messages
        'welcome': """
🎉 <b>Welcome to Professional Bot Showcase!</b>

This bot demonstrates cutting-edge capabilities:

🤖 <b>AI Features</b>
├ Text generation & analysis
├ Image creation
└ Smart responses

📊 <b>Analytics & Admin</b>
├ User statistics
├ Feature tracking
└ Broadcast system

💳 <b>Payment System</b>
└ Direct card payment

ℹ️ <b>Note:</b> All features are fully functional!

👇 <b>Choose an option below to explore!</b>
        """,
        
        'help': """
📚 <b>Help & Commands</b>

<b>Main Commands:</b>
/start - Show main menu
/help - This help message
/profile - View your profile
/stats - Your statistics

<b>Features:</b>
🤖 AI Tools - Generate text & images
💳 Payments - Card payment
⚙️ Settings - Customize preferences

<b>Admin Commands:</b> (Admin only)
/admin - Admin dashboard
/broadcast - Send broadcast message
/users - User management

Need assistance? Contact support!
        """,
        
        'profile': """
👤 <b>Your Profile</b>

<b>User ID:</b> {user_id}
<b>Username:</b> @{username}
<b>Name:</b> {first_name}
<b>Member Since:</b> {join_date}

📊 <b>Statistics:</b>
├ Messages Sent: {message_count}
└ AI Requests: {ai_count}

⚙️ Use /settings to customize your experience
        """,
        
        # Menu buttons
        'menu_ai': '🤖 AI Features',
        'menu_payment': '💳 Payment',
        'menu_stats': '📊 Statistics',
        'menu_settings': '⚙️ Settings',
        'menu_help': '❓ Help',
        'menu_news': '📰 Yangiliklar',
        'menu_games': '🎮 O`yinlar',
        'menu_tools': '🛠️ Asboblar',
        'menu_support': '🆘 Qo`llab-quvvatlash',
        'menu_about': 'ℹ️ Biz haqimizda',
        'back_main': '🔙 Back to Menu',
        
        # AI Features
        'ai_menu_title': '🤖 <b>AI Features</b>\n\nChoose an AI tool below:',
        'ai_text': '✨ Text Generation',
        'ai_image': '🎨 Image Creation',
        'ai_summarize': '📝 Summarize Text',
        'ai_reply': '💡 Smart Reply',
        
        'ai_text_prompt': """
✨ <b>Text Generation</b>

Please send me a prompt, and I'll generate text for you!

<i>Example: Write a short story about a robot</i>
        """,
        
        'ai_image_prompt': """
🎨 <b>Image Generation</b>

Send me a description, and I'll create an image!

<i>Example: A futuristic cityscape at sunset</i>
        """,
        
        'ai_summarize_prompt': """
📝 <b>Text Summarization</b>

Send me a long text, and I'll summarize it for you!

<i>Demo: This feature uses AI to condense long content</i>
        """,
        
        'ai_reply_prompt': """
💡 <b>Smart Reply</b>

Ask me anything, and I'll give you an intelligent response!

<i>Example: What are the benefits of AI automation?</i>
        """,
        
        
        # Payment
        'payment_menu_title': """
💳 <b>Payment System</b>

Make payment to the following card:

💳 <b>Card Number:</b> <code>5614682209202581</code>
👤 <b>Cardholder:</b> ABDULLA DEDAXANOV

<b>To make payment:</b>
1️⃣ Copy the card number
2️⃣ Pay via Payme or other app
3️⃣ Send payment confirmation

<i>After payment you can use bot services</i>
        """,
        
        'copy_card': '📋 Copy Card Number',
        'open_payme': '💰 Open in Payme',
        
        # Settings
        'settings_title': """
⚙️ <b>Settings</b>

Customize your bot experience:

🔔 <b>Notifications</b> - Manage alerts
🌐 <b>Language</b> - Choose your language
🎨 <b>Theme</b> - Personalize appearance
🔐 <b>Privacy</b> - Security settings
        """,
        
        'settings_notifications': '🔔 Notifications',
        'settings_language': '🌐 Language',
        'settings_theme': '🎨 Theme',
        'settings_privacy': '🔐 Privacy',
        
        'language_select': """
🌐 <b>Language Settings</b>

Choose bot language:
        """,
        
        'language_uzbek': '🇺🇿 Uzbek',
        'language_english': '🇬🇧 English',
        
        # Settings - Notifications
        'notifications_settings': """
🔔 <b>Notifications Settings</b>

Choose which notifications you want to receive from the bot:

<b>Current Status:</b>
├ Notifications: ✅ Enabled
├ Sound: ✅ Enabled
└ Time: 24/7

You can change the following settings:
        """,
        'notif_enable': '✅ Enable',
        'notif_disable': '❌ Disable',
        'notif_sound': '🔊 Change Sound',
        'notif_enabled': '✅ Notifications enabled!',
        'notif_disabled': '❌ Notifications disabled!',
        'back_settings': '🔙 Back to Settings',
        
        # Settings - Theme
        'theme_settings': """
🎨 <b>Theme Settings</b>

Choose bot appearance:

<b>Available Themes:</b>
├ ☀️ Light Theme - White background, black text
├ 🌙 Dark Theme - Black background, white text
└ 🤖 Auto - Matches system settings

Choose a theme below:
        """,
        'theme_light': '☀️ Light',
        'theme_dark': '🌙 Dark',
        'theme_auto': '🤖 Auto',
        'theme_changed': '✅ Theme changed to "{theme}"!',
        
        # Settings - Privacy
        'privacy_settings': """
🔐 <b>Privacy Settings</b>

Manage your data:

<b>Security:</b>
├ View Data
├ Delete Data
└ Blocklist

<b>Note:</b> All your data is securely stored and belongs only to you.

Choose an action below:
        """,
        'privacy_data': '👁️ View Data',
        'privacy_delete': '🗑️ Delete Data',
        'privacy_blocklist': '🚫 Blocklist',
        'privacy_data_info': """
👁️ <b>Your Data</b>

<b>User ID:</b> {user_id}
<b>Username:</b> @{username}

<b>Statistics:</b>
├ Messages Sent: {message_count}
└ Files Processed: {file_count}

<i>All your data is securely stored</i>
        """,
        'privacy_delete_confirm': '⚠️ Please confirm data deletion. This action cannot be undone!',
        'privacy_blocklist_info': '🚫 You have no blocked users.',
        'privacy_delete_dialog': """⚠️ <b>Delete Data</b>

All your data will be deleted:
├ Profile information
├ Statistics
├ Message history
└ All saved data

<b>⚠️ Warning:</b> This action cannot be undone!

Do you want to confirm data deletion?""",
        'privacy_delete_yes': '✅ Yes, Delete',
        'privacy_delete_no': '❌ No, Cancel',
        'privacy_delete_success': """✅ <b>Data Successfully Deleted</b>

All your data has been deleted from the bot.

If you want to use the bot again, send /start command.""",
        'privacy_blocklist_display': """🚫 <b>Blocklist</b>

You currently have no blocked users.

<b>How it works:</b>
This section allows you to view and manage users blocked from the bot.

<i>No blocked users at the moment</i>""",
        
        # Error messages
        'error_occurred': """❌ <b>An Error Occurred</b>

Something went wrong while processing your request.
Please try again later or contact support.

<i>Error details have been logged.</i>""",
        'error_alert': 'An error occurred. Please try again.',
        'access_denied': """❌ <b>Access Denied</b>

This command is only available to administrators.""",
        'rate_limit_exceeded': """⚠️ <b>Rate Limit Exceeded</b>

Please wait a moment before sending more messages.
Limit: {limit} messages per {seconds} seconds.""",
        
        # Admin
        'admin_panel': """
🛡️ <b>Admin Dashboard</b>

📊 <b>Bot Statistics:</b>
├ Total Users: {total_users}
├ Active Today: {active_today}
├ Total Messages: {total_messages}
└ Files Processed: {total_files}

📈 <b>Recent Activity:</b>
├ New Users (24h): {new_users_24h}
├ Messages (24h): {messages_24h}
└ Peak Hour: {peak_hour}

Choose an admin action below:
        """,
        
        'admin_stats': '📊 Statistics',
        'admin_users': '👥 Users',
        'admin_broadcast': '📢 Broadcast',
        'admin_settings': '⚙️ Admin Settings',
        
        # Social Media
        'social_media_info': '''
--------------------
🌐 <b>Biz bilan bog'laning</b>:
├ Telegram: <a href="https://t.me/Abdullayevich_design">@Abdullayevich_design</a>
└ Instagram: <a href="https://instagram.com/avazxanov_701">avazxanov_701</a>

<i>Abdulhay tomonidan professional ishlab chiqilgan</i>
        '''
    }
}

def get_text(key: str, lang: str = 'uz', **kwargs):
    """Get text in specified language with formatting"""
    # Default to Uzbek if language not found or key not found
    default_lang = 'uz'
    text = LANGUAGES.get(lang, LANGUAGES[default_lang]).get(key, LANGUAGES[default_lang].get(key, key))
    if kwargs:
        try:
            return text.format(**kwargs)
        except:
            return text
    return text

def get_social_links(lang: str = 'uz') -> str:
    """Get social media links based on language"""
    social_key = 'social_media_info'
    return LANGUAGES.get(lang, LANGUAGES['uz']).get(social_key, '')
