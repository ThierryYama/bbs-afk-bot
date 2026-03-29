# 🌸 BBS AFK Farm Bot

An automatic farming bot for **Story Quests** in the mobile game **Bleach Brave Souls**, running via ADB on Linux using OpenCV image recognition.

---

## ⚙️ How it works

The bot takes screenshots of your phone via ADB and uses template matching (OpenCV) to identify buttons on the screen. Once found, it automatically sends a tap to the device. The cycle repeats indefinitely.

**Loop flow:**
```
Start Quest → [auto combat] → Skip Cutscene (if any) → Tap Screen → Next Quest → ...
```

---

## 📋 Requirements

- Linux (tested on Fedora 43)
- Python 3.8+
- Android phone with **USB Debugging** enabled
- USB cable
- Bleach Brave Souls installed on the phone

---

## 📦 Installation

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/bbs-afk-bot.git
cd bbs-afk-bot
```

**2. Install Python dependencies:**
```bash
pip install opencv-python pillow numpy
```

**3. Install ADB:**
```bash
# Fedora
sudo dnf install android-tools -y

# Ubuntu/Debian
sudo apt install adb -y
```

**4. Connect your phone and authorize USB debugging:**
```bash
adb devices
# Accept the authorization popup on your phone
```

---

## 🖼️ Capturing templates

Before running the bot, you need to capture each button as a reference image. For each button, navigate to the corresponding screen in the game and run:

```bash
# Take a screenshot of the current screen
adb -s YOUR_DEVICE_ID exec-out screencap -p > screen.png

# Open the interactive cropping tool
python3 crop_template.py screen.png assets/BUTTON_NAME.png
```

In the window that opens, **click and drag** around the button and confirm with **ENTER**.

**Required buttons:**

| File | When to capture |
|---|---|
| `assets/prepare_quest.png` | Quest preparation screen |
| `assets/start_quest.png` | Screen with Start Quest button visible |
| `assets/skip_button.png` | During a cutscene |
| `assets/tap_screen.png` | Post-combat result screen |
| `assets/next_quest.png` | Screen with Next Quest button visible |

---

## 🚀 Usage

**1. Find your device ID:**
```bash
adb devices
```

**2. Edit `farmbot.py` and set your device ID:**
```python
DEVICE = "YOUR_DEVICE_ID"
```

**3. Leave the game open on the quest selection screen and run:**
```bash
python3 farmbot.py
```

**4. To stop the bot:**
```
CTRL + C
```

---

## 🗂️ Project structure

```
bbs-afk-bot/
├── farmbot.py          # Main bot
├── crop_template.py    # Template cropping utility
├── assets/
│   ├── prepare_quest.png
│   ├── start_quest.png
│   ├── skip_button.png
│   ├── tap_screen.png
│   └── next_quest.png
└── README.md
```

---

## 🔧 Configuration

At the top of `farmbot.py` you can adjust the recognition thresholds if the bot is generating false positives or failing to detect a button:

```python
# Increase to be more strict (avoids false positives)
# Decrease if the bot is not recognizing the button
tap_if_found(screen, ASSETS["skip"], "Skip Cutscene", threshold=0.85)
```

---

## 📡 Mirroring the screen (optional)

To monitor the bot in real time on Linux, use scrcpy:

```bash
scrcpy -s YOUR_DEVICE_ID
```

---

## ⚠️ Disclaimer

This project is intended for personal and educational use only. The use of bots may violate the game's terms of service. Use at your own risk.
