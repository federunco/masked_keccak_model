from masked_coprocessor import *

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

def masked_permute(s):
	copro = MaskedCoprocessor()

	copro.sd(mr0, s[0])
	copro.sd(mr1, s[1])
	copro.sd(mr2, s[2])
	copro.sd(mr3, s[3])
	copro.sd(mr4, s[4])
	copro.sd(mr5, s[5])
	copro.sd(mr6, s[6])
	copro.sd(mr7, s[7])
	copro.sd(mr8, s[8])
	copro.sd(mr9, s[9])
	copro.sd(mr10, s[10])
	copro.sd(mr11, s[11])
	copro.sd(mr12, s[12])
	copro.sd(mr13, s[13])
	copro.sd(mr14, s[14])
	copro.sd(mr15, s[15])
	copro.sd(mr16, s[16])
	copro.sd(mr17, s[17])
	copro.sd(mr18, s[18])
	copro.sd(mr19, s[19])
	copro.sd(mr20, s[20])
	copro.sd(mr21, s[21])
	copro.sd(mr22, s[22])
	copro.sd(mr23, s[23])
	copro.sd(mr24, s[24])

	for i in range(24):
		copro.xor5(mr25, mr0, mr5, mr10, mr15, mr20)
		copro.xor5(mr26, mr1, mr6, mr11, mr16, mr21)
		copro.xor5(mr27, mr2, mr7, mr12, mr17, mr22)
		copro.xor5(mr28, mr4, mr9, mr14, mr19, mr24)
		copro.xor5(mr29, mr3, mr8, mr13, mr18, mr23)

		copro.mv(mr30, mr5)

		copro.xrol1(mr5, mr27, mr28)
		copro.xroli(mr5, mr3, mr5, 28)
		copro.xrol1(mr3, mr27, mr28)
		copro.xroli(mr3, mr18, mr3, 21)
		copro.xrol1(mr18, mr26, mr29)
		copro.xroli(mr18, mr17, mr18, 15)
		copro.xrol1(mr17, mr25, mr27)
		copro.xroli(mr17, mr11, mr17, 10)
		copro.xrol1(mr11, mr26, mr29)
		copro.xroli(mr11, mr7, mr11, 6)
		copro.xrol1(mr7, mr28, mr26)
		copro.xroli(mr7, mr10, mr7, 3)
		copro.xrol1(mr10, mr25, mr27)
		copro.xroli(mr10, mr1, mr10, 1)
		copro.xrol1(mr1, mr25, mr27)
		copro.xroli(mr1, mr6, mr1, 44)
		copro.xrol1(mr6, mr29, mr25)
		copro.xroli(mr6, mr9, mr6, 20)
		copro.xrol1(mr9, mr26, mr29)
		copro.xroli(mr9, mr22, mr9, 61)
		copro.xrol1(mr22, mr29, mr25)
		copro.xroli(mr22, mr14, mr22, 39)
		copro.xrol1(mr14, mr28, mr26)
		copro.xroli(mr14, mr20, mr14, 18)
		copro.xrol1(mr20, mr26, mr29)
		copro.xroli(mr20, mr2, mr20, 62)
		copro.xrol1(mr2, mr26, mr29)
		copro.xroli(mr2, mr12, mr2, 43)
		copro.xrol1(mr12, mr27, mr28)
		copro.xroli(mr12, mr13, mr12, 25)
		copro.xrol1(mr13, mr29, mr25)
		copro.xroli(mr13, mr19, mr13, 8)
		copro.xrol1(mr19, mr27, mr28)
		copro.xroli(mr19, mr23, mr19, 56)
		copro.xrol1(mr23, mr28, mr26)
		copro.xroli(mr23, mr15, mr23, 41)
		copro.xrol1(mr15, mr29, mr25)
		copro.xroli(mr15, mr4, mr15, 27)
		copro.xrol1(mr4, mr29, mr25)
		copro.xroli(mr4, mr24, mr4, 14)
		copro.xrol1(mr24, mr25, mr27)
		copro.xroli(mr24, mr21, mr24, 2)
		copro.xrol1(mr21, mr27, mr28)
		copro.xroli(mr21, mr8, mr21, 55)
		copro.xrol1(mr8, mr25, mr27)
		copro.xroli(mr8, mr16, mr8, 45)
		copro.xrol1(mr16, mr28, mr26)
		copro.xroli(mr16, mr30, mr16, 36)
		copro.xrol1(mr30, mr28, mr26)
		copro.xroli(mr0, mr0, mr30, 0)

		copro.mv(mr25, mr4)
		copro.xandn(mr4, mr4, mr0, mr1)
		copro.xandn(mr1, mr1, mr2, mr3)
		copro.xandn(mr3, mr3, mr4, mr0)
		copro.xandn(mr0, mr0, mr1, mr2)
		copro.xandn(mr2, mr2, mr3, mr25)

		copro.mv(mr25, mr9)
		copro.xandn(mr9, mr9, mr5, mr6)
		copro.xandn(mr6, mr6, mr7, mr8)
		copro.xandn(mr8, mr8, mr9, mr5)
		copro.xandn(mr5, mr5, mr6, mr7)
		copro.xandn(mr7, mr7, mr8, mr25)

		copro.mv(mr25, mr14)
		copro.xandn(mr14, mr14, mr10, mr11)
		copro.xandn(mr11, mr11, mr12, mr13)
		copro.xandn(mr13, mr13, mr14, mr10)
		copro.xandn(mr10, mr10, mr11, mr12)
		copro.xandn(mr12, mr12, mr13, mr25)		

		copro.mv(mr25, mr19)
		copro.xandn(mr19, mr19, mr15, mr16)
		copro.xandn(mr16, mr16, mr17, mr18)
		copro.xandn(mr18, mr18, mr19, mr15)
		copro.xandn(mr15, mr15, mr16, mr17)
		copro.xandn(mr17, mr17, mr18, mr25)		

		copro.mv(mr25, mr24)
		copro.xandn(mr24, mr24, mr20, mr21)
		copro.xandn(mr21, mr21, mr22, mr23)
		copro.xandn(mr23, mr23, mr24, mr20)
		copro.xandn(mr20, mr20, mr21, mr22)
		copro.xandn(mr22, mr22, mr23, mr25)

		copro.xori(mr0, mr0, round_constants[i])

	state = []
	for j in range(25):
		b0_val = copro.mrf_bank0[j]
		b1_val = copro.mrf_bank1[j]
		state.append(b0_val ^ b1_val)
		
	return state
