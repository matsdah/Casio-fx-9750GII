# Install the games

You need a Windows PC and a USB cable that carries data (some only charge).

## 1. Prepare the PC

1. Download [FA-124 version 2.04 from Casio](https://edu.casio.com/gb/forteachers/er/software/).
2. Install it **before** plugging in the calculator, and accept the USB driver if it asks.

Casio's manual lists support up to Windows 10. On Windows 11, see [the driver guide](windows-11-driver.md).

## 2. Connect

1. Plug the cable into the PC, then into the calculator. Use a port on the PC, not a hub.
2. If a pop-up appears, press `F1` (Data Transfer). If not, open **LINK** and press `F2` (RECV).
3. Wait for "Receiving...".
4. In FA-124, open **Tool > Model Type** and choose the option that includes **fx-9750GII**.
5. Open **Link > Communications**, choose **USB**, and click **Connect**.

## 3. Transfer

1. In the FA-124 window, right-click the memory image, choose **Import**, and pick a `.G1M` file.
2. Open the image and drag the program onto the Calculator window.
3. Click **Disconnect**.
4. On the calculator, open **PRGM**, select the game and press `EXE`.

## "A connection could not be established"

- Check that the calculator still says "Receiving...".
- In **LINK**, press `F4` (CABL) and choose **USB**, not 3PIN.
- Push the plug in firmly, or try another cable or port.
- Look for a Windows notice about `CESG64.sys`. If there is one, see [the driver guide](windows-11-driver.md).
