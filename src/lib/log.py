class colors:
    RED = "\033[32m"
    BLUE = "\033[34m"
    END = "\033[0m"


def print_red(*args, **kwargs):
    print(f"{colors.RED}", end="")
    print(*args, **kwargs, end="")
    print(f"{colors.END}")


def print_blue(*args, **kwargs):
    print(f"{colors.BLUE}", end="")
    print(*args, **kwargs, end="")
    print(f"{colors.END}")
