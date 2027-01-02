# Windsor chair

An adjustable bow-back Windsor chair for Blender, painted green, in the American style of about 1800.

![The chair](images/preview.jpg)

- **18 separate pieces:** seat, bow, nine spindles, four legs and three stretchers
- **Real joints:** every leg and spindle reaches into the seat, whatever the size
- **Level feet:** the slanted legs are cut flat where they meet the floor
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/windsor-chair
python3 asset-format/asset_tool.py fetch windsor-chair
```

Then link or append the **Windsor chair** collection from `Windsor chair.blend`. It has no scripts inside.

Move or turn it with the empty called **Windsor chair**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Windsor chair.blend`, select the empty called **Windsor chair**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Seat height | The top of the seat at its edge |
| Back height | From the seat to the top of the bow |
| Seat width | The legs and back follow |

**To change the colour,** swap the material for another from [Worn paint](https://github.com/StoryUniverseStudio/paint-worn).

The design is original, based on plain American furniture of about 1800. It isn't a copy of a real one. The usual height, 95 cm, and seat height, 44 cm, are close to chairs of that time in the collections of [Mount Vernon](https://emuseum.mountvernon.org/objects/3034/bowback-windsor-side-chair) and [Colonial Williamsburg](https://emuseum.history.org/objects/47214/side-chair-bowback-windsor).

![The seat and spindles](images/seat.jpg)

![From the side](images/side.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Seat | [Chair seat](https://github.com/StoryUniverseStudio/chair-seat) |
| Legs, spindles, stretchers and bow | [Turned part](https://github.com/StoryUniverseStudio/turned-part) |
| Paint | [Worn paint](https://github.com/StoryUniverseStudio/paint-worn) |
| Flat feet | [Level feet](https://github.com/StoryUniverseStudio/level-feet) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Windsor chair.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch windsor-chair --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "windsor-chair/Windsor chair.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Windsor chair:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 1,334,010 |
| Standard | Normal shots | 40,802 |
| Background | Filling a scene | 2,672 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.2.1:** now lists Worn paint 1.0.2. It looks and works the same as before
- **2.2.0:** [Human figure](https://github.com/StoryUniverseStudio/human-figure) can sit on it. It has two new places, `sitting place` and `seat front`. It looks and works the same as before
- **2.1.2:** a hidden guide line no longer shows when you link it into a scene. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Windsor chair.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0. The feet are now cut flat cleanly, without the thin lip they had
- **1.0.0:** first version
