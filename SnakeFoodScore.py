import curses
import random
import time
import winsound
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCORE_FILE = os.path.join(BASE_DIR, "highscore.txt")

print(__file__)
print("Highscore file saved in:", SCORE_FILE)


def load_highscore():
    try:
        with open(SCORE_FILE, "r") as f:
            return int(f.read())
    except:
        return 0

def save_highscore(score):
    with open(SCORE_FILE, "w") as f:
        f.write(str(score))

high = load_highscore()

screen = curses.initscr()
curses.curs_set(0)
curses.start_color()
curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)  # Snake
curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)    # Food
curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)  # Score

sh, sw = screen.getmaxyx()
win = curses.newwin(sh, sw, 0, 0)
win.keypad(True)

win.addstr(sh // 2, sw // 2 - 18, "Choose difficulty to start: E (Easy), M (Medium), H (Hard)")
win.refresh()

diff_key = win.getch()

if diff_key in [ord('E'), ord('e')]:
    win.timeout(150)
elif diff_key in [ord('M'), ord('m')]:
    win.timeout(100)
elif diff_key in [ord('H'), ord('h')]:
    win.timeout(50)
else:

    win.timeout(100)

win.clear()
win.border()

#  snake and food
snake = [[sh // 2, sw // 4], [sh // 2, sw // 4 - 1], [sh // 2, sw // 4 - 2]]
food = [random.randint(1, sh - 2), random.randint(1, sw - 2)]
win.attron(curses.color_pair(2))
win.addch(food[0], food[1], curses.ACS_PI)
win.attroff(curses.color_pair(2))
direction = curses.KEY_RIGHT
score = 0

while True:
    win.attron(curses.color_pair(3))
    win.addstr(0, 2, f'Score: {score}')
    win.addstr(0, sw - 20, f'High: {high}')
    win.attroff(curses.color_pair(3))

    next_key = win.getch()
    direction = direction if next_key == -1 else next_key

    # head_position
    head = [snake[0][0], snake[0][1]]
    if direction == curses.KEY_DOWN:
        head[0] += 1
    elif direction == curses.KEY_UP:
        head[0] -= 1
    elif direction == curses.KEY_LEFT:
        head[1] -= 1
    elif direction == curses.KEY_RIGHT:
        head[1] += 1
    
    snake.insert(0, head)

    # colligion
    if (
        head[0] in [0, sh] or head[1] in [0, sw] or head in snake[1:]
    ):
       winsound.Beep(300, 500)
       break

    # eat food
    if head == food:
        score += 1
        winsound.Beep(1200, 200)
        while True:
            new_food = [random.randint(1, sh - 2), random.randint(1, sw - 2)]
            if new_food not in snake:
                food = new_food
                break 
        win.attron(curses.color_pair(2))
        symbols = [ord('@'), ord('O'), curses.ACS_DIAMOND, ord('#'),curses.ACS_PI]
        food_char = random.choice(symbols)
        win.addch(food[0], food[1], food_char)
        win.attroff(curses.color_pair(2))
    else:
        tail = snake.pop()
        win.addch(tail[0], tail[1], ' ')

    win.attron(curses.color_pair(1))
    win.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)
    win.attroff(curses.color_pair(1))

if score > high:
    high = score
    save_highscore(score)
win.clear()
msg1 = "GAME OVER!"
msg2 = f"Your score: {score}"
win.addstr(sh//2, sw//2 - len(msg1)//2, msg1, curses.A_BOLD)
win.addstr(sh//2 + 1, sw//2 - len(msg2)//2, msg2)
win.refresh()
time.sleep(2)
curses.endwin()
quit()
