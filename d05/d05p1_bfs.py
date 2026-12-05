import re

with open("input.txt") as file:
    text = file.read()

all_buttons = re.findall(r"\[(.*?)\]", text)

def multiply(display, button):
    return display * int(button[1:])

def divide(display, button):
    return display // int(button[1:])

def to_oct(display):
    return int(oct(display)[2:])

def bksp(display):
    return display // 10 if len(str(display)) > 1 else 0

def replace_digit(display, button):
    a, b = button.split('->')
    return int(str(display).replace(a, b))

def append_digits(display, button):
    if display == 0:
        return int(button)
    return int(str(display) + button)

def press_button(display, button):
    if button[0] == '*':
        return multiply(display, button)
    elif button[0] == '/':
        return divide(display, button)
    elif button[0] == 'o':
        return to_oct(display)
    elif button[0] == 'b':
        return bksp(display)
    elif '->' in button:
        return replace_digit(display, button)
    else:
        return append_digits(display, button)

reached = {0}
frontier = {0}
for _ in range(3):
    next_frontier = set()
    for display in frontier:
        for button in all_buttons:
            next_frontier.add(press_button(display, button))
    frontier = next_frontier
    reached |= frontier

print(sum(reached))
