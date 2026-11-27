<div align="center">

<a href="https://github.com/YOUR-USERNAME/telegram-pc-shutdown-bot">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=1500&color=2CA5E0&center=true&vCenter=true&width=700&height=60&lines=Telegram+PC+Shutdown+Bot;Shut+down+your+PC+remotely;One+message.+One+command.+PC+off." alt="Telegram PC Shutdown Bot" />
</a>

![Author](https://img.shields.io/badge/AUTHOR-GABRIELE%20TECH-yellowgreen?style=for-the-badge)
![Platform](https://img.shields.io/badge/PLATFORM-WINDOWS-0078D6?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-ACTIVE-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/LICENSE-MIT-orange?style=for-the-badge)

</div>

---

**telegram-pc-shutdown-bot** is a simple Python Telegram bot that **shuts down your Windows PC remotely**. Just send `spegni` to the bot from anywhere, whether from your phone or another device.

## How it works

The program runs in the background on your PC and listens for messages sent to your Telegram bot. When it receives the `spegni` command, it runs the Windows `shutdown` system command.

**Security:** the bot only responds to your own chat ID. Messages from anyone else are ignored, so nobody can shut down your PC even if they find your bot.

<img width="829" height="254" alt="pcbot" src="https://github.com/user-attachments/assets/0fe8e906-4799-43af-a6ac-f2ba6fc672da" />


## Requirements

- Windows 10/11
- [Python 3.9 or higher](https://www.python.org/downloads/) (during installation, check **"Add Python to PATH"**)
- A Telegram account
- The PC must be turned on and connected to the internet

## Step-by-step installation

### 1. Download the project

```bash
git clone https://github.com/YOUR-USERNAME/telegram-pc-shutdown-bot.git
cd telegram-pc-shutdown-bot
```

Alternatively, download the ZIP from GitHub (**Code → Download ZIP**) and extract it.

### 2. Install the dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your bot on Telegram

1. Open Telegram and search for **@BotFather**.
2. Send `/newbot` and follow the instructions (choose a name and a username).
3. BotFather will give you a **token** that looks like `123456789:ABC...`. Copy it and do not share it with anyone.

### 4. Find your chat ID

1. On Telegram, search for **@userinfobot** and press **Start**.
2. It will reply with your numeric **ID** (e.g. `123456789`).

### 5. Add your token and chat ID to the file

Open `telegram_shutdown_bot.py` in a text editor (even Notepad works) and edit these two lines:

```python
TOKEN = "INSERISCI_QUI_IL_TUO_TOKEN"   # the token you got from @BotFather
MY_CHAT_ID = 0                         # your numeric ID, without quotes
```

For example: `MY_CHAT_ID = 123456789`. Save the file.

### 6. Start the bot

```bash
python telegram_shutdown_bot.py
```

You will see `Bot avviato. In ascolto dei messaggi...` (bot started, listening for messages). Now open the chat with your bot on Telegram and send **`spegni`**: the PC will shut down after 5 seconds.

> **Recommended:** once everything is set up and working, configure the bot to **start automatically when Windows starts** (see [Start automatically with Windows](#start-automatically-with-windows-optional)), so it is always ready.
>
> **Do not close the terminal window** (or the background startup window) while the bot is running: closing it stops the bot, and you will no longer be able to shut down your PC remotely. If it gets in the way, just minimize it.

## Commands

| Message | Action |
|---------|--------|
| `spegni`, `shutdown`, `spegni pc` | Shuts down the PC |
| any other text | Shows the available commands |

## Customization

- **Shutdown delay:** change the number after `/t` in the line `os.system("shutdown /s /t 5")` (in seconds).
- **Keywords:** edit the `SHUTDOWN_KEYWORDS` set.
- **Cancel a shutdown already in progress:** run `shutdown /a` from the Command Prompt.

## Start automatically with Windows (optional)

To keep the bot always running:

1. Press `Win + R`, type `shell:startup` and press Enter.
2. Create a file named `start_bot.bat` in that folder with the following content (adjust the path):

```bat
@echo off
cd /d C:\path\to\the\project
pythonw telegram_shutdown_bot.py
```

<img width="762" height="298" alt="schema" src="https://github.com/user-attachments/assets/cd71d368-90e7-4d7a-bfb6-3e438edd6112" />


## Security

- **Never publish your token** on GitHub, not even by accident: after adding your own data to the file, do not commit that version.
- If you think your token has been exposed, revoke it immediately: @BotFather → `/revoke`.
- Anyone who has the token can control the bot.

## License

Distributed under the MIT License. You are free to use and modify it.
