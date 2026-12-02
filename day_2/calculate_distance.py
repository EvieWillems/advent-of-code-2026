from instructions_raw import instructions_raw


instructions_list = [i for i in instructions_raw]

compare_list = [c for c in 'roygbvroygbv']

def distance_between(loc1,loc2):
    index_1 = compare_list.index(loc1)
    index_2 = compare_list.index(loc2,index_1+1)
    return index_2-index_1

def calculate_distance(instructions):
    loc = 'r'
    distance = 0
    for i in instructions:
        distance += distance_between(loc,i)
        loc = i
    return distance

print(calculate_distance(instructions_list))