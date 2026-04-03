import ctypes

def ROL64(a, n):
	n = n % 64
	return ((a << n) | (a >> (64 - n))) & 0xFFFFFFFFFFFFFFFF

# Coprocessor instructions 
def rxri(rd, rs1, rs2, rs3, imm):
	inner = rs1.value ^ rs2.value ^ ROL64(rs3.value, 1)
	rd.value = ROL64(inner, imm)

def xor3(rd, rs1, rs2, rs3):
	rd.value = rs1.value ^ rs2.value ^ rs3.value

def xandn(rd, rs1, rs2, rs3):
	rd.value = rs1.value ^ (~rs2.value & rs3.value)

# Helper functions
def xor5(rd, a, b, c, d, e):
	xor3(rd, a, b, c)
	xor3(rd, rd, d, e)

round_constants = [
    0x0000000000000001,
    0x0000000000008082,
    0x800000000000808a,
    0x8000000080008000,
    0x000000000000808b,
    0x0000000080000001,
    0x8000000080008081,
    0x8000000000008009,
    0x000000000000008a,
    0x0000000000000088,
    0x0000000080008009,
    0x000000008000000a,
    0x000000008000808b,
    0x800000000000008b,
    0x8000000000008089,
    0x8000000000008003,
    0x8000000000008002,
    0x8000000000000080,
    0x000000000000800a,
    0x800000008000000a,
    0x8000000080008081,
    0x8000000000008080,
    0x0000000080000001,
    0x8000000080008008,
]


def permute(s):
	s00 = ctypes.c_uint64(s[0])
	s01 = ctypes.c_uint64(s[1])
	s02 = ctypes.c_uint64(s[2])
	s03 = ctypes.c_uint64(s[3])
	s04 = ctypes.c_uint64(s[4])
	s05 = ctypes.c_uint64(s[5])
	s06 = ctypes.c_uint64(s[6])
	s07 = ctypes.c_uint64(s[7])
	s08 = ctypes.c_uint64(s[8])
	s09 = ctypes.c_uint64(s[9])
	s10 = ctypes.c_uint64(s[10])
	s11 = ctypes.c_uint64(s[11])
	s12 = ctypes.c_uint64(s[12])
	s13 = ctypes.c_uint64(s[13])
	s14 = ctypes.c_uint64(s[14])
	s15 = ctypes.c_uint64(s[15])
	s16 = ctypes.c_uint64(s[16])
	s17 = ctypes.c_uint64(s[17])
	s18 = ctypes.c_uint64(s[18])
	s19 = ctypes.c_uint64(s[19])
	s20 = ctypes.c_uint64(s[20])
	s21 = ctypes.c_uint64(s[21])
	s22 = ctypes.c_uint64(s[22])
	s23 = ctypes.c_uint64(s[23])
	s24 = ctypes.c_uint64(s[24])

	C0 = ctypes.c_uint64(0)
	C1 = ctypes.c_uint64(0)
	C2 = ctypes.c_uint64(0)
	C3 = ctypes.c_uint64(0)
	C4 = ctypes.c_uint64(0)
	C5 = ctypes.c_uint64(0)

	for i in range(24):
		xor5(C0, s00, s05, s10, s15, s20)
		xor5(C1, s01, s06, s11, s16, s21)
		xor5(C2, s02, s07, s12, s17, s22)
		xor5(C3, s04, s09, s14, s19, s24)
		xor5(C4, s03, s08, s13, s18, s23)

		C5.value = s05.value

		rxri(s05, s03, C2, C3, 28)
		rxri(s03, s18, C2, C3, 21)
		rxri(s18, s17, C1, C4, 15)
		rxri(s17, s11, C0, C2, 10)
		rxri(s11, s07, C1, C4, 6)
		rxri(s07, s10, C3, C1, 3)
		rxri(s10, s01, C0, C2, 1)
		rxri(s01, s06, C0, C2, 44)
		rxri(s06, s09, C4, C0, 20)
		rxri(s09, s22, C1, C4, 61)
		rxri(s22, s14, C4, C0, 39)
		rxri(s14, s20, C3, C1, 18)
		rxri(s20, s02, C1, C4, 62)
		rxri(s02, s12, C1, C4, 43)
		rxri(s12, s13, C2, C3, 25)
		rxri(s13, s19, C4, C0, 8)
		rxri(s19, s23, C2, C3, 56)
		rxri(s23, s15, C3, C1, 41)
		rxri(s15, s04, C4, C0, 27)
		rxri(s04, s24, C4, C0, 14)
		rxri(s24, s21, C0, C2, 2)
		rxri(s21, s08, C2, C3, 55)
		rxri(s08, s16, C0, C2, 45)
		rxri(s16, C5, C3, C1, 36)
		rxri(s00, s00, C3, C1, 0)

		C0.value = s04.value
		xandn(s04, s04, s00, s01)
		xandn(s01, s01, s02, s03)
		xandn(s03, s03, s04, s00)
		xandn(s00, s00, s01, s02)
		xandn(s02, s02, s03, C0)

		C0.value = s09.value
		xandn(s09, s09, s05, s06)
		xandn(s06, s06, s07, s08)
		xandn(s08, s08, s09, s05)
		xandn(s05, s05, s06, s07)
		xandn(s07, s07, s08, C0)

		C0.value = s14.value
		xandn(s14, s14, s10, s11)
		xandn(s11, s11, s12, s13)
		xandn(s13, s13, s14, s10)
		xandn(s10, s10, s11, s12)
		xandn(s12, s12, s13, C0)		
		C0.value = s19.value

		xandn(s19, s19, s15, s16)
		xandn(s16, s16, s17, s18)
		xandn(s18, s18, s19, s15)
		xandn(s15, s15, s16, s17)
		xandn(s17, s17, s18, C0)		
		C0.value = s24.value

		xandn(s24, s24, s20, s21)
		xandn(s21, s21, s22, s23)
		xandn(s23, s23, s24, s20)
		xandn(s20, s20, s21, s22)
		xandn(s22, s22, s23, C0)

		s00.value = s00.value ^ round_constants[i]

	state = [
		s00.value, s01.value, s02.value, s03.value, s04.value,
		s05.value, s06.value, s07.value, s08.value, s09.value,
		s10.value, s11.value, s12.value, s13.value, s14.value,
		s15.value, s16.value, s17.value, s18.value, s19.value,
		s20.value, s21.value, s22.value, s23.value, s24.value
	]
	return state
