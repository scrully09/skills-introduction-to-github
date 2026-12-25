# Stalkthulhu vs. Captain Colander (3D one-shot)

A 16-second original cartoon made entirely with code: one shot, no cuts.

- `main.js`: the city, characters, movement, and camera path
- `snd.py`: thunder, roars, explosions, and drums
- `shoot.cjs`: saves the frames
- `build.sh`: runs everything and makes `stalkthulhu-3d.mp4`

Needs Node.js, Python with numpy, ffmpeg, and Playwright's Chromium.

The narrator's voice files are not included. To add them, put `l1.mp3`, `l4.mp3`, `l5.mp3`, and `l6.mp3` in a `voice` folder. Without them the video is made with no narrator.

To change next: less toylike characters, more tentacle-like monster legs, and a slower big hit.
