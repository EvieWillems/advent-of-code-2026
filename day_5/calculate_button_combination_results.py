from microwave_buttons_raw import microwave_buttons_raw

# [*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]

buttons_list = [b.strip('[]') for b in microwave_buttons_raw.split(' ')]

test_buttons_list = ['9','*9','/2','1->9','oct','bksp']

print(buttons_list)

def multiply(button_text,input):
    return int(button_text.strip('*'))*input

def replace(button_text,input):
    operands = button_text.split('->')
    return int(str(input).replace(operands[0],operands[1]))

def octify(button_text,input):
    print(input)
    print(oct(input))
    return int(oct(input).replace('o',''))

def backspace(button_text,input):
    if len(str(input)) == 1: return 0
    return int(str(input)[:-1])

def divide(button_text,input):
    return int(input/int(button_text.strip('/')))

def addend(button_text,input):
    return int(str(input)+button_text)

functions_dict = {
    '*':multiply,
    '->':replace,
    'oct':octify,
    'bksp':backspace,
    '/':divide
}

for x in range(10):
    functions_dict[str(x)] = addend

def apply_single_button(total,button):
    for f in functions_dict.keys():
        if f in button:
            function = functions_dict[f]
            print(str(total)+' '+button)
            total = function(button,total)
            print(total)
            return total

def recursively_apply_buttons(r_level,buttons,input):
        layer_results = frozenset([apply_single_button(input,b) for b in buttons])
        if r_level == 1: return layer_results
        return frozenset([r for l in layer_results for r in recursively_apply_buttons(r_level-1,buttons,l)])



results = recursively_apply_buttons(3,buttons_list,0)
print(results)
print(sum(results))