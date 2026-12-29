# Casio fx-9750GII games

Notes for installing and playing games on a **Casio fx-9750GII**, including a way around the driver block in Windows 11.

The games are [jeb5's collection](https://github.com/jeb5/Casio-Calculator-FX9860-Apps), linked here as a submodule in [`games/`](games). They are Casio BASIC programs (`.G1M`), so they run on the original calculator OS.

**Status:** the whole collection was transferred and works on a real fx-9750GII.

## Get the files

```sh
git clone --recurse-submodules https://github.com/matsdah/casio-fx9750gii-games.git
```

GitHub's "Download ZIP" button leaves submodules out. If you use it, download the games from [jeb5's repository](https://github.com/jeb5/Casio-Calculator-FX9860-Apps) instead.

You only need the `.G1M` files. The `.txt` files are readable source code.

## Games

| Game | Files to transfer | Controls |
|---|---|---|
| Snake | `SNEK` | Arrows move, `SHIFT` boosts |
| Minesweeper | `MINESWPR` | Arrows move, `ALPHA` digs, `SHIFT` flags |
| Othello | `OTHELLO` | Arrows move, `EXE` or `ALPHA` places, `MENU` skips a turn, `EXIT` ends |
| Connect Four (2 players) | `CONNECT4`, `PICT7`, `PICT8` | Left/right move, `EXE` drops, `MENU` toggles the guide, `EXIT` quits |

## Extras

| Program | Files to transfer | What it does |
|---|---|---|
| Sudoku Solver | `SUDOKU` | Solves a board by brute force (slowly) |
| Canvas | `CANVAS`, `CANVAIMG`, `-CNVSDRW` | Text drawing |
| 10 Print | `10PRINT` | Draws a maze-like pattern |
| DVD Logo | `DVD LOGO` | Bouncing logo |
| Fake Reset | `FKRESET`, `PICT17` to `PICT20` | Imitates the reset screen |
| Show Key | `SHOWKEY` | Shows the code of the pressed key |

All the `.G1M` files together take about 26 KB of the calculator's 62 KB.

- The `PICT` files use picture slots 7, 8 and 17 to 20. Back up anything saved there first.
- Programs appear locked to prevent accidental edits. The password is `LOCK`.

## Guides

- [Install the games](docs/install.md)
- [Windows 11: `CESG64.sys` is blocked](docs/windows-11-driver.md)
- [Other games, Doom, and project ideas](docs/more-ideas.md)

## Credits

The games are by [jeb5](https://github.com/jeb5). That repository has no licence file, so its files are linked, not copied.
