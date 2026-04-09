class MaskedCoprocessor:
	prng = 0

	def __init__(self):
		self.mrf_bank0 = [0] * 32
		self.mrf_bank1 = [0] * 32
		self.cycle_count = 0

	def _prng_cycle(self):
		self.prng = 0

	def _rol(self, a, n):
		n = n % 64
		return ((a << n) | (a >> (64 - n))) & 0xFFFFFFFFFFFFFFFF
        
	def ld(self, rd, mrs):
		self._prng_cycle()
		rd.value = self.mrf_bank0[mrs] ^ self.mrf_bank1
		self.cycle_count += 3
    
	def sd(self, mrd, rs):
		self._prng_cycle()
		self.mrf_bank0[mrd] = rs ^ self.prng
		self.mrf_bank1[mrd] = self.prng
		self.cycle_count += 2

	def mv (self, mrd, mrs):
		self._prng_cycle()
		self.mrf_bank0[mrd] = self.mrf_bank0[mrs]
		self.mrf_bank1[mrd] = self.mrf_bank1[mrs]
		self.cycle_count += 3

	def xor3(self, mrd, mrs1, mrs2, mrs3):
		self._prng_cycle()
		self.mrf_bank0[mrd] = self.mrf_bank0[mrs1] ^ self.mrf_bank0[mrs2] ^ self.mrf_bank0[mrs3]
		self.mrf_bank1[mrd] = self.mrf_bank1[mrs1] ^ self.mrf_bank1[mrs2] ^ self.mrf_bank1[mrs3]
		self.cycle_count += 3

	def xori(self, mrd, mrs, imm):
		self._prng_cycle()
		s0 = imm ^ self.prng
		s1 = self.prng 
		self.mrf_bank0[mrd] = self.mrf_bank0[mrs] ^ s0
		self.mrf_bank1[mrd] = self.mrf_bank1[mrs] ^ s1
		self.cycle_count += 3

	def xandn(self, mrd, mrs1, mrs2, mrs3):
		self._prng_cycle()

		id0 = ~self.mrf_bank0[mrs2] & self.mrf_bank0[mrs3] & 0xFFFFFFFFFFFFFFFF
		cd0 = ~self.mrf_bank0[mrs2] & self.mrf_bank1[mrs3] & 0xFFFFFFFFFFFFFFFF
		cd1 = self.mrf_bank1[mrs2] & self.mrf_bank0[mrs3] & 0xFFFFFFFFFFFFFFFF
		id1 = self.mrf_bank1[mrs2] & self.mrf_bank1[mrs3] & 0xFFFFFFFFFFFFFFFF 
		
		cd0 = cd0 ^ self.prng
		cd1 = cd1 ^ self.prng

		self.mrf_bank0[mrd] = self.mrf_bank0[mrs1] ^ id0 ^ cd0
		self.mrf_bank1[mrd] = self.mrf_bank1[mrs1] ^ id1 ^ cd1
		self.cycle_count += 4

	def rxri(self, mrd, mrs1, mrs2, mrs3, imm):
		self._prng_cycle()
		self.mrf_bank0[mrd] = self._rol(self.mrf_bank0[mrs1] ^ (self.mrf_bank0[mrs2] ^ self._rol(self.mrf_bank0[mrs3], 1)), imm)
		self.mrf_bank1[mrd] = self._rol(self.mrf_bank1[mrs1] ^ (self.mrf_bank1[mrs2] ^ self._rol(self.mrf_bank1[mrs3], 1)), imm)
		self.cycle_count += 3
		
	# Helper functions, not actual coprocessor instructions!
	def xor5(self, mrd, a, b, c, d, e):
		self.xor3(mrd, a, b, c)
		self.xor3(mrd, mrd, d, e)

	def get_cycles(self):
		return self.cycle_count
		

# Registers definition
mr0 = 0
mr1 = 1
mr2 = 2
mr3 = 3
mr4 = 4
mr5 = 5
mr6 = 6
mr7 = 7
mr8 = 8
mr9 = 9
mr10 = 10
mr11 = 11
mr12 = 12
mr13 = 13
mr14 = 14
mr15 = 15
mr16 = 16
mr17 = 17
mr18 = 18
mr19 = 19
mr20 = 20
mr21 = 21
mr22 = 22
mr23 = 23
mr24 = 24
mr25 = 25
mr26 = 26
mr27 = 27
mr28 = 28
mr29 = 29
mr30 = 30
mr31 = 31