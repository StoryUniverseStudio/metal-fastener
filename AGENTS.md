# Metal fastener: notes for AI agents

One adjustable fastener with a shaft and two ends, which covers nails, rivets and studs. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Metal fastener.blend` | The adjustable model. The node group is called `Metal fastener` |
| `asset.json` | The version. It needs no other repositories. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Metal fastener.blend", link=False) as (src, dst):
    dst.node_groups = ["Metal fastener"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Metal fastener", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Length": 0.03, "End 2": "Clenched", "Size 2": 0.016}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** on the shaft's centre line, under End 1. The surface it sits on is Z = 0, and the shaft goes down along -Z.
- **Materials:** one slot, `Metal`. The files hold plain placeholders on purpose. The shape never includes a finish. [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) is made to go with it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.
- **Attributes:** `wear` for rubbed edges and `cavity` for rust pits, both on points.
- **Length** runs from under End 1 to under End 2, or to the tip of a point. A clenched tail is extra, and Size 2 is its length.
- **For scenes with many nails,** set End 2 to None with a short Length. The hidden shaft goes, and it stays light.
- **It fits [Metal strap](https://github.com/StoryUniverseStudio/metal-strap).** Put the origin at the hole, on the strap's outer face. A default nail suits the default 5 mm hole.
- **No screws or bolts.** Threads belong in a separate model.

## Change it

The script is `metal-fastener/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
