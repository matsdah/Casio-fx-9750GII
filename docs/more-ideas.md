# Other games, Doom, and project ideas

Nothing on this page has been tested on this calculator.

## Is there a Doom port?

No working one was found for the fx-9750GII (checked December 2026). The closest is [CasioDoom](https://github.com/aurasscz/CasioDoom), for the fx-9860GIII. Its page said it had not been run on real hardware, and its shareware data file takes 1.9 MB. The fx-9750GII has no storage memory, and the related fx-9860GII has 1.5 MB.

## More games

**Casio BASIC (`.g1m`), original OS**

- [MAGNUM's Casio Games](http://magnum-casio-games.blogspot.com/)
- [Planète Casio thread with a BASIC Tetris](https://www.planet-casio.com/Fr/forums/topic17141-1-tetris-or-any-game-that-works-with-fx-9750-giii.html)

**Add-ins (`.g1a`), only with the fx-9860GII OS**

Installing that OS is unofficial and can brick the calculator. You need the right version for your processor, SH3 or SH4. Exams may not allow a modified OS.

- [Gravity Duck and others](https://www.casiocalc.org/to/fsdisplay.php?cat2disp=FS.FX.9860G.casm)
- [Planète Casio's add-in list](https://www.planet-casio.com/Fr/programmes/trier_programmes.php?type=a7&calc=3) (in French)

## Games to write in Casio BASIC

BASIC is slow, the text screen is 21x7 characters, and it reads one key at a time.

- **Good fit:** 2048, Hangman, Mastermind, Simon, Blackjack, Battleship, Tic-tac-toe, a text adventure or small RPG
- **Possible, but basic:** a dodge or racing game, Sokoban, a maze, Flappy Bird, Tetris
- **Not realistic:** smooth platformers and 3D shooters

Programs can be typed straight in with **PRGM > NEW**, without a PC.

## Connect the calculator to Claude

The calculator can't do this alone. An ESP32 board would sit in between:

```text
calculator <-> 3-pin port (2.5 mm) <-> level shifter <-> ESP32 <-> Wi-Fi <-> Claude API
```

- The port runs at about 4.2 V and the ESP32 at 3.3 V. Connecting them directly could damage the board.
- `Send(` and `Receive(` are made for numbers, so text would probably have to be sent as numeric codes.
- The Claude API is paid by usage.

Related projects:

- [WolframCasio](https://github.com/Frazew/WolframCasio/wiki/The-FX-9750GII's-RS-232): an fx-9750GII connected to WolframAlpha
- [fxIP](https://kittenlabs.de/fxip/): a web server and IRC client on SH4 models
- [Casio data logger](https://github.com/MikeFentonNZ/Casio-calculator-datalogger-picaxe-esp-microbit-arduino): links Casio calculators to an ESP32 and other boards
