# Arachnophobia mode

A mod for **Devil May Cry 1 — Devil May Cry HD Collection**, on PC (Steam).
Version 0.1 · Created and developed by **TakuDev**.

[Français](README_FR.md) · [Overview](README.md) · [Downloads](https://github.com/jojo58fr/DMC1_Arachnophobia_Mode_0.1/releases/latest)

## What the mod does

Replaces a central part of the two targeted models with a red/orange sphere and hides the remaining mesh parts. Animations, attacks and collision data outside the mesh are unchanged.

TakuDev tested this version in game and confirmed that the replacement works. It does not remove every spider yet.

## Installation — no Python required

1. Close the game and its launcher.
2. Fully extract `Arachnophobia_mode_0.1_PC.zip` into a folder.
3. Open `Arachnophobia_mode.exe`. You do not need to install Python.
4. Select `EN` in the window. The installer searches Steam libraries for the game. If needed, click **Browse…** and select `data\dmc1\dmc1-0.nbz` inside the game folder.
5. Click **Check**, then **Install** and confirm. Wait for the completion message before starting the game.

Allow approximately three times the archive size in free disk space. If access is denied, close the installer, right-click it and select **Run as administrator**.

The installer checks model hashes, builds a temporary archive and verifies its integrity. It keeps the original beside the game archive as `dmc1-0.nbz.arachno-backup`. Keep this backup.

![Arachnophobia mode installer — English interface](docs/images/installer.png)

## Uninstalling and updating

Close the game, open the same installer, select the same archive, click **Restore** and confirm. The prototype 0.1 backup uses the same name and remains compatible if the models match.

If the mod is already installed, restore before reinstalling. If a game update or another mod changes the same models, restoration may be refused. Use Steam’s file integrity verification in that case; it may also remove other game modifications.

## Known limitations

- **Small spiders remain visible near the end of mission 2**, as reported by TakuDev. A fix is still pending; this version does not modify them.
- Cutscenes are unchanged. Original effects and attacks remain.
- The patch only targets `Emd/em00.emd` and `Emd/em001.emd` with recognized hashes. Compatibility with other game versions is not guaranteed.

## Credits

**TakuDev** — mod creation, development and in-game testing.
Devil May Cry and its assets belong to their respective rights holders. Unofficial mod. No original game files are included in this package.

## Source and build

Sources are kept in the development folder. `installer.py` contains the reversible patch engine; `installer_gui.py` provides the FR/EN window; `patch.json` contains the replacement operations.
To rebuild the package on Windows, run `build.ps1` with Python 3.10 or later installed on the development machine. The script creates a local build environment and uses PyInstaller. Python is only needed for development/building, not for the PC release.
Detailed engine messages remain in French, including when using the English interface.

## Model previews

See the [original and replacement model previews](README.md#aperçus--previews). They come from the actual local meshes: untextured, unanimated renders, not in-game screenshots. Pose, lighting and in-game color may differ.

## AI transparency

The LLM agent **ChatGPT 6.1 Sol** helped TakuDev quickly understand the game’s structure and locate the 3D spider models so that replacement models could be integrated. The agent also helped prepare the installer, tests, previews, documentation and repository. TakuDev leads the project and performed the in-game tests.

Full disclosure: [AI_DISCLOSURE.md](AI_DISCLOSURE.md).

## License

TakuDev’s original contributions are dedicated under **CC0 1.0 Universal**: see [LICENSE](LICENSE). This dedication does not apply to game assets, models, screenshots or trademarks, or to third-party components bundled in the executable. See [NOTICE.md](NOTICE.md).
