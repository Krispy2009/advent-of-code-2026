with open('input.txt') as f:
    program = f.readline()

print(program)

# program = 'obbvb' 
# program = 'roygbv'
# program = 'vbgyor'
# program = 'vvvvvv'

waypoints = 'roygbv' * (len(program)*6)

curr_pos = 0
program_pos = 0


def move(curr_pos, dest):
    current_waypoint = curr_pos % 6
    dest_waypoint = waypoints.index(dest)

    print('We are at ', waypoints[current_waypoint], 'and want to go to', waypoints[dest_waypoint])

    if current_waypoint == dest_waypoint:
        return 6
    
    return (dest_waypoint - current_waypoint) % 6



while program_pos < len(program):
    print("curr_pos", curr_pos, waypoints[curr_pos % 6], "program_pos", program_pos, "program", program[program_pos])

    destination = program[program_pos]

    moved = move(curr_pos, destination)

    print("Have moved: +",moved)
    curr_pos += moved
    program_pos += 1

print("total", curr_pos)
