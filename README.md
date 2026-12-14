# .bgsb brand

Logo and brand assets for the `.bgsb` organization.

<img src="png/logo-512.png" alt=".bgsb logo" width="256">

## Colors

| Name | Hex |
|---|---|
| Mustard | `#E1AD01` |
| Black | `#000000` |

## Font

Space Mono Bold. The license is the SIL Open Font License (`fonts/OFL.txt`).

## Files

| File | Use |
|---|---|
| `logo-square.svg` | Avatars and app icons |
| `logo-banner.svg` | Banners, 2:1 |
| `wordmark.svg` | Text logo with a transparent background |
| `png/logo-*.png` | Square logo at 1024, 512, 256 and 64 px |
| `png/social-preview-1280x640.png` | GitHub social preview |
| `png/wordmark-transparent.png` | Text logo with a transparent background |
| `favicon.ico` | Website icon |

## Make the SVG files again

1. Install fontTools: `pip install fonttools`.
2. Run: `python generate.py fonts/SpaceMono-Bold.ttf .`
3. Make the PNG files with `rsvg-convert`, for example: `rsvg-convert -w 512 -h 512 logo-square.svg -o png/logo-512.png`
