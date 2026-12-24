# Source - https://stackoverflow.com/a/287944
# Posted by joeld, modified by community. See post 'Timeline' for change history

class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def error(msg: str) -> None:
    print(f"{bcolors.FAIL}{msg}{bcolors.ENDC}")

def warning(msg: str) -> None:
    print(f"{bcolors.WARNING}{msg}{bcolors.ENDC}")

def notice(msg: str) -> None:
    print(f"{bcolors.BOLD}{msg}{bcolors.ENDC}")

def success(msg: str) -> None:
    print(f"{bcolors.OKGREEN}{msg}{bcolors.ENDC}")

def info(msg: str) -> None:
    print(f"{bcolors.OKBLUE}{msg}{bcolors.ENDC}")

def header(msg: str) -> None:
    print(f"{bcolors.HEADER}{msg}{bcolors.ENDC}")

def underline(msg: str) -> None:
    print(f"{bcolors.UNDERLINE}{msg}{bcolors.ENDC}")

# error('My error message')
# warning ('My warning message')
# notice('My notice message')
# success('My success message')
# info('My awesome message')
# header('My awesome message')
# underline('My awesome message')