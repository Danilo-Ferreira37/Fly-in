import os
from typing import Tuple


COLORS = {
    "reset": "\033[0m",

    # Cores padrão
    "black": "\033[30m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",

    # Cores brilhantes
    "bright_black": "\033[90m",
    "bright_red": "\033[91m",
    "bright_green": "\033[92m",
    "bright_yellow": "\033[93m",
    "bright_blue": "\033[94m",
    "bright_magenta": "\033[95m",
    "bright_cyan": "\033[96m",
    "bright_white": "\033[97m",
}


def choose_map() -> Tuple[str, str]:
    """
    Displays an interactive terminal menu for selecting a map and theme.

    The user can choose predefined maps by difficulty (easy, medium, hard),
    load the challenger map, provide a custom configuration file, or switch
    between available visual themes. The function loops until a valid option
    is selected or the user chooses to exit.

    Returns:
        A tuple containing:
            - The path to the selected map file.
            - The chosen visualization theme.
    """

    maps = {
        "easy": {
            "1": "01_linear_path.txt",
            "2": "02_simple_fork.txt",
            "3": "03_basic_capacity.txt",
        },
        "medium": {
            "1": "01_dead_end_trap.txt",
            "2": "02_circular_loop.txt",
            "3": "03_priority_puzzle.txt",
        },
        "hard": {
            "1": "01_maze_nightmare.txt",
            "2": "02_capacity_hell.txt",
            "3": "03_ultimate_challenge.txt",
        },
    }
    theme = f"{COLORS['bright_magenta']}Space Travel{COLORS['reset']}"
    while True:
        print(f"{COLORS['bright_green']}Fly-in")
        print(f"Current Theme: {theme}\n")
        print(
            f"{COLORS['bright_yellow']}1. Easy\n2. Medium\n3. Hard\n4. Challenger\n"
            "5. Customized\n6. Change Theme\n7. Quit"
        )
        option = input(f"\n{COLORS['bright_red']}Choose the map difficulty: {COLORS['reset']}")
        if option not in {"1", "2", "3", "4", "5", "6", "7"}:
            os.system("clear")
            print(f"{COLORS['red']}Error: Choose a number from 1 to 7.{COLORS['reset']}")
            continue

        elif option == "1":
            os.system("clear")
            print(f'{COLORS["bright_green"]}{maps["easy"].get("1")}')
            print(maps["easy"].get("2"))
            print(maps["easy"].get("3"))
            print(f"\n{COLORS['bright_yellow']}Press any keyboard key to quit.")
            mp = input(f"Choose a map: {COLORS['reset']}")
            if mp not in {"01", "02", "03", "1", "2", "3"}:
                os.system("clear")
                continue
            os.system("clear")
            output = f'maps/easy/{maps["easy"].get(mp.replace("0", ""))}'
            print(f"{COLORS['bright_green']}Current Map: ", maps["easy"].get(mp.replace("0", ""), "")
                  .replace(".txt", "").replace("_", " "), f"{COLORS['reset']}\n")
            return output, theme

        elif option == "2":
            os.system("clear")
            print(f'{COLORS["bright_blue"]}{maps["medium"].get("1")}')
            print(maps["medium"].get("2"))
            print(maps["medium"].get("3"))
            print(f"\n{COLORS['bright_yellow']}Press any keyboard key to quit.")
            mp = input(f"Choose a map: {COLORS['reset']}")
            if mp not in {"01", "02", "03", "1", "2", "3"}:
                os.system("clear")
                continue
            os.system("clear")
            print(f"{COLORS['bright_green']}Current Map: ", maps["medium"].get(mp.replace("0", ""), "")
                  .replace(".txt", "").replace("_", " "), f"{COLORS['reset']}\n")
            output = f'maps/medium/{maps["medium"].get(mp.replace("0", ""))}'
            return output, theme
        elif option == "3":
            os.system("clear")
            print(f'{COLORS["red"]}{maps["hard"].get("1")}')
            print(maps["hard"].get("2"))
            print(maps["hard"].get("3"))
            print(f"\n{COLORS['bright_yellow']}Press any keyboard key to quit.")
            mp = input(f"Choose a map: {COLORS['reset']}")
            if mp not in {"01", "02", "03", "1", "2", "3"}:
                os.system("clear")
                continue
            os.system("clear")
            output = f'maps/hard/{maps["hard"].get(mp.replace("0", ""))}'
            print(f"{COLORS['bright_green']}Current Map: ", maps["hard"].get(mp.replace("0", ""), "")
                  .replace(".txt", "").replace("_", " "), f"{COLORS['reset']}\n")
            return output, theme

        elif option == "4":
            os.system("clear")
            print(f"{COLORS['bright_green']}Current Map: The Impossible Dream{COLORS['reset']}\n")
            return "maps/challenger/01_the_impossible_dream.txt", theme

        elif option == "5":
            os.system("clear")
            msg = f"{COLORS['bright_green']}Enter your customized map (Ex:. config.txt)"
            mp = input(f"{msg} or 'q' to return:\n")
            if mp == "q":
                os.system("clear")
                continue
            os.system("clear")
            print("Customized Map\n")
            return mp, theme

        elif option == "6":
            os.system("clear")
            if theme == f"{COLORS['bright_cyan']}Flying in the Sky{COLORS['reset']}":
                theme = f"{COLORS['bright_magenta']}Space Travel{COLORS['reset']}"
                continue
            theme = f"{COLORS['bright_cyan']}Flying in the Sky{COLORS['reset']}"

        elif option == "7":
            os.system("clear")
            print(f"{COLORS['red']}Exit the program!!")
            exit(0)
