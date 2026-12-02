from instructions_raw import instructions_raw


instructions_list = [i for i in instructions_raw]

def calculate_distance(instructions):
    compare_list = [c for c in 'roygbvroygbv']
    loc = 'r'
    distance = 0
    for i in instructions:
        index_1 = compare_list.index(loc)
        index_2 = compare_list.index(i,index_1+1)
        distance += index_2-index_1
        loc = i
    return distance



print(calculate_distance(instructions_list))