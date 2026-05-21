import os
import math
from datetime import datetime
import time

# ═══════════════════════════════════════════════════════════════
#                    Modern Color Palette
# ═══════════════════════════════════════════════════════════════

class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Dark Modern + Neon Theme
    BG = '\033[48;2;15;23;42m'
    ACCENT = '\033[38;2;0;255;200m'   # Cyan
    PURPLE = '\033[38;2;180;80;255m'
    PINK = '\033[38;2;255;100;200m'
    GREEN = '\033[38;2;0;255;180m'
    YELLOW = '\033[38;2;255;220;100m'
    RED = '\033[38;2;255;80;100m'
    WHITE = '\033[97m'
    GRAY = '\033[38;2;160;170;190m'


def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    banner = f"""
{Colors.BG}{Colors.PURPLE}{Colors.BOLD}
    ╭────────────────────────────────────────────────────────────╮
    │                                                            │
    │              ⭐  SUPER CALCULATOR  ⭐                       │
    │           Modern Terminal Experience                       │
    │                                                            │
    ╰────────────────────────────────────────────────────────────╯
{Colors.RESET}
"""
    print(banner)


def print_menu():
    menu = f"""
{Colors.ACCENT}{Colors.BOLD}╔══════════════════════════════════════════════════════════════╗
║                        MAIN MENU                             ║
╠══════════════════════════════════════════════════════════════╣
║  {Colors.YELLOW}1{Colors.ACCENT}   🔢  Simple Calculator                              ║
║  {Colors.YELLOW}2{Colors.ACCENT}   📐  Scientific Calculator                           ║
║  {Colors.YELLOW}3{Colors.ACCENT}   ₿   Crypto Calculator                               ║
║  {Colors.YELLOW}4{Colors.ACCENT}   📅  Date Converter (Shamsi ↔ Miladi)               ║
║  {Colors.YELLOW}5{Colors.ACCENT}   🎮  Guess the Number                                ║
║  {Colors.YELLOW}6{Colors.ACCENT}   📊  Daily Stats                                     ║
║  {Colors.RED}0{Colors.ACCENT}   🚪  Exit                                             ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(menu)


def loading_animation(text="Processing"):
    print(f"\n{Colors.YELLOW}", end="")
    for _ in range(4):
        print(f"\r{text}{'.' * ((_ % 3) + 1)}   ", end="", flush=True)
        time.sleep(0.22)
    print(f"\r{Colors.GREEN}✓ Done!{Colors.RESET}                          ")


def print_result(title, result, expression=""):
    print(f"""
{Colors.BG}{Colors.GREEN}{Colors.BOLD}
    ╭────────────────────────────────────────────────────────────╮
    │  {title:^58} │
    ├────────────────────────────────────────────────────────────┤
    │  {expression:<56} │
    │  {Colors.BOLD}{str(result):^56}{Colors.RESET}{Colors.GREEN} │
    ╰────────────────────────────────────────────────────────────╯
{Colors.RESET}""")


def get_number(prompt):
    while True:
        try:
            value = input(f"{Colors.ACCENT}{prompt}{Colors.RESET}")
            if value.lower() in ['back', 'b']:
                return None
            return float(value)
        except ValueError:
            print(f"{Colors.RED}🚫 Please enter a valid number!{Colors.RESET}")


def get_int(prompt):
    while True:
        try:
            value = input(f"{Colors.ACCENT}{prompt}{Colors.RESET}")
            if value.lower() in ['back', 'b']:
                return None
            return int(value)
        except ValueError:
            print(f"{Colors.RED}🚫 Please enter a valid integer!{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Date Converter Functions
# ═══════════════════════════════════════════════════════════════

def gregorian_to_jalali(gy, gm, gd):
    g_d_m = [0,31,59,90,120,151,181,212,243,273,304,334]
    if gy > 1600:
        jy = 979
        gy -= 1600
    else:
        jy = 0
        gy -= 621
    gy2 = gy + 1 if gm > 2 else gy
    days = 365*gy + (gy2+3)//4 - (gy2+99)//100 + (gy2+399)//400 -80 + gd + g_d_m[gm-1]
    jy += 33*(days//12053)
    days %= 12053
    jy += 4*(days//1461)
    days %= 1461
    if days > 365:
        jy += (days-1)//365
        days = (days-1)%365
    if days < 186:
        jm = 1 + days//31
        jd = 1 + days%31
    else:
        jm = 7 + (days-186)//30
        jd = 1 + (days-186)%30
    return jy, jm, jd


def jalali_to_gregorian(jy, jm, jd):
    if jy > 979:
        gy = 1600
        jy -= 979
    else:
        gy = 621
    days = 365*jy + (jy//33)*8 + ((jy%33)+3)//4 + 78 + jd
    if jm < 7:
        days += (jm-1)*31
    else:
        days += ((jm-7)*30) + 186
    gy += 400*(days//146097)
    days %= 146097
    leap = True
    if days >= 36525:
        days -= 1
        gy += 100*(days//36524)
        days %= 36524
        if days >= 365:
            days += 1
        else:
            leap = False
    gy += 4*(days//1461)
    days %= 1461
    if days >= 366:
        leap = False
        days -= 1
        gy += days//365
        days %= 365
    gd = days + 1
    months = [31, 29 if leap else 28, 31,30,31,30,31,31,30,31,30,31]
    gm = 0
    while gm < 12 and gd > months[gm]:
        gd -= months[gm]
        gm += 1
    return gy, gm + 1, gd


# ═══════════════════════════════════════════════════════════════
#                    Simple Calculator
# ═══════════════════════════════════════════════════════════════

def simple_calculator():
    clear_console()
    print(f"{Colors.BG}{Colors.ACCENT}{Colors.BOLD}                  🔢 SIMPLE CALCULATOR{Colors.RESET}\n")
    
    print(f"{Colors.YELLOW}Operations: + - * / ^ %  or  sqrt{Colors.RESET}\n")
    print(f"{Colors.GRAY}Type 'back' to return{Colors.RESET}\n")

    num1 = get_number("First number: ")
    if num1 is None: return

    op = input(f"{Colors.ACCENT}Operation: {Colors.RESET}").strip()
    if op.lower() in ['back', 'b']: return

    if op == 'sqrt':
        result = math.sqrt(num1) if num1 >= 0 else "Error: Negative number"
        print_result("Square Root Result", result, f"√{num1}")
    else:
        num2 = get_number("Second number: ")
        if num2 is None: return

        if op == '+': result = num1 + num2
        elif op == '-': result = num1 - num2
        elif op == '*': result = num1 * num2
        elif op == '/': result = num1 / num2 if num2 != 0 else "Division by zero!"
        elif op == '^': result = num1 ** num2
        elif op == '%': result = num1 * num2 / 100
        else:
            print(f"{Colors.RED}Invalid operation!{Colors.RESET}")
            input()
            return

        print_result("Result", result, f"{num1} {op} {num2}")

    input(f"\n{Colors.GRAY}Press Enter to continue...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Scientific Calculator
# ═══════════════════════════════════════════════════════════════

def scientific_calculator():
    clear_console()
    print(f"{Colors.BG}{Colors.ACCENT}{Colors.BOLD}               📐 SCIENTIFIC CALCULATOR{Colors.RESET}\n")

    print(f"{Colors.YELLOW}Functions: sin, cos, tan, log, ln, sqrt, abs, fact{Colors.RESET}\n")
    print(f"{Colors.GRAY}Type 'back' to return{Colors.RESET}\n")

    choice = input(f"{Colors.ACCENT}Choose function: {Colors.RESET}").lower()
    if choice in ['back', 'b']: return

    num = get_number("Enter number: ")
    if num is None: return

    try:
        if choice == 'sin': result = math.sin(num)
        elif choice == 'cos': result = math.cos(num)
        elif choice == 'tan': result = math.tan(num)
        elif choice == 'log': result = math.log10(num)
        elif choice == 'ln': result = math.log(num)
        elif choice == 'sqrt': result = math.sqrt(num) if num >= 0 else "Error"
        elif choice == 'abs': result = abs(num)
        elif choice == 'fact': result = math.factorial(int(num))
        else:
            print(f"{Colors.RED}Invalid function!{Colors.RESET}")
            input()
            return

        print_result(f"{choice.upper()} Result", result, f"{choice}({num})")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.RESET}")

    input(f"\n{Colors.GRAY}Press Enter to continue...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Date Converter
# ═══════════════════════════════════════════════════════════════

def date_converter():
    clear_console()
    print(f"{Colors.BG}{Colors.PURPLE}{Colors.BOLD}             📅 DATE CONVERTER{Colors.RESET}\n")

    print(f"{Colors.ACCENT}1{Colors.RESET}  Miladi  →  Shamsi")
    print(f"{Colors.ACCENT}2{Colors.RESET}  Shamsi  →  Miladi")
    print(f"{Colors.ACCENT}3{Colors.RESET}  Today's Date\n")

    choice = input(f"{Colors.ACCENT}Your choice: {Colors.RESET}")

    shamsi_months = ["", "Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"]
    gregorian_months = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

    if choice == '1':
        y = get_int("Gregorian Year: ")
        if y is None: return
        m = get_int("Month (1-12): ")
        if m is None: return
        d = get_int("Day: ")
        if d is None: return

        jy, jm, jd = gregorian_to_jalali(y, m, d)
        print_result("Miladi to Shamsi", f"{jy}/{jm:02d}/{jd:02d}", f"{y}/{m:02d}/{d:02d}")

    elif choice == '2':
        y = get_int("Shamsi Year: ")
        if y is None: return
        m = get_int("Month (1-12): ")
        if m is None: return
        d = get_int("Day: ")
        if d is None: return

        gy, gm, gd = jalali_to_gregorian(y, m, d)
        print_result("Shamsi to Miladi", f"{gy}/{gm:02d}/{gd:02d}", f"{y}/{m:02d}/{d:02d}")

    elif choice == '3':
        today = datetime.now()
        jy, jm, jd = gregorian_to_jalali(today.year, today.month, today.day)
        print(f"""
{Colors.BG}{Colors.GREEN}
    ╭────────────────────────────────────────────────────────────╮
    │                    TODAY'S DATE                            │
    ├────────────────────────────────────────────────────────────┤
    │  Gregorian : {today.strftime('%Y-%m-%d')}                                      │
    │  Shamsi    : {jy}/{jm:02d}/{jd:02d}                                      │
    │  Time      : {today.strftime('%H:%M:%S')}                                      │
    ╰────────────────────────────────────────────────────────────╯
{Colors.RESET}""")

    else:
        print(f"{Colors.RED}Invalid choice!{Colors.RESET}")

    input(f"\n{Colors.GRAY}Press Enter to continue...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Guess the Number Game
# ═══════════════════════════════════════════════════════════════

def number_guessing_game():
    clear_console()
    print(f"{Colors.BG}{Colors.PINK}{Colors.BOLD}            🎮 GUESS THE NUMBER GAME{Colors.RESET}\n")
    print("I'm thinking of a number between 1 and 100...\n")

    low, high = 1, 100
    attempts = 0
    while True:
        guess = (low + high) // 2
        attempts += 1
        print(f"{Colors.ACCENT}My guess: {Colors.BOLD}{guess}{Colors.RESET}")
        ans = input(f"{Colors.YELLOW}(h)igher / (l)ower / (c)orrect: {Colors.RESET}").lower()
        if ans == 'c':
            print(f"{Colors.GREEN}🎉 Correct! It was {guess} in {attempts} attempts!{Colors.RESET}")
            break
        elif ans == 'h':
            low = guess + 1
        elif ans == 'l':
            high = guess - 1
        if low > high:
            print(f"{Colors.RED}You cheated!{Colors.RESET}")
            break
    input(f"\n{Colors.GRAY}Press Enter...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Daily Stats
# ═══════════════════════════════════════════════════════════════

def daily_stats():
    clear_console()
    now = datetime.now()
    jy, jm, jd = gregorian_to_jalali(now.year, now.month, now.day)
    
    print(f"{Colors.BG}{Colors.PURPLE}{Colors.BOLD}                  📊 DAILY STATS{Colors.RESET}\n")
    print(f"""
{Colors.ACCENT}Date       :{Colors.RESET} {now.strftime('%Y-%m-%d')}   |   Shamsi: {jy}/{jm:02d}/{jd:02d}
{Colors.ACCENT}Day of Year:{Colors.RESET} {now.timetuple().tm_yday}
{Colors.ACCENT}Time       :{Colors.RESET} {now.strftime('%H:%M:%S')}
    """)
    input(f"\n{Colors.GRAY}Press Enter to continue...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Crypto Calculator
# ═══════════════════════════════════════════════════════════════

def crypto_calculator():
    clear_console()
    print(f"{Colors.BG}{Colors.YELLOW}{Colors.BOLD}              ₿ CRYPTO CALCULATOR{Colors.RESET}\n")
    
    rates = {'BTC': 65000, 'ETH': 3500, 'SOL': 150, 'XRP': 0.55}
    symbol = input(f"{Colors.ACCENT}Enter crypto (BTC/ETH/SOL/XRP): {Colors.RESET}").upper()
    
    if symbol in rates:
        amount = get_number("Amount: ")
        if amount:
            total = amount * rates[symbol]
            print_result(f"{symbol} Value", f"${total:,.2f}", f"{amount} {symbol}")
    else:
        print(f"{Colors.RED}Crypto not found!{Colors.RESET}")
    
    input(f"\n{Colors.GRAY}Press Enter...{Colors.RESET}")


# ═══════════════════════════════════════════════════════════════
#                    Main Function
# ═══════════════════════════════════════════════════════════════

def main():
    while True:
        clear_console()
        print_banner()
        print_menu()

        choice = input(f"{Colors.ACCENT}Enter your choice → {Colors.RESET}")

        if choice == '1':
            simple_calculator()
        elif choice == '2':
            scientific_calculator()
        elif choice == '3':
            crypto_calculator()
        elif choice == '4':
            date_converter()
        elif choice == '5':
            number_guessing_game()
        elif choice == '6':
            daily_stats()
        elif choice == '0':
            clear_console()
            print(f"""
{Colors.BG}{Colors.PINK}{Colors.BOLD}
    ╭────────────────────────────────────────────────────────────╮
    │                                                            │
    │          Thank you for using Super Calculator! 💖         │
    │                 Made with ❤️ by Kourosh                    │
    │                                                            │
    ╰────────────────────────────────────────────────────────────╯
{Colors.RESET}""")
            break
        else:
            print(f"{Colors.RED}Invalid choice! Try again.{Colors.RESET}")
            time.sleep(1.2)


if __name__ == "__main__":
    main()