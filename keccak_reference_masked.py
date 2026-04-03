from keccak_masked import masked_permute

def main():
	din		= [0] * 25
	din[0] 	= 0xEC4AFF517369C667
	din[1] 	= 0x00000010ABBACD29
	din[15] = 0x8000000000000000

	dout = masked_permute(din)
	
	for i, val in enumerate(dout):
		print(f"dout[{i:02d}] = 0x{val:016x}")


if __name__ == "__main__":
	main()