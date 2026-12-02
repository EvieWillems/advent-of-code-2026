from calculate_distance import distance_between, calculate_distance, instructions_list

def rank_distances(loc):
    return sorted([c for c in 'roygbv' if c != loc],key=lambda l: distance_between(loc,l),reverse=True)


def convert_to_max_distance(instructions):

    loc = 'r'
    instructions_out = []
    instructions_staged = [*instructions]
    omit_list = [i for i in 'roygbv' if not i in set(instructions)]

    for x in range(6):

        distances = [d for d in rank_distances(loc) if not d in omit_list]

        for i in instructions_staged:
            if i == loc: instructions_out.append(i)

        instructions_staged = [i for i in instructions_staged if not i == loc]

        omit_list.append(loc)
        if len(distances) > 0: loc = distances[0]

        

    return instructions_out

converted = convert_to_max_distance(instructions_list)
print(converted)

print(calculate_distance(converted))