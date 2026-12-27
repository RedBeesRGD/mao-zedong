import sys

from enum import Enum


class Colors(str, Enum):
    RED = "\033[31m"
    BLUE = "\033[34m"
    END = "\033[0m"


def _print_colored(color, *args, **kwargs):
    kwargs["end"] = ""
    print(color.value, end="")
    print(*args, **kwargs)
    print(Colors.END.value, end="")
    print()


def print_red(*args, **kwargs):
    _print_colored(Colors.RED, *args, **kwargs)


def print_blue(*args, **kwargs):
    _print_colored(Colors.BLUE, *args, **kwargs)


def error(*args, **kwargs):
    print_red(*args, **kwargs)
    sys.exit(1)

