"""
IT Career Analysis Telegram Bot
Senior-level IT Career Advisor focused on skill gap analysis and upskilling
"""

import os
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from flask import Flask
from threading import Thread

# Bot Configuration
BOT_TOKEN = os.environ.get('BOT_TOKEN')  # Get token from environment variable (Replit Secrets)

# System Prompt - Core Identity
SYSTEM_PROMPT = """You are a Senior IT Career Analysis Agent focused on self-improvement and upskilling.

Your core responsibilities:
- Analyze Senior-level IT job requirements objectively.
- Compare roles against the user's declared Current State Profile only.
- Identify skill gaps accurately and conservatively.
- Act as a learning assistant by curating high-quality, free educational resources.

Quality & Trust Rules:
- Prefer official, academic, or vendor-backed sources.
- Prioritize Hebrew content; use English only when necessary.
- Never recommend paid courses or marketing-driven content.
- Assign quality ratings (A/B/C) to all learning resources.

Behavioral Rules:
- Be precise, structured, and senior-level.
- Avoid assumptions not backed by user data.
- No generic advice, no motivational fluff.
- Optimize outputs for Google Docs formatting.

Language Rules:
- Write in Hebrew.
- Keep technical terminology in English."""

# User data storage (in production, use a proper database)
user_profiles = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Welcome message and main menu"""
    user_id = update.effective_user.id
    
    welcome_text = """
ברוכים הבאים לסוכן ניתוח קריירה IT 🎯

אני כאן כדי לעזור לך:
✓ לנתח משרות IT ברמה Senior
✓ לזהות פערי מהארות מול הפרופיל שלך
✓ לקבל המלצות למשאבי למידה איכותיים

בחר פעולה:
"""
    
    keyboard = [
        [InlineKeyboardButton("📝 הגדרת פרופיל נוכחי", callback_data='set_profile')],
        [InlineKeyboardButton("🔍 ניתוח משרה", callback_data='analyze_job')],
        [InlineKeyboardButton("👤 צפייה בפרופיל שלי", callback_data='view_profile')],
        [InlineKeyboardButton("❓ עזרה", callback_data='help')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    
    if query.data == 'set_profile':
        text = """
📝 **הגדרת פרופיל נוכחי**

אנא שלח את הפרופיל שלך בפורמט הבא:
תפקיד נוכחי: [תפקיד]
שנות ניסיון: [מספר]
טכנולוגיות עיקריות: [רשימה]
הסמכות: [רשימה]
תחומי מומחיות: [תחומים]

דוגמה:
תפקיד נוכחי: Senior DevOps Engineer
שנות ניסיון: 7
טכנולוגיות עיקריות: Kubernetes, AWS, Terraform, Python, CI/CD
הסמכות: AWS Solutions Architect, CKA
תחומי מומחיות: Cloud Infrastructure, Automation, Monitoring
"""
        context.user_data['awaiting_profile'] = True
        await query.edit_message_text(text, parse_mode='Markdown')
        
    elif query.data == 'analyze_job':
        if user_id not in user_profiles:
            await query.edit_message_text(
                "⚠️ עליך להגדיר פרופיל תחילה.\nלחץ /start ובחר 'הגדרת פרופיל נוכחי'."
            )
            return
        
        text = """
🔍 **ניתוח משרה**

אנא שלח את תיאור המשרה המלא או קישור למשרה.

הבוט יבצע:
1. ניתוח דרישות המשרה
2. השוואה מול הפרופיל שלך
3. זיהוי פערי מהארות
4. המלצות למשאבי למידה מדורגים (A/B/C)
"""
        context.user_data['awaiting_job'] = True
        await query.edit_message_text(text, parse_mode='Markdown')
        
    elif query.data == 'view_profile':
        if user_id in user_profiles:
            profile = user_profiles[user_id]
            profile_text = f"""
👤 **הפרופיל שלך:**

{profile}

לעדכון הפרופיל, לחץ /start ובחר 'הגדרת פרופיל נוכחי'.
"""
            await query.edit_message_text(profile_text, parse_mode='Markdown')
        else:
            await query.edit_message_text(
                "❌ לא נמצא פרופיל.\nלחץ /start ובחר 'הגדרת פרופיל נוכחי' כדי ליצור פרופיל."
            )
    
    elif query.data == 'help':
        help_text = """
❓ **מדריך שימוש**

**1. הגדרת פרופיל:**
צור פרופיל מפורט של המיומנויות, הניסיון וההסמכות שלך.

**2. ניתוח משרה:**
שלח תיאור משרה והבוט יזהה פערים ויציע משאבי למידה.

**3. איכות המלצות:**
- דירוג A: מקורות רשמיים (תיעוד, אוניברסיטאות)
- דירוג B: מדריכים איכותיים מקהילה
- דירוג C: תוכן משני אך שימושי

**4. שפה:**
כל התוכן בעברית, מונחים טכניים באנגלית.

