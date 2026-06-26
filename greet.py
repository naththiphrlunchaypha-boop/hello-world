from datetime import date


def greet(name: str) -> str:
    today = date.today()
    return f"Hello, {name}! Today is {today}."


if __name__ == "__main__":
    name = input("Enter your name: ")
    print(greet(name))
