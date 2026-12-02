from numbers_raw import numbers_raw

numbers_list = [int(n) for n in numbers_raw.split('\n') if n != '']

def three_most_popular(data):
    dict_out = {}
    for x in data:
        if str(x) in dict_out.keys():
            dict_out[str(x)] += 1
        else:
            dict_out[str(x)] = 1
    return [int(x) for x in sorted(dict_out.keys(),key=lambda k: dict_out[k],reverse=True)[-3:]]

top_three = three_most_popular(numbers_list)

print(top_three)
print(top_three[0]*top_three[1]*top_three[2])

