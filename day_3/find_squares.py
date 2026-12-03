from forest_raw import forest


test_forest = '''#.###
.##.#
##.##
.#.#.
.##.#'''

test_forest_array = [[point for point in row] for row in test_forest.split('\n')]

forest_array_full = [[point for point in row] for row in forest.split('\n')]
# Columns and rows are reversed - doesn't matter


def check_corner(forest_array,x,y):
    squares_out = 0
    for search_length in range(1,len(forest_array)-x):
        if forest_array[x+search_length][y] == '#':
            if y+search_length < len(forest_array[0]):
                if forest_array[x][y+search_length] == '#':
                    if forest_array[x+search_length][y+search_length] == '#':
                        squares_out += 1
                        print([x,y],[x+search_length,y],[x,y+search_length],[x+search_length,y+search_length])
    return squares_out



def count_squares(forest_array):

    for row in forest_array:
        print(''.join(row))

    square_count = 0

    for row in range(len(forest_array)):
        for column in range(len(forest_array[0])):
            if forest_array[row][column] == '#':
                square_count += check_corner(forest_array,row,column)

    return square_count


print(count_squares(forest_array_full))