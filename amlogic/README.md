# Amlogic BootROMs

Ten 64 KiB (0x10000) AArch64 mask ROM images. The Base column in the
[catalog](../README.md#amlogic) is derived from each image's own reset vector.

## Base address derivation

The reset vector is identical across all ten images:

- `0x0000`–`0x0078`: `mov x0..x30, xzr` (one `mov` per register)
- `0x007C`: `ldr x0, #literal` — the 64-bit literal holds `base + 0x84`
- `0x0080`: `br x0`
- `0x0084`: start of the reset body (`mrs x0, sctlr_el3`)

The base is therefore the loaded pointer minus `0x84`. Loading the image at that
address in Ghidra, or disassembling with `objdump --adjust-vma=<base>`, makes
every PC-relative reference resolve.

| Family | SoCs | Base |
| --- | --- | --- |
| GXL | S905D, S905X, S905Z | `0xD9040000` |
| G12A / G12B / SM1 | S905D2, S905D3, S905D3G, S905X2, S905X3, S922X, S922Z | `0xFFFF0000` |

`amlogic.s905d.bootrom.bin` was already catalogued at `0xD9040000` from its
dump report; that agrees with the derived value and confirms the method.

Check any of the images:

```python
import struct

rom = open("amlogic/amlogic.s905x2.bootrom.bin", "rb").read()
insn = struct.unpack_from("<I", rom, 0x7C)[0]        # ldr x0, #literal
imm = (insn >> 5) & 0x7FFFF
if imm & 0x40000:
    imm -= 0x80000
literal_offset = 0x7C + imm * 4
entry = struct.unpack_from("<Q", rom, literal_offset)[0]
print(hex(entry - 0x84))                              # 0xffff0000
```

## Notes

- `amlogic.s905x2.bootrom.bin`: build `02/23/18_10:05:06`, GCC 4.8, source
  `slice.amlogic.c`; entry literal at `0x2E0` is `0xFFFF0084`.
- On a retail S905X2 (Jio JHSB200 STB), the `0xFFFF0000` window cannot be read
  once Android has booted: an EL3 read hangs and an EL1 read takes a synchronous
  external abort. A dump therefore needs a pre-handoff path (USB download mode),
  not a read from a running OS. The GXL window `0xD9040000` is not mapped on
  G12A and also aborts.
