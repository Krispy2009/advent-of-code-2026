
with open('input.txt') as f:
    program = list(f.readline())

print(program)

# program = 'roygbvroygbvroygbv'  

waypoints = 'roygbv'

curr_pos = 0
program_pos = 0


def sorting_algo(x):
    if x == 'r':
        return 0
    else:
        return len(waypoints) - waypoints.index(x)

sort_program = sorted(program, key=sorting_algo)

print("sort_program", sort_program)

program = ''.join(sort_program)

def move(curr_pos, dest):
    current_waypoint = curr_pos % 6
    dest_waypoint = waypoints.index(dest)

    print('We are at ', waypoints[current_waypoint], 'and want to go to', waypoints[dest_waypoint])

    if current_waypoint == dest_waypoint:
        return 6
    
    return (dest_waypoint - current_waypoint) % 6



while program_pos < len(program):

    destination = program[program_pos]

    moved = move(curr_pos, destination)

    print("Have moved: +",moved)
    curr_pos += moved
    program_pos += 1

print("total", curr_pos)
