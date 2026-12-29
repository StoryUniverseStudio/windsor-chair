# Windsor chair

An adjustable bow-back Windsor chair for Blender, painted green, in the American style of about 1800.

![The chair](images/preview.jpg)

- **18 separate pieces:** seat, bow, nine spindles, four legs and three stretchers
- **Real joints:** every leg and spindle reaches into the seat, whatever the size
- **Level feet:** the slanted legs are cut flat where they meet the floor
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/windsor-chair
python3 asset-format/asset_tool.py fetch windsor-chair
```

Then append the collection **Windsor chair** from the file you need:

| File | For | Faces |
|---|---|---|
| `Windsor chair - Hero.blend` | Close-ups | 1,334,010 |
| `Windsor chair - Standard.blend` | Normal shots | 40,802 |
| `Windsor chair - Background.blend` | Filling a scene | 2,672 |
| `Windsor chair.blend` | Changing its size and shape | |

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

## Getting the big files

`Windsor chair - Hero.blend` (52 MB) is attached to the [release](https://github.com/StoryUniverseStudio/windsor-chair/releases), and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch windsor-chair`. It downloads the file and checks it.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Windsor chair - Hero.blend`), and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch windsor-chair --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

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

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version
