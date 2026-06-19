import struct
import sys

data = open(sys.argv[1], 'rb').read()
ops = 'LA LV LC LI INT DCT J FJ HL ST CALL EP EF RC RI WRC WRI WLN AD SB ML DV NEG CV EQ NE GT LT GE LE BP'.split()
n = len(data) // 12
for i in range(n):
    op, p, q = struct.unpack_from('iii', data, i * 12)
    print(f'{i}:  {ops[op]} {p},{q}')
