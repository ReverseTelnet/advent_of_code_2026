import re
import ast
import copy
from rich import print



d11_c1_text = 'What location ID does the logistics software report for item number 2026?'
d11_c2_text = 'How many location IDs produce item number 2026?'



d11_c1_url = 'https://adventofcode.com/2026/day/11/input'



d11_input_string = '''
acc = 160663089953198 - acc if acc > 80739620978108
acc = acc + 3328557010888 if acc > -27582340634089
acc = 50729570574116 - acc
acc = acc + -57670811963069 if acc > 25239830001979
acc = -6941241389865 - acc if acc < -3501132317618
acc = 21736571774220 - acc if acc > 10825587271963
acc = acc + 9432953661 if acc > 5931389922951
acc = 7492702218442 - acc
acc = acc + -7091466155050 if acc > 3745267233708
acc = acc + -133239930531 if acc < -2299298759626
acc = acc + -341
acc = 267996131998 - acc if acc > 118514615630
acc = acc + -99541078935 if acc < -2140989923900
acc = acc + -341
acc = acc + -44562146131 if acc < -2838050010031
acc = -3496287587815 - acc
acc = acc + -42800438605 if acc < -3031107676969
acc = -3539088027281 - acc if acc < -1769494561006
acc = -1637607400095 - acc
acc = acc + 149952346814 if acc > -1659005324251
acc = -1487655052598 - acc
acc = acc + 71662332292 if acc > -938113547636
acc = -1415992719449 - acc
acc = -1415992719367 - acc if acc < -704278572104
acc = acc + 101934401814 if acc > -519549067410
acc = acc + -105953729705 if acc < -211139541456
acc = acc + 623482023114 if acc < -180838179519
acc = 263605929266 - acc
acc = acc + -19897443678 if acc < -11853011751
acc = acc + -859
acc = acc + -322087316340 if acc > 122587806069
acc = -78378832215 - acc if acc < -39410758268
acc = acc + 17467009490 if acc > 115480745464
acc = 99490147309 - acc
acc = acc + -10631344463 if acc < -35708291826
acc = acc + 997
acc = 88858805524 - acc if acc > 44466973229
acc = acc + 46371673501 if acc < -2453418630
acc = 41573480109 - acc
acc = acc + -3538420341 if acc < 37195410204
acc = acc + 585
acc = acc + 4682421015 if acc > 16842735932
acc = 42717481847 - acc
acc = acc + -26912613378 if acc > 21354698024
acc = acc + 398136211 if acc > 2527657598
acc = acc + -436149270 if acc < 8280312123
acc = acc + 2368809156 if acc > -1066722793
acc = 18135664399 - acc if acc > 9133044039
acc = acc + -63
acc = 2921675130 - acc if acc > 1425042471
acc = -4623222451 - acc
acc = -4623223024 - acc if acc < -2324993327
acc = acc + -113238972 if acc < 44650471
acc = acc + 603
acc = acc + 26259494 if acc > -2376586769
acc = acc + -82967699 if acc < -1789055287
acc = acc + 1934041067 if acc < -545887117
acc = 855057738 - acc
acc = acc + 328
acc = acc + 92237388 if acc > 33925739
acc = acc + -909
acc = acc + 165493577 if acc > -270662133
acc = 1112786617 - acc if acc > 556393308
acc = acc + -322
acc = 27177769 - acc if acc < 13588885
acc = acc + 19893962 if acc > 72786111
acc = acc + 859
acc = 589878169 - acc
acc = acc + -279673876 if acc > 295917422
acc = acc + -950
acc = 310203778 - acc
acc = acc + -907
acc = acc + -140785905 if acc > 154814636
acc = acc + 3240779 if acc > 67826035
acc = acc + -13361746 if acc < 88223021
acc = acc + 3480550 if acc > 48085385
acc = acc + -765
acc = 162774879 - acc if acc > 81387439
acc = acc + -40464610 if acc > 40884021
acc = acc + 2242436 if acc > 226760
acc = 44401491 - acc
acc = acc + -608954 if acc < 33830398
acc = acc + -21205611 if acc > 21947389
acc = acc + 1474610 if acc > 6076381
acc = acc + -2308064 if acc < 11431928
acc = 21753515 - acc if acc > 10876757
acc = acc + -6266020 if acc > 4586894
acc = 2929945 - acc if acc > 1464972
acc = acc + 848
acc = -213819 - acc
acc = acc + 146190 if acc > 455058
acc = acc + 1641499 if acc < -34839
acc = acc + -311
acc = 1573553 - acc if acc > 786776
acc = 747432 - acc
acc = 746539 - acc if acc > 373269
acc = acc + 3489 if acc > 79250
acc = acc + -312
acc = 337281 - acc
acc = acc + 19501 if acc > 15626
acc = 356412 - acc
acc = acc + -216935 if acc > 177159
acc = acc + 7838 if acc > 89565
acc = acc + -311
acc = acc + 2704 if acc > 149854
acc = acc + -21388 if acc < 119307
acc = 126936 - acc
acc = acc + -124447 if acc > 63460
acc = acc + -62724 if acc > 969
acc = acc + -5098 if acc < -61937
acc = -61549 - acc
acc = acc + 52 if acc > -5657
acc = -60543 - acc if acc < -30271
acc = -27075 - acc
acc = acc + -772
acc = -27027 - acc
acc = acc + 177
acc = -25738 - acc
acc = acc + 16384 if acc < -12847
acc = acc + 890
acc = acc + 8192 if acc < -3765
acc = 1294 - acc
acc = acc + 51
acc = 1880 - acc
acc = acc + -130
acc = 2428 - acc
acc = 3385 - acc if acc > 1692
acc = acc + 230
acc = 336 - acc
acc = acc + -315
acc = 293 - acc if acc < 147
acc = 2341 - acc if acc > 1170
acc = 1092 - acc
acc = acc + 499
acc = acc + -512 if acc > 932
acc = 1353 - acc if acc < 677
acc = 1303 - acc
acc = acc + 324
acc = acc + -128 if acc > 822
acc = 797 - acc
acc = acc + -64 if acc > 38
acc = acc + -32 if acc > 6
acc = acc + 986
acc = 1632 - acc
acc = acc + 360
acc = 2015 - acc
acc = acc + 499
acc = acc + 16 if acc < 1499
acc = 3681 - acc
acc = 4349 - acc if acc > 2174
acc = acc + 561
acc = 5341 - acc
acc = acc + 4 if acc < 2610
acc = acc + -2 if acc > 2611
acc = acc + -627
acc = 3657 - acc
acc = acc + -1 if acc > 1673
acc = acc + -449
acc = 3250 - acc
'''