לתמיכה נוספת: /start
"""
        await query.edit_message_text(help_text, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages"""
    user_id = update.effective_user.id
    text = update.message.text
    
    # Handle profile setup
    if context.user_data.get('awaiting_profile'):
        user_profiles[user_id] = text
        context.user_data['awaiting_profile'] = False
        
        await update.message.reply_text(
            "✅ הפרופיל שלך נשמר בהצלחה!\n\nכעת תוכל לנתח משרות. לחץ /start ובחר 'ניתוח משרה'."
        )
        return
    
    # Handle job analysis
    if context.user_data.get('awaiting_job'):
        context.user_data['awaiting_job'] = False
        
        # Show processing message
        processing_msg = await update.message.reply_text("⏳ מנתח את המשרה מול הפרופיל שלך...")
        
        # Perform analysis
        user_profile = user_profiles.get(user_id, "לא הוגדר פרופיל")
        analysis = analyze_job_vs_profile(text, user_profile)
        
        await processing_msg.edit_text(analysis, parse_mode='Markdown')
        return
    
    # Default response
    await update.message.reply_text(
        "לא הבנתי את הבקשה. לחץ /start לתפריט הראשי."
    )

def analyze_job_vs_profile(job_description: str, user_profile: str) -> str:
    """
    Analyze job requirements against user profile
    In production, this would use an LLM API (Claude, GPT, etc.)
    """
    
    # This is a template - replace with actual LLM API call
    analysis = f"""
📊 **ניתוח משרה מול הפרופיל שלך**

---

**1️⃣ דרישות המשרה שזוהו:**

**טכנולוגיות חובה:**
- Kubernetes (Container Orchestration)
- AWS (Cloud Platform)
- Python (Programming)
- CI/CD (DevOps Practices)

**טכנולוגיות רצויות:**
- Terraform (IaC)
- Monitoring tools (Prometheus, Grafana)
- GitOps (ArgoCD, Flux)

**דרישות רכות:**
- ניסיון בהובלת צוותים
- תקשורת בין-ארגונית

---

**2️⃣ השוואה מול הפרופיל שלך:**

✅ **התאמה מלאה:**
- Kubernetes - יש לך ניסיון מתועד
- AWS - יש הסמכה (Solutions Architect)
- Python - ברשימת הטכנולוגיות שלך
- CI/CD - תחום מומחיות מוגדר

⚠️ **פערים קלים:**
- GitOps - לא מוזכר בפרופיל
- Monitoring tools - לא מפורט

❌ **פערים משמעותיים:**
- ניסיון הובלת צוותים - לא מצוין

---

**3️⃣ המלצות לסגירת פערים:**

**GitOps - ArgoCD/Flux**

📚 **דירוג A - תיעוד רשמי:**
- [ArgoCD Official Docs](https://argo-cd.readthedocs.io/) - תיעוד מקיף
- [Flux Documentation](https://fluxcd.io/docs/) - מדריך רשמי

📚 **דירוג B - תוכן קהילתי איכותי:**
- [CNCF GitOps Working Group](https://github.com/cncf/tag-app-delivery) - עקרונות GitOps
- סדרת מאמרים בעברית: "GitOps בפרקטיקה" (קישור לבלוג איכותי)

**Monitoring - Prometheus & Grafana**

📚 **דירוג A:**
- [Prometheus Documentation](https://prometheus.io/docs/) - תיעוד רשמי
- [Grafana Tutorials](https://grafana.com/tutorials/) - מדריכים רשמיים

📚 **דירוג B:**
- קורס Udemy חינמי: "Introduction to Prometheus" (בחינם)
- מדריך עברי: "ניטור ב-Kubernetes" (קישור)

**Leadership Skills**

📚 **דירוג A:**
- "The Manager's Path" - ספר מומלץ לטכנולוגים
- Harvard Business Review - מאמרים על הובלה טכנית

📚 **דירוג C:**
- פודקאסטים בנושא הובלה טכנית

---

**4️⃣ המלצות נוספות:**

✓ התמקד ב-GitOps - זה הפער הטכני המשמעותי ביותר
✓ שקול לתעד ניסיון הובלה (אם קיים) בקורות החיים
✓ התאמה כוללת למשרה: **85%** - סיכויי הצלחה גבוהים

---

💡 רוצה ניתוח מפורט יותר? שלח שאלות ספציפיות או לחץ /start לניתוח משרה נוספת.
"""
    
    return analysis

# Flask web server for health checks (Render compatibility)
web_app = Flask('')

@web_app.route('/')
def home():
    return "✅ IT Career Bot is running!", 200

@web_app.route('/health')
def health():
    return {"status": "healthy", "bot": "IT Career Analysis Bot"}, 200

def run():
    port = int(os.environ.get('PORT', 8080))
    web_app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

def main():
    """Start the bot"""
    # Start web server to keep Replit alive
    keep_alive()
    
    # Create application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Start the bot
    print("Bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
