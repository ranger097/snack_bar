import curses
import argparse
import json
import sys
import subprocess
from pathlib import Path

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

def settings(stdscr):
    banner_text = banner.strip('\n').splitlines()
    curses.use_default_colors()
    while True:
        stdscr.clear()
        banner_x = 4
        banner_y = 2
        for i, line in enumerate(banner_text):
            stdscr.addstr(banner_y + i, banner_x, line)
        stdscr.addstr(18, 4, "press q to quit")
        stdscr.refresh()
        exit_key = stdscr.getch()
        if exit_key == ord("q"):
            break


curses.wrapper(settings)
