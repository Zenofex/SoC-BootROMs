<div align="center">

# SoC BootROMs

**A community archive of BootROM (mask ROM) dumps from SoCs, MCUs and console silicon.**

[![BootROM images](https://img.shields.io/badge/BootROM_images-174-2ea44f?style=for-the-badge)](#catalog)
[![Vendors](https://img.shields.io/badge/vendors-15-blue?style=for-the-badge)](#at-a-glance)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4?style=for-the-badge)](#contributing)

[![Stars](https://img.shields.io/github/stars/Zenofex/SoC-BootROMs?style=flat-square)](https://github.com/Zenofex/SoC-BootROMs/stargazers)
[![Forks](https://img.shields.io/github/forks/Zenofex/SoC-BootROMs?style=flat-square)](https://github.com/Zenofex/SoC-BootROMs/network/members)
[![Contributors](https://img.shields.io/github/contributors/Zenofex/SoC-BootROMs?style=flat-square)](https://github.com/Zenofex/SoC-BootROMs/graphs/contributors)
[![Merged PRs](https://img.shields.io/github/issues-pr-closed/Zenofex/SoC-BootROMs?style=flat-square&label=merged%20PRs)](https://github.com/Zenofex/SoC-BootROMs/pulls?q=is%3Apr+is%3Amerged)
[![Last commit](https://img.shields.io/github/last-commit/Zenofex/SoC-BootROMs?style=flat-square)](https://github.com/Zenofex/SoC-BootROMs/commits/main)

[Catalog](#catalog) · [Using the dumps](#using-these-dumps) · [Identical dumps](#identical-dumps) · [Caveats](#known-caveats) · [Contribute a dump](#contributing)

</div>

---

The **BootROM** is the first code a chip runs out of reset. It is burned into
the silicon, can't be updated, and is almost never published by the vendor.
It is where the chain of trust starts, and bugs in it often can't be patched,
so these images matter for **security research, emulation, recovery tooling,
and understanding how a platform boots**.

Every image here was dumped and contributed by someone in the community,
via JTAG, BootROM exploits, preloader bugs, or plain patience. 🎉 Thank you to
everyone who has sent one in.

## At a glance

| Vendor | Images | Highlights |
|---|:---:|---|
| [Amlogic](#amlogic) | 10 | S905 / S922 TV-box and Car Thing SoCs |
| [Espressif](#espressif) | 8 | ESP32 family, with symbol files |
| [HiSilicon](#hisilicon) | 13 | Kirin phone SoCs, Hi35xx camera/NVR SoCs, Hi3798 STB |
| [Marvell](#marvell) | 5 | HDD controller SoCs (both cores), BG2CD from the original Chromecast |
| [MediaTek](#mediatek) | 48 | MT65xx–MT68xx phones and tablets, including 7 composite BROM+SRAM+DA dumps |
| [MegaHunt](#megahunt) | 4 | Secure MCUs (AIR105, MH19xx, MH2101) |
| [Microsoft](#microsoft) | 2 | Xbox 360 1BL (Loki, Vejle) |
| [NXP](#nxp) | 3 | i.MX 6 / 8M / RT1060 |
| [Qualcomm](#qualcomm) | 55 | MSM, APQ, MDM, SDM and SM PBLs from early-2000s basebands up to SM8975, plus TME ROMs and an MDM9607 Hexagon modem ROM |
| [Rockchip](#rockchip) | 2 | RK3288, RK3399 |
| [Samsung](#samsung) | 19 | Exynos 4210 through Exynos 2200, plus six eMMC controller ROMs |
| [Socionext](#socionext) | 1 | UniPhier PXS3 |
| [Sony](#sony) | 2 | RB1 TV platform standby core (MIPS) |
| [Allwinner (sunxi)](#allwinner-sunxi) | 1 | S3 |
| [TI](#ti) | 1 | AM335x |

## Using these dumps

```sh
git clone https://github.com/Zenofex/SoC-BootROMs.git
cd SoC-BootROMs
sha256sum -c SHA256SUMS      # verify every image
```

- Images are **raw binaries**: no headers or container format. Load each one
  at the **base address** listed in the catalog (when known) so absolute
  pointers resolve. In Ghidra: *Import → Raw Binary → Options → Base Address*.
- [`SHA256SUMS`](SHA256SUMS) lists a hash for every `.bin`.
- Some folders have their own `README.md` with more detail (memory map, dump
  logs, procedure). Read it when one exists.

> [!TIP]
> A `—` in the catalog means nobody has recorded that detail yet. If you know
> it (base address, source device, revision), a small PR filling it in is very
> welcome.

## Layout and naming

```
<vendor>/<chip>.bootrom.bin             # the usual case
<vendor>/<chip>.<variant>.bootrom.bin   # revision or secondary ROM (e.g. rev_C, tme)
<vendor>/<chip>/README.md               # optional per-dump notes
```

Use the lowercase chip part number (`mt6771`, `exynos9820`, `sm8550`). Older
dumps don't all follow this convention. They have been left as-is so existing
links keep working.

Qualcomm terminology: **PBL** is the Primary Boot Loader (the application
processor's BootROM). **TME** is the ROM of the Trust Management Engine, a
separate security core on newer Snapdragon parts. Files with `.tme.` in the
name are TME ROMs.

## Catalog

Contributor links point to GitHub profiles; PR links show the original
submission and any discussion.

### Amlogic

Base addresses for the dumps without a dump report were derived from each image's
reset vector by [z2zin](https://github.com/z2zin) ([#76](https://github.com/Zenofex/SoC-BootROMs/pull/76)).
See [`amlogic/README.md`](amlogic/README.md) for the method and dumping notes.

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `amlogic.s905d.bootrom.bin` | 64 KiB | `0xD9040000` | Phicomm N1 | GXL family; dumped with Raxone payloads | [nuu987](https://github.com/nuu987) ([#37](https://github.com/Zenofex/SoC-BootROMs/pull/37)) |
| `amlogic.s905d2.bootrom.bin` | 64 KiB | `0xFFFF0000` | Spotify Car Thing (superbird) | — | [frederic](https://github.com/frederic) ([#1](https://github.com/Zenofex/SoC-BootROMs/pull/1)) |
| `amlogic.s905d3.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | — | [Pro-me3us](https://github.com/Pro-me3us) ([#6](https://github.com/Zenofex/SoC-BootROMs/pull/6)) |
| `amlogic.s905d3g.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | — | [Zenofex](https://github.com/Zenofex) |
| `amlogic.s905x.bin` | 64 KiB | `0xD9040000` | Xiaomi Mi Box 3 (MDZ-16-AB) | See [amlogic-usbdl#2](https://github.com/frederic/amlogic-usbdl/issues/2) | [PinkyAcorn](https://github.com/PinkyAcorn) ([#8](https://github.com/Zenofex/SoC-BootROMs/pull/8)) |
| `amlogic.s905x2.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | — | [Zenofex](https://github.com/Zenofex) |
| `amlogic.s905x3.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | — | [Zenofex](https://github.com/Zenofex) |
| `amlogic.s905z.bootrom.bin` | 64 KiB | `0xD9040000` | — | S905X variant | [Pro-me3us](https://github.com/Pro-me3us) ([#7](https://github.com/Zenofex/SoC-BootROMs/pull/7)) |
| `amlogic.s922x.rev_C.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | Silicon revision C | [Pro-me3us](https://github.com/Pro-me3us) ([#6](https://github.com/Zenofex/SoC-BootROMs/pull/6)) |
| `amlogic.s922z.rev_B.bootrom.bin` | 64 KiB | `0xFFFF0000` | — | Silicon revision B | [Pro-me3us](https://github.com/Pro-me3us) ([#6](https://github.com/Zenofex/SoC-BootROMs/pull/6)) |

### Espressif

Imported from [wokwi/esp32-roms](https://github.com/wokwi/esp32-roms). Each
`.bin` comes with a `.sym` symbol file from the same source.

| File | Size | Notes |
|---|---|---|
| `esp32-v3-rom.bin` | 445 KiB | ESP32 (chip revision v3) |
| `esp32c2-rom.bin` | 576 KiB | ESP32-C2 |
| `esp32c3-rom.bin` | 384 KiB | ESP32-C3 |
| `esp32c6-rom.bin` | 320 KiB | ESP32-C6 |
| `esp32h2-rom.bin` | 128 KiB | ESP32-H2 |
| `esp32p4-rom-preview.bin` | 128 KiB | ESP32-P4 preview silicon; the `.sym` file is essentially empty |
| `esp32s2-rom.bin` | 128 KiB | ESP32-S2 |
| `esp32s3-rom.bin` | 384 KiB | ESP32-S3 |

### HiSilicon

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `hi3516dv300.bootrom.bin` | 64 KiB | — | — | — | [Zenofex](https://github.com/Zenofex) |
| `hi3521av100.bootrom.bin` | 4 KiB | — | — | — | [Zenofex](https://github.com/Zenofex) |
| `hi3535v100.bootrom.bin` | 4 KiB | — | — | — | [Zenofex](https://github.com/Zenofex) |
| `hi3536dv100.bootrom.bin` | 4 KiB | — | — | — | [Zenofex](https://github.com/Zenofex) |
| `hi3680.bootrom.bin` | 64 KiB | — | — | — | [kethily-daniel](https://github.com/kethily-daniel) ([#29](https://github.com/Zenofex/SoC-BootROMs/pull/29)) |
| `hi3798mv300.bootrom.bin` | 64 KiB | `0xFFFF0000` | TV box | BootROM exploit. 4× Cortex-A53 held in AArch32 at reset, so the ROM is 32-bit only. On-chip boot RAM at `0xFFFE0000` is remapped to `0xFFFF0000` once the ROM mapping is cleared. A [leaked SDK](https://github.com/JasonFreeLab/HiSTBLinuxV100R005C00SPC050) has [reference code](https://github.com/JasonFreeLab/HiSTBLinuxV100R005C00SPC050/blob/master/source/boot/fastboot/common/cmd_boot.c#L89) for switching to AArch64. | [Xyzstk](https://github.com/Xyzstk) ([#16](https://github.com/Zenofex/SoC-BootROMs/pull/16)) |
| `hi6260.bootrom.bin` | 64 KiB | — | — | — | [kethily-daniel](https://github.com/kethily-daniel) ([#29](https://github.com/Zenofex/SoC-BootROMs/pull/29)) |
| `kirin659.bootrom.bin` | 64 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |
| `kirin710a.bootrom.bin` | 64 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |
| `kirin810.bootrom.bin` | 52 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |
| `kirin820.bootrom.bin` | 64 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |
| `kirin994.bootrom.bin` | 64 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |
| `kirin995.bootrom.bin` | 64 KiB | — | — | checkm30 / xloader exploits | [kasnria001](https://github.com/kasnria001) ([#40](https://github.com/Zenofex/SoC-BootROMs/pull/40)) |

### Marvell

**Media SoCs**

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `bg2cd.bootrom.bin` | 32 KiB | `0xFF800000` | Google Chromecast (1st gen) | BG2CD / DE3005 ("Armada 1500 Mini", now Synaptics), single Cortex-A9; also used in the Steam Link. Read via `/dev/mem` on a rooted unit. The 64 KiB mapping mirrors the 32 KiB ROM; this file is one copy. Possibly also dumped by Sebastian Hesselbarth (2013), with an identical result | [tchebb](https://github.com/tchebb) ([#57](https://github.com/Zenofex/SoC-BootROMs/pull/57)) |

**HDD controllers**

HDD controller SoCs with two ARM926EJ-S cores in an AMP configuration. Core 1
runs the bootloader and RTOS; core 0 is used for debug (and, on the 88i9122,
later reprogrammed to run the RTOS). The 88i9122 can (somewhat) boot Linux. Both chips were dumped via JTAG. More notes:
[rva3/marvell-hdd-reverse-engineering](https://github.com/rva3/marvell-hdd-reverse-engineering).

| File | Size | Base | Contributor |
|---|---|---|---|
| `88i8846-tfj2-core0.bin` | 64 KiB | `0xFFFF0000` | [rva3](https://github.com/rva3) ([#21](https://github.com/Zenofex/SoC-BootROMs/pull/21)) |
| `88i8846-tfj2-core1.bin` | 64 KiB − 1 | `0xFFFF0000` | [rva3](https://github.com/rva3) ([#21](https://github.com/Zenofex/SoC-BootROMs/pull/21)) |
| `88i9122-tfj2-core0.bin` | 64 KiB − 1 | `0xFFFF0000` | [rva3](https://github.com/rva3) ([#26](https://github.com/Zenofex/SoC-BootROMs/pull/26)) |
| `88i9122-tfj2-core1.bin` | 64 KiB − 1 | `0xFFFF0000` | [rva3](https://github.com/rva3) ([#26](https://github.com/Zenofex/SoC-BootROMs/pull/26)) |

### MediaTek

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `mt6572.bootrom.bin` | 128 KiB | — | Phone | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt6575.bootrom.bin` | 64 KiB | `0xFFFF0000` | Lenovo tablet | HW ver `0xCA00`, SW ver `0xE100` (a `0xCB00` HW variant also exists) | [shomykohai](https://github.com/shomykohai) ([#17](https://github.com/Zenofex/SoC-BootROMs/pull/17)) |
| `mt6580.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#12](https://github.com/Zenofex/SoC-BootROMs/pull/12)) |
| `mt6589.bootrom.bin` | 64 KiB | — | BQ Aquaris 5 | [empty-sixty-five](https://github.com/arzam16/empty-sixty-five) | [R0rt1z2](https://github.com/R0rt1z2) ([#10](https://github.com/Zenofex/SoC-BootROMs/pull/10)) |
| `mt6737.bootrom.bin` | 64 KiB | `0x0` | — | [mtkclient](https://github.com/bkerler/mtkclient); dumped by milktoast56 | [shomykohai](https://github.com/shomykohai) ([#39](https://github.com/Zenofex/SoC-BootROMs/pull/39)) |
| `mt6739.bootrom.bin` | 88 KiB | `0x0` | — | — | [shomykohai](https://github.com/shomykohai) ([#35](https://github.com/Zenofex/SoC-BootROMs/pull/35)) |
| `mt6750.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#12](https://github.com/Zenofex/SoC-BootROMs/pull/12)) |
| `mt6753.bootrom.bin` | 128 KiB | — | Phone | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt6761.bootrom.bin` | 128 KiB | — | — | mtkclient (`brom_MT6761_MT6762_MT3369_MT8766B_717`) | [OxB0](https://github.com/OxB0) ([#18](https://github.com/Zenofex/SoC-BootROMs/pull/18)) |
| `mt6765.bootrom.bin` | 128 KiB | — | Phone | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt6768.bootrom.bin` | 128 KiB | — | Phone | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt6771.bootrom.bin` | 128 KiB | — | Unihertz Titan | mtkclient (`brom_MT6771_MT8385_MT8183_MT8666_788`) | [vddCore](https://github.com/vddCore) ([#11](https://github.com/Zenofex/SoC-BootROMs/pull/11)) |
| `mt6789.bootrom.bin` | 128 KiB | — | — | [Carbonara](https://penumbra.itssho.my/Mediatek/Exploits/Carbonara) / [Heapbait](https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/). Re-dumped in [#34](https://github.com/Zenofex/SoC-BootROMs/pull/34) because the original was truncated | [R0rt1z2](https://github.com/R0rt1z2) ([#22](https://github.com/Zenofex/SoC-BootROMs/pull/22)), [OxB0](https://github.com/OxB0) |
| `mt6853.bootrom.bin` | 96 KiB | `0x0` | — | [penumbra](https://github.com/shomykohai/penumbra); dumped by milktoast56 | [shomykohai](https://github.com/shomykohai) ([#39](https://github.com/Zenofex/SoC-BootROMs/pull/39)) |
| `mt6855.bootrom.bin` | 128 KiB | — | — | [Carbonara](https://penumbra.itssho.my/Mediatek/Exploits/Carbonara) / [Heapbait](https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/) | [R0rt1z2](https://github.com/R0rt1z2) ([#22](https://github.com/Zenofex/SoC-BootROMs/pull/22)) |
| `mt6877.bootrom.bin` | 96 KiB | — | — | — | [milktoast56](https://github.com/milktoast56) ([#33](https://github.com/Zenofex/SoC-BootROMs/pull/33)) |
| `mt6893.bootrom.bin` | 128 KiB | — | — | [Carbonara](https://penumbra.itssho.my/Mediatek/Exploits/Carbonara) / [Heapbait](https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/) | [R0rt1z2](https://github.com/R0rt1z2) ([#22](https://github.com/Zenofex/SoC-BootROMs/pull/22)) |
| `mt6895.bootrom.bin` | 128 KiB | — | — | [Carbonara](https://penumbra.itssho.my/Mediatek/Exploits/Carbonara) / [Heapbait](https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/) | [R0rt1z2](https://github.com/R0rt1z2) ([#22](https://github.com/Zenofex/SoC-BootROMs/pull/22)) |
| `mt8127.bootrom.bin` | 128 KiB | — | — | [Carbonara](https://penumbra.itssho.my/Mediatek/Exploits/Carbonara) / [Heapbait](https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/) | [R0rt1z2](https://github.com/R0rt1z2) ([#22](https://github.com/Zenofex/SoC-BootROMs/pull/22)) |
| `mt8135.bootrom.bin` | 128 KiB | — | Amazon Fire HD 6 (2014) | Preloader exploit; ROM re-enabled by clearing bit 0 of `SRAMROM_SEC_CTRL`. [Write-up](https://blog.r0rt1z2.com/posts/hacking-2014-tablet) | [R0rt1z2](https://github.com/R0rt1z2) ([#23](https://github.com/Zenofex/SoC-BootROMs/pull/23)) |
| `mt8163.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt8167.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt8173.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#3](https://github.com/Zenofex/SoC-BootROMs/pull/3)) |
| `mt8186.bootrom.bin` | 128 KiB | — | — | — | [R0rt1z2](https://github.com/R0rt1z2) ([#12](https://github.com/Zenofex/SoC-BootROMs/pull/12)) |
| `mt8382v.bootrom.bin` | 128 KiB | — | Prestigio MultiPad PMT5008 3G (marking `MT8382V 1421-WAHHTH CTT3P062`) | mtkclient (Kamakiri2); dumped by [km2/ave4](https://github.com/ave4). HW code `0x6582`, HW ver `0xCA01`, SW ver `0x1`; SBC/SLA/DAA off | [arzam16](https://github.com/arzam16) ([#9](https://github.com/Zenofex/SoC-BootROMs/pull/9)) |
| `mt8735v.bootrom.bin` | 128 KiB | — | Oysters T84Bi 4G (marking `MT8735V 1616-WBAZAPH CEN01007`) | mtkclient (Kamakiri2); dumped by [km2/ave4](https://github.com/ave4). Reports as MT6737M: HW code `0x335`, HW ver `0xCB00`, SW ver `0x0`; SBC/SLA/DAA off | [arzam16](https://github.com/arzam16) ([#9](https://github.com/Zenofex/SoC-BootROMs/pull/9)) |
| `mt8735w.bootrom.bin` | 128 KiB | — | Digma 1538E 4G (marking `MT8735W 1718-WAHHHH CTTPM369`) | mtkclient (Kamakiri2); dumped by [km2/ave4](https://github.com/ave4). Reports as MT6735/T: HW code `0x321`, HW ver `0xCA00`, SW ver `0x0`; SBC/SLA/DAA off | [arzam16](https://github.com/arzam16) ([#9](https://github.com/Zenofex/SoC-BootROMs/pull/9)) |

**Composite dumps** (BROM + SRAM + DA regions, one folder per physical chip,
named by its package marking). Each folder has a `README.md` with the device,
memory map, BootROM identification output, a full dump log and the procedure.
Contributed by [arzam16](https://github.com/arzam16)
([#13](https://github.com/Zenofex/SoC-BootROMs/pull/13)).

| Folder | Regions |
|---|---|
| [`MT6573V 1209-BCAH CKHC6P`](mediatek/MT6573V%201209-BCAH%20CKHC6P) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT6577A 1330-CMAH DTPRV616`](mediatek/MT6577A%201330-CMAH%20DTPRV616) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT6582V 1421-XAHHHH CTT9P090`](mediatek/MT6582V%201421-XAHHHH%20CTT9P090) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT6582V 1609-XAHHHH CTTGS141`](mediatek/MT6582V%201609-XAHHHH%20CTTGS141) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT6589WTK 1325-ATAH DTNGT126`](mediatek/MT6589WTK%201325-ATAH%20DTNGT126) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT8317ATA 1245-CMAH DTPMY342`](mediatek/MT8317ATA%201245-CMAH%20DTPMY342) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |
| [`MT8382V 1521-XAHHAH CTTBA531`](mediatek/MT8382V%201521-XAHHAH%20CTTBA531) | `dump-1` BROM, `dump-2` SRAM, `dump-3` DA |

### MegaHunt

Secure-element / secure MCU BootROMs, imported byte for byte from
[racerxdl/megahunt-bootroms](https://github.com/racerxdl/megahunt-bootroms),
which has the provenance, memory addresses and dump caveats.

| File | Size | Contributor |
|---|---|---|
| `air105.bootrom.bin` | 128 KiB − 1 | [racerxdl](https://github.com/racerxdl) ([#44](https://github.com/Zenofex/SoC-BootROMs/pull/44)) |
| `mh1902t.bootrom.bin` | 128 KiB | [racerxdl](https://github.com/racerxdl) ([#44](https://github.com/Zenofex/SoC-BootROMs/pull/44)) |
| `mh1903.bootrom.bin` | 128 KiB | [racerxdl](https://github.com/racerxdl) ([#44](https://github.com/Zenofex/SoC-BootROMs/pull/44)) |
| `mh2101.bootrom.bin` | 128 KiB | [racerxdl](https://github.com/racerxdl) ([#44](https://github.com/Zenofex/SoC-BootROMs/pull/44)) |

### Microsoft

Xbox 360 CPU BootROMs (the "1BL").

| File | Size | Source device | Method / notes | Contributor |
|---|---|---|---|---|
| `loki.bootrom.bin` | 32 KiB | Xbox 360 "Falcon" | Waternoose DD2/DD3 (Loki). Dumped under Linux with [`dump32.c`](https://github.com/Free60Project/tools/blob/master/arnezamidump/dump32.c) | [halal-beef](https://github.com/halal-beef) ([#30](https://github.com/Zenofex/SoC-BootROMs/pull/30)) |
| `vejle.bootrom.bin` | 32 KiB | Xbox 360 S, probably "Corona" | Newer 1BL revision used on the 360 S and early 360 E | [Mordsdima](https://github.com/Mordsdima) ([#50](https://github.com/Zenofex/SoC-BootROMs/pull/50)) |

### NXP

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `imx6d.bootrom.bin` | 92 KiB | — | — | i.MX 6Dual | [Zenofex](https://github.com/Zenofex) |
| `imx8mq.bootrom.bin` | 124 KiB | — | — | i.MX 8M Quad | [Zenofex](https://github.com/Zenofex) |
| `imxrt1060.bootrom.bin` | 128 KiB | `0x00200000` | Google Stadia controller (MIMXRT1061DVL6A) | i.MX RT1060 crossover MCU, Cortex-M7 | [tchebb](https://github.com/tchebb) ([#14](https://github.com/Zenofex/SoC-BootROMs/pull/14)) |

### Qualcomm

Organized as `msm/` (older MSM parts), `sm/` (newer SM parts, PBL plus TME
where available) and the top level for everything else.

**Top level**

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `apq8084.bootrom.bin` | 128 KiB | `0xFC010000` | Motorola Droid Turbo | Snapdragon 805. EDL mode with a PBL signature-length bug, plus an LG G3 Cat 6 programmer modified to read the PBL instead of eMMC. Contributor notes Motorola signed its SBL1 with RSA exponent e=3 | [RoUt204](https://github.com/RoUt204) ([#59](https://github.com/Zenofex/SoC-BootROMs/pull/59)) |
| `mdm9607.bootrom.bin` | 66 KiB | `0x00100000` | Quectel EC25-E LTE module | MDM9607 modem PBL. [CVE-2026-25262](https://docs.qualcomm.com/securitybulletin/may-2026-bulletin.html) in the Sahara EDL protocol; see the [Black Hat Asia 2026 talk](https://i.blackhat.com/Asia-26/Presentations/BHAS26-Kozlov-Anufrienko-Qualcom-REV01.pdf) | [Cr4sh](https://github.com/Cr4sh) ([#67](https://github.com/Zenofex/SoC-BootROMs/pull/67)) |
| `mdm9607.cp.bootrom.bin` | 48 KiB | `0x00118000` | Quectel EC25-E LTE module | MDM9607 modem (Hexagon QDSP6) BootROM, the communication processor that runs the modem firmware, not the ARM PBL above. Read through physical memory access from the ARM side | [Cr4sh](https://github.com/Cr4sh) ([#75](https://github.com/Zenofex/SoC-BootROMs/pull/75)) |
| `qcs6490.bootrom.bin` | 240 KiB | `0x00300000` | — | Dragonwing QCS6490 PBL | [Daniel224455](https://github.com/Daniel224455) ([#25](https://github.com/Zenofex/SoC-BootROMs/pull/25)) |
| `qm215.bootrom.bin` | 98226 B | `0x00100000` | — | Snapdragon 215, a cut-down MSM8917 | [5E7EN](https://github.com/5E7EN) ([#46](https://github.com/Zenofex/SoC-BootROMs/pull/46)) |
| `qsc6270.bootrom.bin` | 64 KiB | `0xFFFF0000` | Samsung I5800 (baseband) | — | [RoUt204](https://github.com/RoUt204) ([#54](https://github.com/Zenofex/SoC-BootROMs/pull/54)) |
| `qsd8650.bootrom.bin` | 64 KiB | `0xFFFF0000` | HTC Droid Incredible (2010) | JTAG. Snapdragon S1. Runs on the ARM926EJ-S baseband core, not the Scorpion application CPU | [tchebb](https://github.com/tchebb) ([#4](https://github.com/Zenofex/SoC-BootROMs/pull/4)) |
| `sdm439.bootrom.bin` | 98226 B | `0x00100000` | Xiaomi Redmi 7A | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `sdm845.bootrom.bin` | 240 KiB | `0x00300000` | — | Snapdragon 845. Unsigned code execution via CVE-2021-30327 | [Daniel224455](https://github.com/Daniel224455) ([#32](https://github.com/Zenofex/SoC-BootROMs/pull/32)) |
| `sdm850.bootrom.bin` | 240 KiB | — | — | SDM845 Windows-on-ARM variant | [LittlenineEnnea](https://github.com/LittlenineEnnea) ([#52](https://github.com/Zenofex/SoC-BootROMs/pull/52)) |

**`msm/`**

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `msm6250a.bootrom.bin` | 64 KiB | — | Siemens EF81 | — | [RoUt204](https://github.com/RoUt204) ([#54](https://github.com/Zenofex/SoC-BootROMs/pull/54)) |
| `msm7225a.bootrom.bin` | 64 KiB | `0xFFFF0000` | LG L5 Dual | Identical PBL also read from an HTC Desire X (MSM8225) and an LG L1 II (MSM7225A-AB) | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `msm7227.bootrom.bin` | 64 KiB | `0xFFFF0000` | MTC 916 | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `msm8225q.bootrom.bin` | 64 KiB | `0xFFFF0000` | HTC Desire 500 | — | [RoUt204](https://github.com/RoUt204) ([#51](https://github.com/Zenofex/SoC-BootROMs/pull/51)) |
| `msm8227.bootrom.bin` | 128 KiB | `0x0` | Sony Xperia M (C2005) | Cut-down MSM8930/MSM8230 | [RoUt204](https://github.com/RoUt204) ([#54](https://github.com/Zenofex/SoC-BootROMs/pull/54)) |
| `msm8228.bootrom.bin` | 96 KiB | `0xFC010000` | Xiaomi Redmi 1S | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `msm8255t.bootrom.bin` | 64 KiB | `0xFFFF0000` | Samsung Wave 3 | — | [RoUt204](https://github.com/RoUt204) ([#51](https://github.com/Zenofex/SoC-BootROMs/pull/51)) |
| `msm8612.bootrom.bin` | 126 KiB | `0xFC010000` | — | — | [mxpro1996](https://github.com/mxpro1996) ([#41](https://github.com/Zenofex/SoC-BootROMs/pull/41)) |
| `msm8909.bootrom.bin` | 98277 B | `0x00100000` | — | Snapdragon 210 | [5E7EN](https://github.com/5E7EN) ([#45](https://github.com/Zenofex/SoC-BootROMs/pull/45)) |
| `msm8916.bootrom.bin` | 98277 B | `0x00100000` | — | — | [mxpro1996](https://github.com/mxpro1996) ([#41](https://github.com/Zenofex/SoC-BootROMs/pull/41)) |
| `msm8917.bootrom.bin` | 98226 B | `0x00100000` | Xiaomi Redmi 4A | Identical to `qm215` | [RoUt204](https://github.com/RoUt204) ([#51](https://github.com/Zenofex/SoC-BootROMs/pull/51)) |
| `msm8928.bootrom.bin` | 96 KiB | `0xFC010000` | Kyocera DuraForce E6560 | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `msm8937.bootrom.bin` | 98226 B | `0x00100000` | Xiaomi Redmi 3S | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `msm8939.bootrom.bin` | 98277 B | `0x00100000` | — | — | [mxpro1996](https://github.com/mxpro1996) ([#41](https://github.com/Zenofex/SoC-BootROMs/pull/41)) |
| `msm8953.bootrom.bin` | 98226 B | — | Xiaomi Redmi Note 4X | — | [RoUt204](https://github.com/RoUt204) ([#53](https://github.com/Zenofex/SoC-BootROMs/pull/53)) |
| `msm8992.bootrom.bin` | 128 KiB | `0xFC010000` | BlackBerry PRIV | RPM bug giving code execution on the main SoC by overwriting the vector table | [BotchedRPR](https://github.com/BotchedRPR) ([#20](https://github.com/Zenofex/SoC-BootROMs/pull/20)) |
| `msm8998.bootrom.bin` | 168 KiB | `0x00300000` | Oculus Quest 1 | Snapdragon 835 apps PBL. Read at EL3 after escalating from the running Linux kernel. Partial: `0x32A000`–`0x33BFFF` was blocked by XPU memory protection (possibly the modem PBL) | [Henry1887](https://github.com/Henry1887) ([#80](https://github.com/Zenofex/SoC-BootROMs/pull/80)) |

**`sm/`** (contributed by [LittlenineEnnea](https://github.com/LittlenineEnnea)
in [#48](https://github.com/Zenofex/SoC-BootROMs/pull/48),
[#49](https://github.com/Zenofex/SoC-BootROMs/pull/49),
[#52](https://github.com/Zenofex/SoC-BootROMs/pull/52),
[#63](https://github.com/Zenofex/SoC-BootROMs/pull/63) and
[#71](https://github.com/Zenofex/SoC-BootROMs/pull/71)). Per the contributor,
chips up to and including SM8350 (no TME) were dumped via exploits. PBL base is
`0x300000`; TME base is `0x20200000`.

> [!IMPORTANT]
> **SM8450 and every newer chip with a TME were dumped over JTAG** on Qualcomm
> reference hardware (QRD/MTP), **not with an exploit**. There is no exploit to
> share, so please don't ask or email the contributor about one.

| Chip | PBL | TME | Notes |
|---|---|---|---|
| SM4450 | `sm4450.bootrom.bin` | `sm4450.tme.bootrom.bin` | |
| SM6850 | `sm6850.bootrom.bin` | `sm6850.tme.bootrom.bin` | |
| SM7125 | `sm7125.bootrom.bin` | — | |
| SM7150 | `sm7150.bootrom.bin` | — | |
| SM7635 | `sm7635.bootrom.bin` | `sm7635.tme.bootrom.bin` | |
| SM8150 | `sm8150.bootrom.bin` | — | |
| SM8250 | `sm8250.bootrom.bin` | — | |
| SM8350 | `sm8350.bootrom.bin` | — | |
| SM8450 | `sm8450.bootrom.bin` | `sm8450.tme.bootrom.bin` | Snapdragon 8 Gen 1 |
| SM8550 | `sm8550.bootrom.bin` | `sm8550.tme.bootrom.bin` | TME image is 128 KiB; the rest are 240 KiB |
| SM8635 | `sm8635.bootrom.bin` | `sm8635.tme.bootrom.bin` | |
| SM8650 | `sm8650.bootrom.bin`, `sm8650.bootrom.es2.bin` | `sm8650.tme.bootrom.bin` | `es2` is from engineering-sample (ES2) silicon |
| SM8735 | `sm8735.bootrom.bin` | `sm8735.tme.bootrom.bin` | Snapdragon 8s Gen 4 |
| SM8845 | `sm8845.bootrom.bin` | `sm8845.tme.bootrom.bin` | Identical to SM8850 |
| SM8850 | `sm8850.bootrom.bin` | `sm8850.tme.bootrom.bin` | Identical to SM8845 |
| SM8975 | `sm8975.bootrom.bin` | `sm8975.tme.bootrom.bin` | |

### Rockchip

| File | Size | Contributor |
|---|---|---|
| `rk3288.bootrom.bin` | 20 KiB | [Zenofex](https://github.com/Zenofex) |
| `rk3399.bootrom.bin` | 32 KiB | [Zenofex](https://github.com/Zenofex) |

### Samsung

**Exynos**

| File | Size | Base | Source device | Method / notes | Contributor |
|---|---|---|---|---|---|
| `exynos4210.bootrom.bin` | 64 KiB | `0x0` | Samsung Galaxy S II (GT-I9100) | — | [RoUt204](https://github.com/RoUt204) ([#47](https://github.com/Zenofex/SoC-BootROMs/pull/47)) |
| `exynos5433.bootrom.bin` | 128 KiB | `0x0` | Galaxy Note 4 (SM-N910C) | Dumped through a BL31 bug that allows arbitrary reads via an SMC call. The last part of the image is high-entropy data (likely crypto tables or key material), not padding | [henr1kas](https://github.com/henr1kas) ([#78](https://github.com/Zenofex/SoC-BootROMs/pull/78)) |
| `exynos7570.bootrom.bin` | 128 KiB | — | Galaxy J4 (`j4lte`) | — | [predefine](https://github.com/predefine) ([#61](https://github.com/Zenofex/SoC-BootROMs/pull/61)) |
| `exynos7870.bootrom.bin` | 128 KiB | — | — | BootROM USB-stack vulnerabilities | [not-slsi](https://github.com/not-slsi) ([#28](https://github.com/Zenofex/SoC-BootROMs/pull/28)) |
| `exynos7885.bootrom.bin` | 128 KiB | — | — | BootROM USB-stack vulnerabilities | [not-slsi](https://github.com/not-slsi) ([#28](https://github.com/Zenofex/SoC-BootROMs/pull/28)) |
| `exynos850.bootrom.bin` | 128 KiB | — | — | BootROM USB-stack vulnerabilities | [not-slsi](https://github.com/not-slsi) ([#28](https://github.com/Zenofex/SoC-BootROMs/pull/28)) |
| `exynos8890.bootrom.bin` | 128 KiB | — | Galaxy S7 edge (`hero2lte`) | — | [PeterKnecht93](https://github.com/PeterKnecht93) ([#36](https://github.com/Zenofex/SoC-BootROMs/pull/36)) |
| `exynos9610.bootrom.bin` | 128 KiB | — | — | BootROM USB-stack vulnerabilities | [not-slsi](https://github.com/not-slsi) ([#28](https://github.com/Zenofex/SoC-BootROMs/pull/28)) |
| `exynos9810.bootrom.bin` | 128 KiB | — | Galaxy S9 (`starlte`) | halal-beef's BootROM exploit | [PeterKnecht93](https://github.com/PeterKnecht93) ([#27](https://github.com/Zenofex/SoC-BootROMs/pull/27)) |
| `exynos9820.bootrom.bin` | 128 KiB | — | Galaxy S10 5G | — | [Creeeeger](https://github.com/Creeeeger) ([#24](https://github.com/Zenofex/SoC-BootROMs/pull/24)) |
| `exynos9840.bootrom.bin` | 128 KiB | — | — | — | [henr1kas](https://github.com/henr1kas) ([#31](https://github.com/Zenofex/SoC-BootROMs/pull/31)) |
| `exynos990.bootrom.bin` | 128 KiB | — | — | BootROM exploit | [halal-beef](https://github.com/halal-beef) ([#19](https://github.com/Zenofex/SoC-BootROMs/pull/19)) |
| `exynos9925.bootrom.bin` | 128 KiB | `0x00000000` | Galaxy S22 | Exynos 2200. iROM runs on the StrongSOC security coprocessor (Cortex-M35P, Thumb), not the AP, so the image starts with a Cortex-M vector table. Dumped with [houston](https://github.com/halal-beef/houston-pub) (CVE-2024-56426), with help from [LittlenineEnnea](https://github.com/LittlenineEnnea) | [Daniel224455](https://github.com/Daniel224455) ([#73](https://github.com/Zenofex/SoC-BootROMs/pull/73)) |

**eMMC controllers**

ROMs of the Arm Cortex-M controllers inside Samsung eMMC packages, not
application SoCs. All were read with a vendor RAM-read command from
i9300_emmc_toolbox. The two VPX0 files are different ROM revisions, not re-dumps.

| File | Size | Base | Source parts | Method / notes | Contributor |
|---|---|---|---|---|---|
| `vct0.bootrom.bin` | 64 KiB | `0x60000000` | KMQD60013M-B318, KMFN60012M-B214 | "VCT0" controller (Cortex-M7), read while in its boot mode | [RoUt204](https://github.com/RoUt204) ([#62](https://github.com/Zenofex/SoC-BootROMs/pull/62)) |
| `vhx1.bootrom.bin` | 64 KiB | `0x00000000` | KMK7U000VM-B309 | "VHX1" controller | [RoUt204](https://github.com/RoUt204) ([#69](https://github.com/Zenofex/SoC-BootROMs/pull/69)) |
| `vmx0.bootrom.bin` | 64 KiB | `0x00000000` | KMN5W000ZM-B207 | "VMX0" controller | [RoUt204](https://github.com/RoUt204) ([#69](https://github.com/Zenofex/SoC-BootROMs/pull/69)) |
| `vnc0.bootrom.bin` | 64 KiB | `0x00000000` | KMQ310013M-B419 | "VNC0" controller | [RoUt204](https://github.com/RoUt204) ([#69](https://github.com/Zenofex/SoC-BootROMs/pull/69)) |
| `vpx0.newrevision.bootrom.bin` | 64 KiB | `0x00000000` | KMQ820013M-B419 | "VPX0" controller, newer ROM revision (renamed from vpx0.bootrom.bin in #69) | [RoUt204](https://github.com/RoUt204) ([#65](https://github.com/Zenofex/SoC-BootROMs/pull/65)) |
| `vpx0.oldrevision.bootrom.bin` | 64 KiB | `0x00000000` | KMK5X000VM-B314 | "VPX0" controller, older 2012–2013 ROM revision | [RoUt204](https://github.com/RoUt204) ([#69](https://github.com/Zenofex/SoC-BootROMs/pull/69)) |

### Socionext

| File | Size | Base | Method / notes | Contributor |
|---|---|---|---|---|
| `pxs3.bootrom.bin` | 64 KiB | `0x0` | UniPhier PXS3; read from memory | [marlin-2k](https://github.com/marlin-2k) ([#43](https://github.com/Zenofex/SoC-BootROMs/pull/43)) |

### Sony

Big-endian MIPS standby-core mask ROMs from Sony's 2013 RB1 TV platform,
mapped at `0xBFC10000`. See [`sony/README.md`](sony/README.md) for details.
Source: [theubusu/sony_tv_notes](https://github.com/theubusu/sony_tv_notes/tree/master/platform/RB1/bootrom).

| File | Size | SoC |
|---|---|---|
| `cxd4745gb-ayu2.bootrom.bin` | 64 KiB | CXD4745GB (Ayu2) |
| `cxd4748gb-ayu2l.bootrom.bin` | 64 KiB | CXD4748GB (Ayu2L) |

### Allwinner (sunxi)

| File | Size | Contributor |
|---|---|---|
| `sunxi-s3.bootrom.bin` | 32 KiB | [Zenofex](https://github.com/Zenofex) |

### TI

| File | Size | Contributor |
|---|---|---|
| `am335x.bootrom.bin` | 48 KiB | [Zenofex](https://github.com/Zenofex) |

## Identical dumps

These files are byte-for-byte identical. This is expected when several
marketed parts share one die or ROM mask, and it is useful to know when
cross-referencing.

| Same ROM | Files |
|---|---|
| Amlogic G12B | `amlogic.s922x.rev_C`, `amlogic.s922z.rev_B` |
| Amlogic SM1 | `amlogic.s905x3`, `amlogic.s905d3`, `amlogic.s905d3g` |
| Amlogic GXL | `amlogic.s905d`, `amlogic.s905z` |
| Qualcomm | `qm215`, `msm/msm8917` |
| Qualcomm | `sm/sm8845`, `sm/sm8850` |
| Qualcomm TME | `sm/sm8845.tme`, `sm/sm8850.tme` |
| MediaTek | `MT6582V 1421-…/dump-1`, `MT6582V 1609-…/dump-1`, `MT8382V 1521-…/dump-1` |
| MediaTek | `MT6577A 1330-…/dump-1`, `MT8317ATA 1245-…/dump-1` |
| MediaTek | `mt6589`, `MT6589WTK 1325-…/dump-1`, and the MT8125 (not in the repo; read from a Lenovo YOGA Tablet 10 via Linux nvmem, see [#38](https://github.com/Zenofex/SoC-BootROMs/issues/38)) |

## Known caveats

> [!WARNING]
> Dumps are provided as submitted. A few have quirks worth knowing about
> before you rely on them for analysis.

- **One byte short of a round size:** `marvell/88i8846-tfj2-core1.bin`,
  `marvell/88i9122-tfj2-core0.bin`, `marvell/88i9122-tfj2-core1.bin` (65535 B)
  and `megahunt/air105.bootrom.bin` (131071 B). The final byte was probably
  lost by the dump tool. The images end in padding, so the code itself is
  likely complete.
- **`qualcomm/msm/msm8998.bootrom.bin` is partial.** It covers `0x300000`–`0x329FFF`
  (the apps PBL). The range `0x32A000`–`0x33BFFF` could not be read because of XPU
  memory protection, so anything located there is missing.
- **Qualcomm MSM89xx / SDM439 / QM215 PBLs** are 98226 or 98277 bytes rather
  than 96 KiB. The trailing region is zero padding, so the dump tool probably
  just stopped early.
- **`hisilicon/hi35xx` 4 KiB images** are much smaller than the other HiSilicon
  dumps. They may cover only part of the ROM.
- **`mediatek/mt6789.bootrom.bin`** was replaced in
  [#34](https://github.com/Zenofex/SoC-BootROMs/pull/34) because the first
  upload was truncated. If you have an older copy, re-download it.

## Contributing

PRs are welcome, including web-UI uploads. To add a dump:

1. Put it at `<vendor>/<chip>.bootrom.bin` (see [Layout and naming](#layout-and-naming)).
2. In the PR description, include as much of the following as you can:
   - **SoC**: part number, plus the package marking or silicon revision if you know it
   - **Base address**: where the ROM is mapped in memory
   - **Source device**: what you dumped it from
   - **How it was dumped**: optional; share whatever you're comfortable with
     (JTAG, a tool like mtkclient, a published exploit/CVE, read from a running OS…)
   - **Credit**: anyone else who should be credited (exploit authors, whoever dumped it)
   - **Anything odd**: known truncation, regions you couldn't read, multiple cores
3. For complex dumps (several regions or cores, a dump log, photos), add a
   `README.md` next to the files like the MediaTek composite dumps do.
You don't need to edit this README or `SHA256SUMS`; the catalog is updated
when your PR is merged. The PR template asks for everything above, so
uploading straight from the GitHub web UI is fine.

Details for an existing dump are just as welcome. Many entries above have
gaps (`—`), and a PR filling in a base address or source device helps everyone.

## Contributors

Thanks to everyone who has dumped and shared a BootROM:

<a href="https://github.com/Zenofex/SoC-BootROMs/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=Zenofex/SoC-BootROMs" alt="Contributors" />
</a>

Also thanks to people who dumped ROMs that others submitted: km2/ave4
(MT8382V, MT8735V, MT8735W) and milktoast56 (MT6853, MT6737). Thanks as well
to the upstream projects [wokwi/esp32-roms](https://github.com/wokwi/esp32-roms),
[theubusu/sony_tv_notes](https://github.com/theubusu/sony_tv_notes) and
[racerxdl/megahunt-bootroms](https://github.com/racerxdl/megahunt-bootroms).

## Legal

These images are collected for security research, interoperability and
preservation. They are the work of their respective silicon vendors. No license
is granted or implied by this repository, and contributors are responsible for
their own submissions.
