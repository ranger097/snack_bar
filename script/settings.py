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
    stdscr.erase()
    stdscr.refresh()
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
        top_height = min((height // 2) + 8 ,max(3, height - 7))
        bottom_height = height - top_height
        banner_window = curses.newwin(top_height,width,0,0)
        settings_window = curses.newwin(bottom_height , width, top_height , 0)
        settings_height, settings_width = settings_window.getmaxyx()
        banner_window.erase()
        settings_window.erase()
        banner_y = 5 
        settings_window.box()
        banner_window.box()
        banner_window.addstr(0,5,"Welcome")
        settings_window.addstr(0,5,"Options")
        try:
            if width >= 86 and height >= 13: 
                banner_x = int(width/2) - 43
                for i, line in enumerate(banner_text):
                    banner_window.addstr(banner_y + i, banner_x, line)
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
                        settings_window.addstr(settings_height // 2, screen_padding, option)
                        current_x += len(option) + padding 
                    if option != settings_options[0] and len(option) + current_x < width:
                        settings_window.addstr(settings_height // 2, current_x, option)
                        current_x += len(option) + padding
                        
            if 86 > width >= 46 and 13 > height >= 11:
                banner_x = int(width/2 - 24)
                for i, line in enumerate(small_banner_text):
                    banner_window.addstr(banner_y + i, banner_x, line)
            if 46 > width >= 30 and height >= 11: 
                banner_x = int(width/2 - 14)
                for i, line in enumerate(error_banner_text):
                    banner_window.addstr(banner_y + i, banner_x, line)
            
        except curses.error:
            pass
        banner_window.refresh()
        settings_window.refresh()
        key = settings_window.getch()
        if key == ord("q"):
                break
            #if key == ord("i"):
            #    subprocess.Popen([
            #        "waybar", "-c", 
            #        os.path.expanduser("~/makindotfiles/waybar/this.jsonc"), "-s", 
            #        os.path.expanduser("~/makindotfiles/waybar/that.css")])
        if key == ord("o"):
            subprocess.Popen(["pkill", "waybar"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        if key == ord("r"):
            subprocess.Popen(["python3", os.path.expanduser("../script/settings.py")],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        time.sleep(.01)

curses.wrapper(settings)
