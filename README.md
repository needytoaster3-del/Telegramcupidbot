# Telegram Cupid Bot

AI-powered Telegram bot that engages users and funnels them to a fan page.

## Features
- AI-powered conversations using Groq (free)
- Flirty, engaging personality
- Automatic fan page promotion
- Conversation memory per user
- Inline buttons for easy fan page access

## Setup Instructions

### 1. Create Telegram Bot
1. Open Telegram, search `@BotFather`
2. Send `/newbot`
3. Follow instructions to create bot
4. Save the API token

### 2. Get Groq API Key
1. Go to https://console.groq.com
2. Sign up (free)
3. Create API key
4. Save it

### 3. Deploy to Render
1. Fork this repo to your GitHub
2. Go to https://render.com
3. Sign up with GitHub
4. Click "New +" → "Web Service"
5. Connect this repository
6. Render will auto-detect settings from `render.yaml`
7. Add environment variables:
   - `TELEGRAM_BOT_TOKEN` = your bot token
   - `GROQ_API_KEY` = your Groq key
8. Click "Create Web Service"

### 4. Customize
Edit `bot.py`:
- Line 9: Change `FAN_PAGE_URL` to your actual fan page
- Lines 52-62: Customize AI personality in system prompt

### 5. Test
Find your bot on Telegram and send `/start`

## Free Tier Limits
- Render: 750 hours/month (sleeps after 15min inactivity)
- Groq: 14,400 requests/day

## Keep Bot Awake (Optional)
Use UptimeRobot.com to ping your bot every 5 minutes

## Troubleshooting
- Check Render logs if bot doesn't respond
- Verify environment variables are set correctly
- Ensure bot token and Groq key are valid
