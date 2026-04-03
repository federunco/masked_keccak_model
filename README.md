# Python model for Masked Keccak coprocessor

Currently implemented instructions:
- ld, rd = mrs, CUSTOM-0
- sd, mrd = rs, CUSTOM-0
- mv, mrd = mrs, CUSTOM-0
- xor3, mrd = mrs1 ^ mrs2 ^ mrs3, CUSTOM-1
- xori, mrd = mrs ^ imm, CUSTOM-0
- xandn, mrd = mrs1 ^ (~mrs2 & mrs3), CUSTOM-1
- xroli, mrd = ROL(mrs1 ^ mrs2, imm)

TODO: xroli cannot be encoded in standard RISC-V instruction formats. Consider reusing rxri?