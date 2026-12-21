def travel_distance(program):
    path_dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    distance = path_dict[program[0]]
    
    for i in range(1, len(program)):
        travelled = (path_dict[program[i]] - path_dict[program[i - 1]]) % 6
        if travelled == 0:
            distance += 6
        else:
            distance += travelled    
    return distance

with open("./input/day2_input.txt", "r", encoding="utf-8") as file:
    programs = file.readline().strip()

def longest_distance(program):
    freq_dict = {"r": 1, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
    for i in range(0, len(program)):
        freq_dict[program[i]] += 1

    print(freq_dict)

    new_program = ""
    for char, freq in freq_dict.items():
        new_program += char * freq
    return travel_distance(new_program)

print(longest_distance(programs))