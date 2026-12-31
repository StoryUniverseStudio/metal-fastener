# Metal fastener

One adjustable nail, rivet or stud for Blender. It's a shaft with two ends, and you choose what each end is.

![Rose-head nails holding straps to an oak block, with loose nails and rivets in front](images/preview.jpg)

- **Real geometry:** hammered heads, tapered shafts, points and rust pits are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **Endless variations:** every Seed number gives a different one
- **CC0:** free for anything, with no credit needed

## Quick start

1. **For an adjustable one,** open `Metal fastener.blend`, or append the **Metal fastener** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
2. **For a common size,** use the settings under [Common sizes](#common-sizes).
3. Replace the placeholder **Metal** material with [Forged iron](https://github.com/StoryUniverseStudio/forged-iron), which is what the pictures here show, or with your own.

The origin is under End 1, so it sits straight on a surface or in a hole, with the shaft pointing down. Made and tested in Blender 5.3. Older versions haven't been tested.

## Two ends, many fasteners

![Three nails, a clenched nail, two rivets and a stud](images/kinds.jpg)

| To make | End 1 | End 2 |
|---|---|---|
| A nail | Rose, Flat or T-head | Point |
| A clenched nail, hammered over on the inside | Rose | Clenched |
| A rivet | Domed | Domed |
| A boat or cart rivet | Domed | Domed, with a washer |
| Just the visible part, to keep scenes light | Any head | None, with a short Length |

For rivets, set Shaft shape to Round and Taper to 0.

![Rose, flat, domed, T-head and countersunk heads](images/heads.jpg)

## Settings

| Setting | What it does |
|---|---|
| Length | From under End 1 to under End 2, or to the tip of a point. For a rivet, the thickness of what it holds |
| Shaft width, Shaft shape | Square like old nails, or Round |
| Taper | How much thinner it gets towards End 2 |
| Bend | For old, pulled nails |
| End 1, End 2 | Rose, Flat, Domed, T-head, Countersunk, Point or None. End 2 can also be Clenched |
| Size 1, Size 2 | Head diameter, or the length of a clenched tail |
| Height 1, Height 2 | Head height, or the length of a point |
| Washer 1, Washer 2 | A washer under that head |
| Washer size, Washer thickness | For both washers |
| Seed | A different one for each number |
| Unevenness | Heads slightly out of round |
| Hammer marks | Small, shallow dents |
| Edge wear | Brighter, rubbed edges |
| Pitting | Small rust pits. Hero only |
| Metal | The material |
| Detail | Hero, Standard or Background |

![A bent, battered nail behind a clean one](images/finish.jpg)

At the back, Unevenness, Hammer marks and Pitting are at 1, with some Bend. At the front, they're at 0.

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "rose-head-nail-50:Hero"
```

| Fastener | Length | Shaft |
|---|---|---|
| Rose-head nail 50 | 50 mm | 4 mm square |
| Rose-head nail 100 | 100 mm | 6 mm square |
| Floor nail 65 (T-head) | 65 mm | 4.5 mm square |
| Clenched nail 30 | Holds 30 mm | 4 mm square |
| Domed rivet 10 | Holds 10 mm | 4 mm round |
| Domed rivet 20 | Holds 20 mm | 8 mm round |
| Washer rivet 20 | Holds 20 mm | 6 mm round |
| Rose-head stud | Head only | 4 mm square |

Names, sizes and origins match at every level, so you can swap one level for another. There are no screws or threaded bolts.

## Detail levels

![Hero, Standard and Background versions of a nail, a clenched nail and a rivet](images/detail-levels.jpg)

| Level | Faces on Rose-head nail 50 |
||---|---|
| Hero | About 9,300 |
| Standard | About 270 |
| Background | 48 |

![Close-up of a rose head at Hero detail](images/close-up.jpg)

## Using your own metal

- The UV map is called `UVMap`. One UV unit is 1 metre.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for rust pits.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The pictures use [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), made from the textures below with their colours adjusted. The block is a [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) and the straps are [Metal straps](https://github.com/StoryUniverseStudio/metal-strap).

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron, in the pictures | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Oak, in the first picture | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Oak ends, in the first picture | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.0.3:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.2:** adds asset.json, which lists the version and what this needs
- **1.0.1:** the underside of a head no longer pokes past its rim above a wide, square shaft
- **1.0.0:** first version
