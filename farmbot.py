import subprocess
import time
import cv2
import numpy as np
from PIL import Image
import io

DEVICE = "DEVICE_ID"
ASSETS = {
    "prepare_quest": "assets/prepare_quest.png",
    "start_quest":   "assets/start_quest.png",
    "skip":          "assets/skip_button.png",
    "tap_screen":    "assets/tap_screen.png",
    "next_quest":    "assets/next_quest.png",
}

def screenshot():
    raw = subprocess.check_output(["adb", "-s", DEVICE, "exec-out", "screencap", "-p"])
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

def find_template(screen, template_path, threshold=0.8):
    template = cv2.imread(template_path)
    result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(result)
    if max_val >= threshold:
        h, w = template.shape[:2]
        cx = max_loc[0] + w // 2
        cy = max_loc[1] + h // 2
        return (cx, cy)
    return None

def tap(x, y):
    subprocess.run(["adb", "-s", DEVICE, "shell", "input", "tap", str(x), str(y)])
    print(f"  ✅ Tap em ({x}, {y})")

def tap_if_found(screen, template_path, label, threshold=0.8):
    pos = find_template(screen, template_path, threshold)
    if pos:
        print(f"  🎯 Encontrado: {label}")
        tap(*pos)
        return True
    return False

def farm_loop():
    print("🚀 Bot iniciado! Deixe o jogo na tela de seleção de quest.")
    print("Pressione CTRL+C para parar.\n")
    time.sleep(2)

    quests = 0

    while True:
        time.sleep(1.5)
        screen = screenshot()

        # Prioridade 1: Skip cutscene
        if tap_if_found(screen, ASSETS["skip"], "Skip Cutscene", threshold=0.85):
            time.sleep(0.8)
            continue

        # Prioridade 2: Tap Screen (fim de combate)
        if tap_if_found(screen, ASSETS["tap_screen"], "Tap Screen", threshold=0.75):
            time.sleep(3)
            continue

        # Prioridade 3: Next Quest
        if tap_if_found(screen, ASSETS["next_quest"], "Next Quest", threshold=0.78):
            quests += 1
            print(f"  ➡️  Quests completadas: {quests}")
            time.sleep(3)
            continue

        # Prioridade 4: Prepare for Quest
        if tap_if_found(screen, ASSETS["prepare_quest"], "Prepare for Quest", threshold=0.78):
            time.sleep(2)
            continue

        # Prioridade 5: Start Quest
        if tap_if_found(screen, ASSETS["start_quest"], "Start Quest", threshold=0.78):
            time.sleep(3)
            continue

        print("  🔍 Aguardando...")

if __name__ == "__main__":
    farm_loop()
