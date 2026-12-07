s = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''

with open ("input.txt") as file:
    lines = [l for l in file.read().strip().splitlines()]

#lines = [l for l in s.strip().splitlines()]

location_amount = len(lines)

coords = dict()

while True:
    if "SHOVEL" in coords:
        break
    for line in lines:
        if "is at" in line:
            loc = line.split(' ')[0]
            nums = line.split(' ')[-1]
            x, y = map(int, nums.split(","))
            coords[loc] = (x, y)
            lines.remove(line)
        elif "from" in line:
            loc, reference = line.split(' ')[0], line.split(' ')[-1]
            if reference in coords:
                nums = line.split(' ')[2]
                diff_x, diff_y = map(int, nums.split(","))
                ref_x, ref_y = coords[reference]
                x, y = ref_x + diff_x, ref_y + diff_y
                coords[loc] = (x, y)
                lines.remove(line)
        else:
            loc = line.split(' ')[0]
            ref1 = line.split(' ')[-1]
            ref2 = line.split(' ')[-3]
            if ref1 in coords and ref2 in coords:
                ref1_x, ref1_y = coords[ref1]
                ref2_x, ref2_y = coords[ref2]
                dist_x = abs(ref1_x - ref2_x) / 2
                dist_y = abs(ref1_y - ref2_y) / 2
                x = min(ref1_x, ref2_x) + dist_x
                y = min(ref1_y, ref2_y) + dist_y
                coords[loc] = (int(x), int(y))
                lines.remove(line)

res_x, res_y = coords["SHOVEL"]              
print(f"{res_x},{res_y}")