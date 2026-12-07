# shared-monitor-controls

Control one external monitor shared by two Macs, from the Mac menu bar.

- Make the monitor brighter or darker.
- Switch the monitor to the other Mac.

Each Mac controls the monitor only while the monitor shows that Mac's input.
Built and tested with an LG UltraWide monitor, a Mac mini on HDMI and a
MacBook Air on USB-C. It uses [m1ddc](https://github.com/waydabber/m1ddc),
which sends DDC/CI commands to the monitor through the video cable.

## Requirements

- Apple Silicon Macs (m1ddc works only on Apple Silicon).
- [Homebrew](https://brew.sh).
- A monitor that accepts DDC/CI commands. Most LG monitors do.
- Direct connections. DisplayLink docks do not pass DDC/CI commands.
  Some USB-C hubs also block them.

## Set up the monitor

1. Open the monitor's on-screen menu.
2. Turn off **Deep Sleep Mode** (on LG, under General).
3. Turn on **DDC/CI** if the menu has that setting.

## Install (on each Mac)

```sh
git clone https://github.com/ukogan/shared-monitor-controls.git
cd shared-monitor-controls
sh install.sh
```

The installer adds m1ddc if needed. It copies `lgctl` to `~/.local/bin` and
creates a config file at `~/.config/shared-monitor-controls/config`.

Test it while the monitor shows this Mac:

```sh
sh ~/.local/bin/lgctl down     # 25, then 1 on the next press
sh ~/.local/bin/lgctl up       # 100
sh ~/.local/bin/lgctl switch   # send the monitor to the other Mac
```

## Add the menu bar controls

1. Build the shortcuts:

   ```sh
   python3 build-shortcuts.py
   ```

2. Open the `build` folder. Double-click each `.shortcut` file and click
   **Add Shortcut**.
3. Run each shortcut once. If Shortcuts asks, allow scripts in Shortcuts
   Settings, Advanced.
4. Open Control Center and click **Edit Controls**. Search "Monitor" and drag
   the three shortcuts into the menu bar.
5. To change an icon, open the shortcut, click its icon, and choose a symbol.
   Suggestions: `sun.min`, `sun.max`, `display.2`.

If Shortcuts syncs through iCloud, the shortcuts also appear on your other
Mac. The menu bar layout does not sync. Add the controls on each Mac.

## Change the settings

Edit `~/.config/shared-monitor-controls/config`. You can change:

- The brightness levels for up and down.
- The input codes that `switch` sends.
- The role of the Mac. By default, a Mac with a battery is the laptop.
- The display, when more than one external monitor is attached.

## What we learned about LG monitors

- **A Mac can control the monitor only while the monitor shows its input.**
  The connection to the other input sleeps. The monitor ignores commands on it.
- **Use LG's own input codes.** The standard input codes did not switch
  reliably. LG's codes (m1ddc `input-alt`) worked:

  | Input | Code |
  |---|---|
  | DisplayPort 1 | 208 |
  | DisplayPort 2 | 209 |
  | HDMI 1 | 144 |
  | HDMI 2 | 145 |
  | USB-C / DisplayPort 3 | 210 |

- **Do not trust the input reading.** `m1ddc get input` returned 15 on every
  input.
- **Turn off Deep Sleep Mode.** With it on, commands can fail.

## Troubleshooting

- **"DDC communication failure: no valid reply"**: The monitor shows the other
  Mac, or Deep Sleep Mode is on, or a hub blocks DDC/CI.
- **A button does nothing on one Mac**: Run the installer again on that Mac.
  If you copy the files through iCloud Drive, the Mac can have an old copy.
  Check with `grep BRIGHT_HIGH ~/.local/bin/lgctl`.
- **Switch does nothing**: Find your ports in the monitor's input menu. Then
  set the matching codes in the config file.

## License

MIT. See [LICENSE](LICENSE).
