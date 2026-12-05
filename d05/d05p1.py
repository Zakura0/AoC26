import re
from itertools import product

with open("input.txt") as file:
    text = file.read()


# s = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''

all_buttons = re.findall(r"\[(.*?)\]", text)

possible_combinations = []
for button_count in range(4):
    for combination in product(all_buttons, repeat=button_count):
        possible_combinations.append(combination)

def press_buttons(buttons):
    display = 0
    for button in buttons:
        if button[0] == '*':
            display *= int(button[1:]) 
        elif button [0] == '/':
            display = display // int(button[1:])
        elif button [0] == 'o':
            display = int(oct(display)[2:])
        elif button [0] == 'b':
            display = display // 10 if len(str(display)) > 1 else 0
        else:
            if '->' in button:
                a, b = button.split('->')
                display = int(str(display).replace(a, b))
            else:
                if display == 0:
                    display = int(button)
                else:
                    display = int(str(display) + button)
    return display
                    
seen = set()
for combination in possible_combinations:
    display = press_buttons(combination)
    if display not in seen:
        seen.add(display)

print(sum(seen))
    
        
