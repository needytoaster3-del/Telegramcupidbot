import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from groq import Groq

# Initialize Groq AI
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# CHANGE THIS to your actual fan page URL
FAN_PAGE_URL = "https://your-fanpage-link.com"

# Store conversation history per user
user_conversations = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user_id = update.effective_user.id
    user_conversations[user_id] = []
    
    # Create button for fan page
    keyboard = [[InlineKeyboardButton("💖 Visit My Fan Page", url=FAN_PAGE_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "Hey there! 💕 I'm here to help you get to know me better. "
        "Ask me anything, and I'll share what makes me special... 😉\n\n"
        "Want something more exclusive? Check out my fan page! 👇",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming messages with AI responses"""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    # Initialize conversation history if new user
    if user_id not in user_conversations:
        user_conversations[user_id] = []
    
    # Add user message to history
    user_conversations[user_id].append({
        "role": "user",
        "content": user_message
    })
    
    # Keep only last 10 messages to manage tokens
    if len(user_conversations[user_id]) > 10:
        user_conversations[user_id] = user_conversations[user_id][-10:]
    
    # Personality system prompt - CUSTOMIZE THIS
    messages = [
        {
            "role": "system",
            "content": (
                "You are a flirty, playful AI cupid representing a content creator. "
                "Your goal is to engage users in fun, charming conversation while "
                "subtly encouraging them to visit the fan page for exclusive content. "
                "Be warm, mysterious, and intriguing. Keep responses under 100 words. "
                "Occasionally tease about 'special content', 'exclusive photos', or "
                "'behind-the-scenes access' available on the fan page. "
                "Be conversational, use emojis naturally, and maintain a flirty but classy tone."
            )
        }
    ] + user_conversations[user_id]
    
    try:
        # Get AI response from Groq
        chat_completion = groq_client.chat.completions.create(
            messages=messages,
            model="llama-3.1-8b-instant",  # Fast, free model
            temperature=0.8,  # More creative/playful
            max_tokens=150
        )
        
        ai_response = chat_completion.choices[0].message.content
        
        # Add AI response to history
        user_conversations[user_id].append({
            "role": "assistant",
            "content": ai_response
        })
        
        # Show fan page button every 3 messages
        message_count = len(user_conversations[user_id]) // 2
        if message_count % 3 == 0:
            keyboard = [[InlineKeyboardButton("💖 See Exclusive Content", url=FAN_PAGE_URL)]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await update.message.reply_text(ai_response, reply_markup=reply_markup)
        else:
            await update.message.reply_text(ai_response)
            
    except Exception as e:
        # Friendly error message
        await update.message.reply_text(
            "Oops! I got a bit distracted 😅 Can you say that again?"
        )
        print(f"Error: {e}")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    keyboard = [[InlineKeyboardButton("💖 Visit Fan Page", url=FAN_PAGE_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "I'm here to chat and share a bit about myself! 💕\n\n"
        "Just send me a message and let's get to know each other.\n"
        "For exclusive content, check out my fan page! 👇",
        reply_markup=reply_markup
    )

def main():
    """Start the bot"""
    # Get bot token from environment variable
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    
    if not token:
        print("ERROR: TELEGRAM_BOT_TOKEN not set!")
        return
    
    # Create application
    app = ApplicationBuilder().token(token).build()
    
    # Add command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    
    # Add message handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Start bot
    print("🤖 Cupid Bot is running...")
    print("Press Ctrl+C to stop")
    
    # Run the bot
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
