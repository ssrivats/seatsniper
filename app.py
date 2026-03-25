from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

import asyncio

# In-memory storage (temporary)
TRACKERS = {}
TASKS = {}

# ----------------------
# /start
# ----------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Seat Sniper\n\n"
        "Type:\n"
        "track <movie names>\n\n"
        "Example:\n"
        "track youth, dhurandhar"
    )

# ----------------------
# track command
# ----------------------
async def track(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id

    if not context.args:
        await update.message.reply_text("❌ Please enter movie names.\nExample: track youth")
        return

    # Parse movies
    raw_text = " ".join(context.args)
    movies = [m.strip().lower() for m in raw_text.split(",")]

    TRACKERS[user_id] = {
        "movies": movies,
        "status": "running"
    }

    movie_list = "\n".join([f"🎬 {m.title()}" for m in movies])

    await update.message.reply_text(
        f"⚡ Watch Now Mode Activated\n\n"
        f"Tracking:\n\n{movie_list}\n\n"
        f"📍 Theatres:\nPalazzo, Express Avenue, Sathyam\n\n"
        f"🎟️ Seats:\nELITE (Rows A/B/C)\n\n"
        f"Starting now..."
    )

# ----------------------
# /active
# ----------------------
async def active(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id

    if user_id not in TRACKERS:
        await update.message.reply_text("📭 No active trackers")
        return

    tracker = TRACKERS[user_id]

    movie_list = "\n".join([
        f"{i+1}. 🎬 {m.title()} — Running"
        for i, m in enumerate(tracker["movies"])
    ])

    await update.message.reply_text(f"🎯 Active Trackers:\n\n{movie_list}")

# ----------------------
# /stop
# ----------------------
async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id

    if user_id not in TRACKERS:
        await update.message.reply_text("Nothing to stop")
        return

    if not context.args:
        # stop all
        del TRACKERS[user_id]
        await update.message.reply_text("🛑 Stopped all trackers")
        return

    movie_to_stop = " ".join(context.args).strip().lower()

    tracker = TRACKERS[user_id]
    tracker["movies"] = [m for m in tracker["movies"] if m != movie_to_stop]

    if not tracker["movies"]:
        del TRACKERS[user_id]
        await update.message.reply_text("🛑 All tracking stopped")
    else:
        await update.message.reply_text(f"✅ Stopped tracking {movie_to_stop.title()}")

# ----------------------
# Main
# ----------------------
if __name__ == "__main__":
    BOT_TOKEN = "8699125079:AAFKTUPCp3EFZScXiIK49BAwsTGfr013igs"

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("track", track))
    app.add_handler(CommandHandler("active", active))
    app.add_handler(CommandHandler("stop", stop))

    print("Bot running...")
    app.run_polling()
