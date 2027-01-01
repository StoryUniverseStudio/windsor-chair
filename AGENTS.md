# Windsor chair: notes for AI agents

An adjustable bow-back Windsor chair for Blender, painted green, in the American style of about 1800. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Windsor chair.json` | The recipe: every setting, part and position. **This is the master** |
| `Windsor chair.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Windsor chair`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, under the middle of the seat. Z is up.
- **Places for a person:** `sitting place` is where the back of the hips goes, on top of the seat, and `seat front` is its front edge. Both follow the seat height. In a recipe, put a person on `sitting place`.
- **The front faces -Y.**
- **Objects:** `Windsor chair, <piece>`. For example, `Windsor chair, front left leg` and `Windsor chair, spindle 5`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The curves are hidden on purpose.** The turned pieces in the adjustable file are made from them, so don't delete them. Ready-made versions don't have them.
- **The number of spindles isn't a control.** To change it, edit the spindles in the recipe.
- **The spindles follow the seat's outline by numbers in the recipe.** If [Chair seat](https://github.com/StoryUniverseStudio/chair-seat) changes shape, they have to change too, or they will miss it.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Windsor chair.json`, then follow the shared guide. Try the settings at both ends of their ranges, and look for gaps and collisions.
