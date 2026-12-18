# Contributing

Merci de contribuer / Contributions welcome.

- Describe the game version, mission, room and reproduction steps when reporting a remaining spider or installer problem. Mention whether other mods modify the same archive.
- Do not upload game archives, original models, textures, save files, or `.arachno-backup` files. For screenshots of original spiders, use a collapsed section in issue descriptions.
- Keep patches reversible and verify model hashes before writing. Run `python -m unittest -v test_installer` and `build.ps1` on Windows for installer changes.
- Test candidate model changes on a separate local copy first. State clearly which checks were automated and which scenarios were verified in game.
- Describe significant AI assistance when submitting a contribution.
- Original contributions submitted for inclusion are offered under the project’s CC0 dedication, to the extent of your rights.

## Preview generation

Requires Pillow (`python -m pip install Pillow`) in a development environment and a local **original** archive or original backup. No game files are downloaded or distributed by the tool.

```powershell
python tools/render_previews.py --archive "C:\path\to\dmc1-0.nbz.arachno-backup"
```

The tool reads the two hash-checked models and renders static meshes with a simple camera. It does not apply game textures, skeletal animations or game lighting. The display colors are illustrative.
