"""
Bot Telegram per spegnere il PC da remoto (Windows).

SETUP:
1. pip install python-telegram-bot --upgrade
2. Sostituisci TOKEN con quello ricevuto da @BotFather
3. Sostituisci MY_CHAT_ID con il tuo ID (ottenuto da @userinfobot)
4. Esegui: python telegram_shutdown_bot.py
5. Su Telegram scrivi "spegni" al tuo bot

Il bot risponde SOLO ai messaggi che arrivano dal tuo chat ID,
per evitare che altre persone possano spegnerti il PC.
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# ---- CONFIGURAZIONE (da modificare) ----
TOKEN = "INSERISCI_QUI_IL_TUO_TOKEN"  # Token ricevuto da @BotFather
MY_CHAT_ID = 0  # Inserisci qui il tuo ID numerico (intero, senza virgolette)

# Parole chiave che attivano lo spegnimento (case-insensitive)
SHUTDOWN_KEYWORDS = {"spegni", "shutdown", "spegni pc"}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    text = (update.message.text or "").strip().lower()

    if chat_id != MY_CHAT_ID:
        logger.warning(f"Messaggio ignorato da chat_id non autorizzato: {chat_id}")
        return

    if text in SHUTDOWN_KEYWORDS:
        await update.message.reply_text("🔻 Ricevuto. Spegnimento del PC in corso...")
        logger.info("Comando di spegnimento ricevuto ed eseguito.")
        # Spegnimento su Windows
        os.system("shutdown /s /t 5")
        # /t 5 = 5 secondi di ritardo, cambia il numero se vuoi più tempo
    else:
        await update.message.reply_text(
            "Comandi disponibili: scrivi 'spegni' per spegnere il PC."
        )


def main():
    if TOKEN == "INSERISCI_QUI_IL_TUO_TOKEN" or MY_CHAT_ID == 0:
        raise SystemExit("Inserisci il tuo TOKEN e il tuo MY_CHAT_ID nel file prima di avviare il bot.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("Bot avviato. In ascolto dei messaggi...")
    app.run_polling()


if __name__ == "__main__":
    main()
