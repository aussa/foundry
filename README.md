<p align="center">
  <img src="assets/banner.jpg" alt="foundry">
</p>

> Disclaimer: This library is AI-generated and intended for AI-assisted 3D asset creation.

Shareable 3D assets for J3D/GX game mods. Models reference local game textures at runtime via `TEX1` splicing, so no copyrighted textures or game files are stored here.

## Asset Layout

Each asset folder (`food/banana/`, `props/vase/`) contains:

- `build.py`: build script (`blender-cli` and `export_bmd`)
- `<name>.glb`: mesh, UVs, and 4x4 placeholder textures
- `<name>.bmd`: J3D model with `TEX1` stripped to a 4x4 I4 dummy
- `<name>.tex.json`: donor texture map `(archive, bmd, tex_name)` resolved from the user's local install, with an optional 4th value: the texture's index in `bmd`, for names used twice

Splicing donor `TEX1` bytes at runtime keeps the original GX texture hash, so HD texture packs continue to work.

## Scale, Pivots, and Budgets

Measured from 2,546 Object `.bmd`/`.bdl` models (full table in `tp-props.csv`):

- **Units**: `1 unit = 1 cm` (`100 units = 1 m`). Model in meters in Blender and pass `size_units` to `export_bmd`.
- **Axes**: J3D and glTF are Y-up; Blender is Z-up (converted on glTF export).
- **Origin**: Place resting props at `min_y = 0` (bottom pivot).
- **Vertex attributes**: Normals on 99.1% of models, vertex colors on 31.5%.

| Tier | Max Dim (cm) | Median Verts (P25-P75) | Mats | Tex | Typical Max Tex |
|---|---:|---:|---:|---:|---:|
| tiny | < 25 | 139 (48-295) | 1 | 2 | 64px |
| small | 25-80 | 136 (57-277) | 1 | 1 | 128px |
| medium | 80-250 | 348 (110-1017) | 2 | 3 | 256px |
| large | > 250 | 196 (64-693) | 2 | 2 | 256px |

Reference props:

| Prop | Source | Size X x Y x Z (cm) | Pivot | Verts |
|---|---|---:|---|---:|
| Bottle | `AlAnm.arc / al_bottle.bmd` | 17.8 x 33.3 x 17.8 | offset | 159 |
| Red Potion | `O_mD_red.arc / o_md_red.bmd` | 41.2 x 53.2 x 31.2 | bottom | 152 |
| Soup | `SnowSoup.arc / y3rdsoup.bmd` | 215.8 x 70.4 x 215.8 | offset | 96 |
| Barrel | `HBarrel.arc / ytaru.bmd` | 313.3 x 225.2 x 302.8 | bottom | 224 |

## Tools

- `tools/blender-cli`, `tools/distillery`: git submodules for headless Blender modeling and J3D/GX conversion.
- `tools/find_texture.py`: queries `texture-index.csv` by category, color, surface, pattern, tag, or tileability. Use `--sheet` to render a local contact sheet in `.local_preview/`.
- `tools/preview_glb.py`: builds a local textured GLB in `.local_preview/` (gitignored) from `<name>.glb` and `<name>.tex.json`.
- `tools/check_donors.py`: checks that each donor in the `.tex.json` files (all, or the ones given) has pixels in the local game files and names only one texture.

## Building and Previewing

Build `tools/distillery` once:

```sh
cmake -S tools/distillery -B tools/distillery/build && cmake --build tools/distillery/build --target distill
```

Build and preview an asset:

```sh
python3 props/vase/build.py
python3 tools/preview_glb.py props/vase/vase.glb --game-res /path/to/game_data/files/res
python3 tools/find_texture.py --category metal --color yellow --sheet --game-res /path/to/game_data/files/res
```

Set `GAME_RES=/path/to/game_data/files/res` to avoid passing `--game-res` on each command.
