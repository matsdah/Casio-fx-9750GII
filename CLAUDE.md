# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Casio BASIC programs for a physical **Casio fx-9750GII**, stored as the binary `.G1M` files that get transferred to the calculator. There is no lint or test step; a program is checked by running it on the calculator. Everything except `CONNECT4/` is built from source with `tools/g1m.py`.

Each game has its own folder holding every `.G1M` it needs. `CONNECT4/` is a two-player Connect Four from [jeb5's collection](https://github.com/jeb5/Casio-Calculator-FX9860-Apps), which has readable `.txt` sources next to its `.G1M` files.

## Getting programs onto the calculator

Transfers go through Casio's FA-124 (Windows) over USB: import the `.G1M` files into a memory image, then drag them to the calculator window. Windows 11 may block its USB driver, `CESG64.sys`.

Each program folder has a `README.md` in Spanish with controls, screenshots and the full install steps. The install section is repeated in each one, so change them together. The Windows 11 driver workaround was removed from the working tree but the READMEs link to it in history:

```sh
git show 7aef2ce:docs/windows-11-driver.md
```

The images in `screenshots/` are PC recreations, not captures. Those of `BACKGRND/` come straight from its `PICT` files, so redo them if `build.py` changes a background.

## CONNECT4 dependencies

- `CONNECT4.G1M` recalls Picture 7 and Picture 8, so `PICT7.G1M` and `PICT8.G1M` must be transferred with it and must keep those slot numbers.
- It overwrites `List 1`, `List 9` (round number and scores) and `Mat A` (the board).
- The program is locked on the calculator with the password `LOCK`.

## Building from source

```sh
python tools/g1m.py 2048/2048.txt
```

This writes `2048/2048.G1M`; the file name is also the program name. The tokeniser knows only the commands listed in `TOKENS` and stops on any other, so a new command must be added there first. Its codes were checked against jeb5's `.txt`/`.G1M` pairs; do the same for new ones, since a wrong code only shows up on the calculator. The codes used only by `PROBA/` (`NormCD(`, `Locate`, `÷` and so on) come from three published token tables that agree: [Poupe](http://martin.poupe.org/casio/tokens/tokens.html), [BIDE](https://github.com/Zezombye/BIDE) and, for some of them, [Cahute](https://gitlab.com/cahuteproject/cahute).

## 2048

`List 25` is the board (cell `4×(row-1)+column`, 0 when empty) and `List 26` is what is on screen, so only changed cells are redrawn. A move in any direction runs the same loop: position `P` of row `R` is cell `B+U×R+D×P`, and each arrow key only sets `B`, `U` and `D`. The record lives in the variable `L`, which no other program here uses, so that it survives between runs.

## MINAS

Minesweeper, 9x9 with 10 mines. The board is stored as 11x11 so that the border cells need no range checks: cell (`R`, `C`) is index `11×R+C+1`. `List 25` holds the number of neighbouring mines, plus 10 if the cell is a mine. `List 26` is 0 closed, 1 open (also the border) or 2 flagged. Mines are placed on the first `EXE`, never in or next to that cell. Empty zones open with a stack kept in `List 24` (rows) and `List 23` (columns).

## MASTMIND

Mastermind with 4 digits from 1 to 6 and 10 tries. `List 25` is the code, `List 26` the guess, and `List 24` counts the leftover digits to work out the `R` clue.

## PROBA

A `Menu` of five probability and statistics tools, one per `Lbl`; each ends in `Goto 9`, which waits for a key and returns to the menu. Keep `Goto` and `Lbl` outside loops and `If` blocks.

- Results use `Locate` at column 6 with labels of at most 5 characters: a number can take 16 of the 21 columns, and a cut exponent would give a wrong reading.
- `NormCD(` and `InvNormCD(` are called as statements and read back from `Ans`.
- The double integral stores the user's functions in `Y1` to `Y3` and uses 5-point Gauss-Legendre with 1, 2 and 4 panels per axis.
- `SIM` and `KURT` follow the formulas of the user's course (`S` with n-1, minus 3 for kurtosis); don't change them to another convention.
- It doesn't touch `L`, which holds the 2048 record.

## BACKGRND

A viewer for seven full-screen backgrounds: left/right arrows change the picture, `EXIT` quits. It uses pictures 10 to 16 (`PICT10.G1M` to `PICT16.G1M`); 17 to 20 belong to jeb5's Fake Reset. It also uses the variables `B` and `K`.

```sh
python BACKGRND/build.py
```

This regenerates all eight `.G1M` files from `BACKGRND.txt` (the program) and the drawing functions in `build.py`; don't edit the `.G1M` files by hand. `RclPict` is given literal numbers, one line per picture, so adding a background also means adding its line to `BACKGRND.txt` and raising the wrap-around limit.

## `.G1M` format

The files are tokenised, not text: commands are one- or two-byte tokens (such as `F7 xx` or `7F xx`), and `0D` ends a line. Inspect them with `xxd`. Git shows them only as binary, so describe changes in the commit message.

A patch that changes the length must also update these fields (all multi-byte values are big-endian):

| Offset | Content |
|---|---|
| `0x00`-`0x1F` | File header, stored with every bit inverted |
| `0x0E` | Low byte of file size + `0x41` (inverted) |
| `0x10`-`0x13` | File size (inverted) |
| `0x14` | Low byte of file size + `0xB8` (inverted) |
| `0x3C` | Item name, 8 bytes |
| `0x45`-`0x48` | Item length, counted from `0x4C` to the end of the file |
| `0x4C` | Programs: password (8 bytes), 2 zero bytes, then the code. Pictures: 128x64 pixels, 1 bit each, row by row, then 1024 blank bytes |

## Large files

GitHub rejects any push whose commits contain a file over 100 MB, even if a later commit deletes it. Do not commit the FA-124 installer (`FA124.zip`, 184 MB); link to Casio's download page instead.
