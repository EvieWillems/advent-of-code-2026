from forest_raw import forest


test_forest = '''#..#..#
.......
.......
#..#..#
.......
.......
#..#..#'''

test_forest_array = [[point for point in row] for row in test_forest.split('\n')]

forest_array_full = [[point for point in row] for row in forest.split('\n')]


class Vector:
    def __init__(self,coords_1,coords_2):
        self.coords_1 = coords_1
        self.coords_2 = coords_2

    def complete_square(self):
        x1 = self.coords_1[0]
        x2 = self.coords_2[0]
        y1 = self.coords_1[1]
        y2 = self.coords_2[1]
        return [[x1-(y2-y1),y1+(x2-x1)],
                [x2-(y2-y1),y2+(x2-x1)]]


def find_vectors(forest_array,x,y):
    vectors_out = []
    for search_x in range(1,len(forest_array)-x):
        for search_y in range(len(forest_array[0])-y):
            if forest_array[x+search_x][y+search_y] == '#':
                vectors_out.append(Vector([x,y],[x+search_x,y+search_y]))
    return vectors_out


def check_candidate_square(forest_array,vector):
    for coords in vector.complete_square():
        if coords[0] >= len(forest_array) or coords[1] >= len(forest_array[0]):
            return False
        elif coords[0] < 0 or coords[1] < 0:
            return False
        elif forest_array[coords[0]][coords[1]] != '#':
            return False
    return True
    

def count_squares_with_vectors(forest_array):

    for row in forest_array:
        print(''.join(row))

    square_count = 0
    for row in range(len(forest_array)):
        for column in range(len(forest_array[0])):
            if forest_array[row][column] == '#':
                vectors = find_vectors(forest_array,row,column)
                for v in vectors:
                    if check_candidate_square(forest_array,v): square_count += 1
    return square_count

print(count_squares_with_vectors(forest_array_full))