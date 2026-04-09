# Python model for Masked Keccak coprocessor

Currently implemented instructions:
- ld, rd = mrs, CUSTOM-0
- sd, mrd = rs, CUSTOM-0
- mv, mrd = mrs, CUSTOM-0
- xor3, mrd = mrs1 ^ mrs2 ^ mrs3, CUSTOM-0
- xori, mrd = mrs ^ imm, CUSTOM-0
- xandn, mrd = mrs1 ^ (~mrs2 & mrs3), CUSTOM-0
- rxri, mrd = ROL(mrs1 ^ (mrs2 ^ ROL(mrs3, 1)), imm), CUSTOM-1/2

Estimated cycle count: 5474