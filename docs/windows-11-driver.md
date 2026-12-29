# Windows 11: `CESG64.sys` is blocked

Windows may show "This driver has been blocked: CESG64.sys does not meet the Windows driver policy" (*Este controlador se ha bloqueado*). FA-124 then can't connect.

`CESG64.sys` is Casio's USB driver. In April 2026, [Microsoft removed trust in kernel drivers signed under an old, retired program](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-driver-security-removing-trust-for-the-cross-signed-driver-pro/4504818). That is very likely the cause. Reinstalling FA-124 doesn't help.

## Option 1: use another PC

A Windows 10 PC, or one without that update, may still load the driver. This is the safest option.

## Option 2: allow the driver for one boot

> **Warning:** until you restart, Windows can load any unsigned driver. Don't install anything else or open untrusted files in that time.

1. Save your work. If BitLocker or device encryption is on, have your [recovery key](https://account.microsoft.com/devices/recoverykey) ready.
2. Hold `Shift` and click **Restart**.
3. Choose **Troubleshoot > Advanced options > Startup Settings > Restart**.
4. Press `7` or `F7` (Disable driver signature enforcement).
5. [Connect and transfer](install.md) all the games in one go.
6. **Restart normally** to turn the protection back on.

The games stay on the calculator. You have to repeat this to transfer more.

## Don't delete the policy files

Some forums suggest deleting Windows' driver policy files. [One user who did ended up with a PC that wouldn't boot](https://learn.microsoft.com/en-my/answers/questions/5924068/need-to-allow-a-blocked-driver).
