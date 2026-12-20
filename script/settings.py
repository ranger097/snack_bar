import curses
import argparse
import json
import sys
import subprocess
import support
import os
import time
from pathlib import Path

"╭───────────────────────╮"
"│   󱇥 Update Complete   │"
"╰───────────────────────╯"

banner = r'''
  █████████                                █████         █████  
 ███░░░░░███                              ░░███         ░░███                         
░███    ░░░  ████████    ██████    ██████  ░███ █████    ░███████   ██████   ████████ 
░░█████████ ░░███░░███  ░░░░░███  ███░░███ ░███░░███     ░███░░███ ░░░░░███ ░░███░░███
 ░░░░░░░░███ ░███ ░███   ███████ ░███ ░░░  ░██████░      ░███ ░███  ███████  ░███ ░░░ 
 ███    ░███ ░███ ░███  ███░░███ ░███  ███ ░███░░███     ░███ ░███ ███░░███  ░███     
░░█████████  ████ █████░░████████░░██████  ████ █████    ████████ ░░████████ █████    
 ░░░░░░░░░  ░░░░ ░░░░░  ░░░░░░░░  ░░░░░░  ░░░░ ░░░░░    ░░░░░░░░   ░░░░░░░░ ░░░░░
'''

small_banner = r'''
   _____                  _      ____             
  / ____|                | |    |  _ \            
 | (___  _ __   __ _  ___| | __ | |_) | __ _ _ __ 
  \___ \| '_ \ / _` |/ __| |/ / |  _ < / _` | '__|
  ____) | | | | (_| | (__|   <  | |_) | (_| | |   
 |_____/|_| |_|\__,_|\___|_|\_\ |____/ \__,_|_|
'''

error_banner = r'''
⠀⠀⠀⠀⠀⠀⢀⡴⢲⡄⠀⠀⠀⢀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⡞⠀⠀⡇⠀⢀⡴⠋⠁⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣸⠁⠀⠀⡇⣠⠟⠀⠀⠀⣼⣠⣤⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣿⠀⢠⢤⡿⠃⣀⠀⢀⡞⠉⠁⠀⠀⠈⠙⠶⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣻⣰⡏⣼⢁⡴⠋⣰⠋⠀⠀⠀⠀⠀⠀⠀⠀⠹⡄⣀⡀⠀⠀⠀⠀
⠀⠀⠀⢀⡾⠋⠉⠁⠀⠙⠁⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡈⢷⠀⠀⠀⠀
⠀⠀⠀⣼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⠀⠀⠀⠀⠀⠀⠀⢀⣧⡾⠁⠀⠀⠀
⠀⠀⠀⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⠀⠀⠀⠀⠀⠀⠀⣾⠃⠀⠀⠀⠀⠀
⠀⠀⠀⣹⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠁⠀⠀⡀⠀⠀⢰⡾⠋⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢻⡇⣀⡀⠀⠺⣿⠇⠀⣀⣤⣄⣀⣠⣬⣥⣤⠾⠛⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠉⠛⠓⠂⠤⠤⠖⠊⠉⠉⠉⠉⠁⠀⠀⠀⠀
'''

def settings(stdscr):
    banner_text = banner.strip('\n').splitlines()
    small_banner_text = small_banner.strip('\n').splitlines()
    error_banner_text = error_banner.strip('\n').splitlines()
    curses.use_default_colors()
    settings_options = [
    "(q) quit",
    "(r) restart",
    "(s) settings",
    "(w) waybar toggle",
    "(h) help",
    "(d) docs"
    ]
    while True: 
        curses.curs_set(0)
        height, width = stdscr.getmaxyx()
        height -= 1
        width -= 1
        stdscr.erase()
        banner_y = 5
        try:
            if width >= 86 and height >= 13:
                    banner_x = int(width/2) - 43
                    for i, line in enumerate(banner_text):
                        stdscr.addstr(banner_y + i, banner_x, line)
                    screen_padding = 0
                    all_option_width = 0
                    padding = 3
                    for option in settings_options: 
                        all_option_width += len(option) + padding
                    all_option_width -= padding

                    screen_padding = (width - all_option_width) // 2
                    current_x = screen_padding
                    for option in settings_options:  
                        if option == settings_options[0] and len(option) + current_x < width: 
                            stdscr.addstr(height, screen_padding, option)
                            current_x += len(option) + padding 
                        if option != settings_options[0] and len(option) + current_x < width:
                            stdscr.addstr(height, current_x, option)
                            current_x += len(option) + padding
                        
            if 86 > width >= 46 and 13 > height >= 11:
                banner_x = int(width/2 - 24)
                for i, line in enumerate(small_banner_text):
                    stdscr.addstr(banner_y + i, banner_x, line)
            if 46 > width >= 30 and height >= 11: 
                banner_x = int(width/2 - 14)
                for i, line in enumerate(error_banner_text):
                    stdscr.addstr(banner_y + i, banner_x, line)
            stdscr.refresh()
            key = stdscr.getch()
            if key == ord("q"):
                break
            #if key == ord("i"):
            #    subprocess.Popen([
            #        "waybar", "-c", 
            #        os.path.expanduser("~/makindotfiles/waybar/this.jsonc"), "-s", 
            #        os.path.expanduser("~/makindotfiles/waybar/that.css")])
            if key == ord("o"):
                subprocess.Popen(["pkill", "waybar"])
            if key == ord("r"):
                subprocess.Popen(["python3", os.path.expanduser("../script/settings.py")])
        except curses.error:
            pass
        stdscr.refresh()
        time.sleep(.01)

curses.wrapper(settings)