##############################################################################
#                                                                            #
#                                Challenge 1                                 #
#                                                                            #
##############################################################################



# Human Code



def PRINT_NEWLINES(number: int):
    for _ in range(number):
        print()



def sanitize_and_normalize_text_data(a_string):
    input_split = a_string.split('\n')                          # Splits File on Carriage Return | Returns a List
    input_stripped = [item.strip() for item in input_split]     # Strips Strings in a List | Returns a List
    input_cleaned = list(filter(None, input_stripped))          # Filters Out Blank Links (Empty Strings) | Returns a List
    return input_cleaned



def save_string_to_text_file(filename, a_variable, write_mode='w', opener=None):
    with open(filename, write_mode, encoding='utf-8', opener=opener) as f:
        f.write(f'{a_variable}')



four_spaces = '    '



def normalize_if_statements():
    deep_copy = copy.deepcopy(input_cleaned)
    for index, item in enumerate(input_cleaned):
        if 'if' in item:
            new_item = f'{item} else acc'
            deep_copy[index] = new_item
    return deep_copy



def build_function_body(deep_copy):
    function_body = ''
    for line in deep_copy:
        if line != deep_copy[-1]:
            spaced_line = f'{four_spaces}{line}\n'
        else:
            spaced_line = f'{four_spaces}{line}'
        function_body += spaced_line
    return function_body



