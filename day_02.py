import copy
from rich import print



d2_c1_text = 'Starting at a red waypoint, what distance would the program cause the robot to travel?'
d2_c2_text = 'Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?'



d2_c1_url = 'https://adventofcode.com/2026/day/2/input'



d2_input_string = 'yrogyrrgyorvgoyoogyygvgoyggggyovogogggryygyggyygvygoorgrovvvrgrgggyoryygovogoogggyygooyyrgoyogroryooogggorgrooygvgooooggvoyogvvrooygyggyygyovoyrryogvrgrrvvggrryyoyoyggoooggogyygvgygyggryggoyoyyrgvoyyyyggyvrvggygggrooogrrryrgoryyrrryyvogggogggvgoogroyyyyrgoryooyyyoogvrgroyryoyyoyrryyogooyvyoogrgygggyogyvyogoyrrgyvogyggorvvvgyorogyvrrgrgogyovryggyvvyvygroryvyrygogvgvvgggrygroogoogrgogyrvyvogrvyogrgyrgggyyroorygoorygyoygoorygrvrogrrggrrvryoggrvyovgrooyoogoryryrroryggogyygoovyyggrrggvyggrrrorgrrvgovrgrrgyryyoyvogyyrggvygoroogvgvyvgvvyogoyrrygyygyrogyogggoyvyooryorovyoggovrooovgyyooyryooyygyygoyvyrrogrggyoroorvgogogyrovvooorgyyrrgvggooryyrrrorogroogvoroyovroggogogygrygooggryogvrgggryyvyooooryrgyyrrorrgrogvrgyrogyoryyvogvovogvoooroorrygrvogyorogyooyroyggrogygvgryrororvgygyygyrgyvryrrgryyyyvgrvoyryvggyooyyvvyroyygvgggoryyrrgoyrvovyryggoroygvyrogoyogvvoygrgvvrggovggrgogggogooorggogygvvyrgvgvyrgrgyoggyvgvyooooggooroyooyyvgrovrgyyoyoovrygvogyorrgoggyyyvgyyyvvoyoyrovyyrvygrogooogyyyrrvygogrvgyoooyygvgoygoyrrggroyvgggggygoggro'



##############################################################################
#                                                                            #
#                                Challenge 1                                 #
#                                                                            #
##############################################################################



def PRINT_NEWLINES(number: int):
    for _ in range(number):
        print()



# NOTE: **Not** `ROYGBIV` - No -I 🙄



def get_combinations():
    letter_list = list('roygbv')
    combinations = {}
    for index, letter in enumerate(letter_list):
        slice = ''.join(letter_list[index:])
        leftovers = [item for item in letter_list if item not in slice]
        joined = ''.join([item for item in leftovers])
        conjoined = f'{slice}{joined}'
        combinations[letter] = conjoined
    return combinations



def get_start_distance(text):
    starting_letter = text[0]
    start_combo = combinations['r']
    start_local = {index: item for item, index in enumerate(start_combo)}
    start_distance = start_local[starting_letter]
    if start_distance == 0:
        start_distance = 6
    return start_distance



def get_total_distance(text, debug=False):
    total = get_start_distance(text)
    letter_tuples = list(zip(text, text[1:]))
    if debug:
        print(letter_tuples)
    for element in letter_tuples:
        first, second = element
        combo = combinations[first]
        local = {index: item for item, index in enumerate(combo)}
        distance = local[second]
        if distance == 0:
            distance = 6
        total = total + distance
    return total



# Call Here to Assert Sanity Checks
combinations = get_combinations()
# {'r': 'roygbv', 'o': 'oygbvr', 'y': 'ygbvro', 'g': 'gbvroy', 'b': 'bvroyg', 'v': 'vroygb'}



# Sanity Check - Challenge 1
example_01 = 'roygbv'
# [('r', 'o'), ('o', 'y'), ('y', 'g'), ('g', 'b'), ('b', 'v')]
ex_01_total = get_total_distance(example_01)
assert ex_01_total == 11



example_02 = 'vbgyor'
# [('v', 'b'), ('b', 'g'), ('g', 'y'), ('y', 'o'), ('o', 'r')]
ex_02_total = get_total_distance(example_02)
assert ex_02_total == 30



example_03 = 'vvvvvv'
# [('v', 'v'), ('v', 'v'), ('v', 'v'), ('v', 'v'), ('v', 'v')]
ex_03_total = get_total_distance(example_03)
assert ex_03_total == 35



total_distance = get_total_distance(d2_input_string)



PRINT_NEWLINES(2)
print(f'Robot Moved A Total Distance of:\n{total_distance}\n\n')



##############################################################################
#                                                                            #
#                                Challenge 2                                 #
#                                                                            #
##############################################################################



def get_indexes(letter, input_string):
    index_list = []
    for index, item in enumerate(input_string):
        if item == letter:
            index_list.append(index)
    return index_list



def get_greatest_distance_letter(letter):
    combo = combinations[letter]
    local = {index: item for item, index in enumerate(combo)}
    inverse_local = {item: index for item, index in enumerate(combo)}
    local_keys = list(local.keys())
    greatest_distance = local[local_keys[-1]]
    greatest_letter = inverse_local[greatest_distance]
    return greatest_letter



def populate_letter_run(letter, input_string, run):
    global deep_copy
    index_list = get_indexes(letter, input_string)
    for item in index_list:
            character = deep_copy[item]
            deep_copy[item] = ''
            run = run + character
    return run



def optimize_letter_run_workflow(input_string):
    run = ''
    global deep_copy
    deep_copy = list(copy.deepcopy(input_string))
            #
    run = populate_letter_run('r', input_string, run)
            #
    gl1 = get_greatest_distance_letter('r')
    run = populate_letter_run(gl1, input_string, run)
            #
    gl2 = get_greatest_distance_letter(gl1)
    run = populate_letter_run(gl2, input_string, run)
            #
    gl3 = get_greatest_distance_letter(gl2)
    run = populate_letter_run(gl3, input_string, run)
            #
    gl4 = get_greatest_distance_letter(gl3)
    run = populate_letter_run(gl4, input_string, run)
            #
    gl5 = get_greatest_distance_letter(gl4)
    run = populate_letter_run(gl5, input_string, run)
    return run



# Sanity Check - Challenge 2
example_04 = 'rybryb'
optimized_04 = 'rrbbyy'
run_ex_04 = optimize_letter_run_workflow(example_04)
ex_04_total = get_total_distance(run_ex_04)
assert optimized_04 == optimized_04
assert ex_04_total == 32



example_05 = 'vrvbvg'
optimized_05 = 'rvvvbg'
run_ex_05 = optimize_letter_run_workflow(example_05)
ex_05_total = get_total_distance(run_ex_05)
assert run_ex_05 == optimized_05
assert ex_05_total == 33



example_06 = 'groovyyoyo'
run_ex_06 = optimize_letter_run_workflow(example_06)
ex_06_total = get_total_distance(run_ex_06)
assert ex_06_total == 55



example_07 = 'roygbvroygbvroygbv'
run_ex_07 = optimize_letter_run_workflow(example_07)
ex_07_total = get_total_distance(run_ex_07)
assert ex_07_total == 103



optimized_run = optimize_letter_run_workflow(d2_input_string)
optimized_total_distance = get_total_distance(optimized_run)



print(f'Optimized Robot Distance:\n{optimized_total_distance}\n\n')
PRINT_NEWLINES(1)


