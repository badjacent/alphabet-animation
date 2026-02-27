import curses, time, random, math

def main(stdscr):
    curses.curs_set(0)
    h, w = stdscr.getmaxyx()
    primes = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    for t_ in range(39):
        t = primes[40 - t_ if t_ > 20 else t_]
        x = [w // 2] * t
        y = [h // 2] * t
        for i in range(26):
            letter = chr(ord('a') + (i % 26))
            stdscr.clear()
            for tt in range(t):
                x[tt] = int((x[tt] + random.randint(-2, 2) * math.sqrt(t_))) % (w - 1)
                y[tt] = int((y[tt] + random.randint(-1, 1) * math.sqrt(t_))) % (h - 1)
                stdscr.addch(y[tt], x[tt], letter)
            stdscr.refresh()
            time.sleep(0.8 * random.random())
        time.sleep(1)
    time.sleep(100)
curses.wrapper(main)