def build_function_text(function_body):
    function_start = 'def calculate_acc(input_acc):'
    second_line = f'{four_spaces}acc = input_acc'
    function_end = f'{four_spaces}return input_acc, acc'
    function = f'{function_start}\n{second_line}\n{function_body}\n{function_end}'
    return function



# https://stackoverflow.com/a/48760395



def create_function_with_ast():
    tree = ast.parse(function)
    namespace = {}
    code = compile(tree, filename='<ast>', mode='exec')
    exec(code, namespace)
    calculate_acc = namespace['calculate_acc']
    return calculate_acc



input_cleaned = sanitize_and_normalize_text_data(d11_input_string)
deep_copy = normalize_if_statements()
function_body = build_function_body(deep_copy)
function = build_function_text(function_body)
calculate_acc = create_function_with_ast()



input_acc, d11_c1_total = calculate_acc(2026)
assert input_acc == 2026
assert d11_c1_total == 11308179



PRINT_NEWLINES(2)
print(f'Logistics Software Report for Item Number `2026`:\n{d11_c1_total}\n\n')



##############################################################################
#                                                                            #
#                                Challenge 2                                 #
#                                                                            #
##############################################################################



# Clearly Claude Haiku 5.5



INF = 10**30



ADD = re.compile(r'^acc \+ (-?\d+)$')
SUB = re.compile(r'^(-?\d+) - acc$')
COND = re.compile(r'^(.+?) if acc (<|>) (-?\d+) else acc$')



def parse_expr(s):
    m = ADD.match(s)
    if m:
        return ('add', int(m.group(1)))
    m = SUB.match(s)
    if m:
        return ('sub', int(m.group(1)))
    raise ValueError(f"Unrecognized expression: {s}")



def parse_line(body):
    m = COND.match(body)
    if m:
        expr, op, k = m.groups()
        return ('cond', parse_expr(expr), op, int(k))
    return ('un_cond', parse_expr(body))



def norm(ranges):
    ranges = sorted((lo, hi) for lo, hi in ranges if lo <= hi)
    out = []
    for lo, hi in ranges:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out



def inter(A, B):
    out = []
    for a0, a1 in A:
        for b0, b1 in B:
            lo, hi = max(a0, b0), min(a1, b1)
            if lo <= hi:
                out.append((lo, hi))
    return norm(out)



def complement(C):
    out, prev = [], -INF
    for lo, hi in C:
        if lo > prev:
            out.append((prev, lo - 1))
        prev = hi + 1
    out.append((prev, INF))
    return norm(out)



def pre_image(T, expr):
    kind, n = expr
    if kind == 'add':            # y = x + n  ->  x = y - n
        return [(lo - n, hi - n) for lo, hi in T]
    else:                        # y = n - x  ->  x = n - y
        return [(n - hi, n - lo) for lo, hi in T]



def solve(ops, target):
    T = [(target, target)]
    for op in reversed(ops):
        if op[0] == 'un_cond':
            T = norm(pre_image(T, op[1]))
        else:
            _, expr, o, k = op
            C = [(-INF, k - 1)] if o == '<' else [(k + 1, INF)]
            T = norm(inter(pre_image(T, expr), C) + inter(T, complement(C)))
    return T



lines = [l.strip() for l in function.split('\n')]



ops = []
for line in lines:
    if line.startswith('acc = ') and line != 'acc = input_acc':
        ops.append(parse_line(line[len('acc = '):]))



result = solve(ops, 2026)



for lo, hi in result:
    assert calculate_acc(lo)[1] == 2026
    assert calculate_acc(hi)[1] == 2026
    assert calculate_acc(lo - 1)[1] != 2026
    assert calculate_acc(hi + 1)[1] != 2026



d11_c2_total = sum(hi - lo + 1 for lo, hi in result)
assert d11_c2_total == 195379483428990



print(f'Number of Location IDs That Produce Item Number `2026`:\n{d11_c2_total}\n\n')


