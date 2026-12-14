"""
Icy Tower 2 - experimental auto-jumper (Windows)
Prototype: detects the green-haired character approximately and steers a virtual Xbox
controller. It is a heuristic, not a guaranteed 1000-platform solver.

Requirements:
  pip install -r requirements.txt
  Install the ViGEmBus virtual gamepad driver, then reboot.
Run:
  python icy_tower_bot.py
F6 = start/stop, F8 = emergency stop, ESC = quit.
"""

import time
import threading
import sys

import cv2
import mss
import numpy as np
import keyboard
import vgamepad as vg

RUNNING = False
QUIT = False
gamepad = vg.VX360Gamepad()

# The game view in the supplied screenshot is centered. The script captures
# the primary monitor and searches the lower portion for the player's green hair.
def find_player(frame):
    h, w = frame.shape[:2]
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # Green hair; filter small patches and broad moss/platform decorations.
    mask = cv2.inRange(hsv, np.array([35, 55, 45]), np.array([95, 255, 255]))
    roi_y = int(h * 0.30)
    mask[:roi_y, :] = 0
    mask[:, :int(w * 0.08)] = 0
    mask[:, int(w * 0.92):] = 0
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    count, labels, stats, cents = cv2.connectedComponentsWithStats(mask, 8)
    candidates = []
    for i in range(1, count):
        x, y, ww, hh, area = stats[i]
        if 35 <= area <= 1800 and 8 <= ww <= 75 and 8 <= hh <= 75:
            # Prefer green blobs around the lower half and approximately character-sized.
            score = abs((y + hh / 2) - h * 0.82) + abs(ww - 28) * 1.5 + abs(hh - 28)
            candidates.append((score, (x + ww / 2, y + hh / 2)))
    if not candidates:
        return None
    return min(candidates, key=lambda z: z[0])[1]


def release_all():
    gamepad.left_joystick(x_value=0, y_value=0)
    gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    gamepad.update()


def controller_step(x_axis, jump):
    gamepad.left_joystick(x_value=int(max(-1, min(1, x_axis)) * 30000), y_value=0)
    if jump:
        gamepad.press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    else:
        gamepad.release_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    gamepad.update()


def main():
    global RUNNING, QUIT
    print("Icy Tower bot prototype")
    print("F6 start/stop | F8 emergency stop | ESC quit")
    print("Make sure the virtual controller is installed and selected by the game.")
    direction = 1
    last_flip = time.time()
    last_jump = 0.0
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        while not QUIT:
            if keyboard.is_pressed("esc"):
                QUIT = True
                break
            if keyboard.is_pressed("f8"):
                RUNNING = False
                release_all()
                time.sleep(0.35)
            if keyboard.is_pressed("f6"):
                RUNNING = not RUNNING
                release_all()
                print("BOT:", "ON" if RUNNING else "OFF")
                time.sleep(0.35)

            if not RUNNING:
                time.sleep(0.05)
                continue

            frame = np.array(sct.grab(monitor))[:, :, :3]
            player = find_player(frame)
            now = time.time()

            # Basic wall-to-wall oscillation. The player detector gently biases
            # direction toward the center when the character is near an edge.
            x_axis = float(direction)
            if player:
                px, py = player
                screen_w = frame.shape[1]
                if px < screen_w * 0.28:
                    direction = 1
                    x_axis = 1.0
                elif px > screen_w * 0.72:
                    direction = -1
                    x_axis = -1.0
                # Jump pulses: short press, then release so the game sees repeated taps.
                jump = (now - last_jump) > 0.18
                if jump:
                    last_jump = now
            else:
                # If detection misses, keep moving and periodically tap jump.
                if now - last_flip > 1.15:
                    direction *= -1
                    last_flip = now
                jump = (now - last_jump) > 0.22
                if jump:
                    last_jump = now

            controller_step(x_axis, jump)
            time.sleep(0.045)

    RUNNING = False
    release_all()
    print("Bot stopped.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        release_all()
