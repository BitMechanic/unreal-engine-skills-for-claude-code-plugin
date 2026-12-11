# Using BitConstructor with Epic

Discover the names in the connected editor. BitConstructor exposes the Modular toolset. Earlier installations may list TheConstructor and Dungeon. Use the identifiers and guide URIs returned by that installation.

## Read the installed guidance

The direct plugin MCP server supplies domain descriptions at initialization and workflow guides through `resources/list` and `resources/read`. Discover the available URIs, including `bitconstructor://guides/` and `bitconstructor://index/` on current installations. Read the getting-started guide and the domain guide for the work at hand. The patterns guide covers capture, reuse, import and batching.

These guides are maintained with the implementation. Keep API details there rather than copying a tool catalogue into this skill. If the connection or client does not expose resources, use its available schemas and relevant project instructions; do not invent a guide-reading tool or assume Epic's AgentSkillToolset contains these resources (the native skills below return their guide text, not MCP resources).

For gameplay Animation Blueprints, AnimGraphs, state machines, Chooser selection or Animation pattern reuse, discover Epic's native `ListSkills` and `GetSkills` operations. Select the installed Animation Authoring skill by its returned description and path, then read it before loading detailed schemas. It serves the maintained Animation guide; retrieval does not search or import the pattern library. If the skill is absent or filtered out, use the Animation guide/resource route above and the discovered tool schemas.

For StateTree assets (states, tasks and conditions, transitions, parameters and bindings), discover the same native operations and select the installed StateTree Authoring skill by its returned description and path, then read it before loading detailed schemas. It serves the maintained StateTree guide. Inspect results with Epic StateTreeTools; attaching a tree to a controller or running it is separate work. If the skill is absent or filtered out, use the StateTree guide/resource route above and the discovered tool schemas.

For modular layouts, clusters, corridors, rooms, stairs and features, use `AgentSkillToolset` to discover and read the installed Modular Authoring skill, or read `bitconstructor://guides/modular` on the direct connection. The construction audit guide provides the checks for the completed stage.

For reusable prefabs, prepared assemblies/features, construction kits or content-plugin packaging, discover and retrieve the installed Prepared Content and Kit Authoring skill. Also load it when a user wants a dungeon made from an unfamiliar raw art pack, even if they never mention a kit. It serves `bitconstructor://guides/prepared-content`; use that resource as the fallback if native skill discovery is unavailable. If no compatible prepared kit exists, follow its "Prepare a construction kit from loose assets" section before applying that pack in Modular Construct. It covers the native kit asset, module preparation, required properties and packaging through existing tools. Sketching the layout does not require a finished kit, and creating an empty content plugin does not prepare one. Keep the detailed recipe in that served guide; retrieval itself creates nothing. Keep placement and generation with the relevant domain owner.

When adapting donor meshes in Blender, also read the native Kit Part Remodeling skill (`/Script/BitConstructor.BCKitRemodelingSkill` or `bitconstructor://guides/kit-remodeling`). Export the donor FBX and its `reference.json` for material, UV, lightmap and collision requirements. Use the Blender skill revision in the artist’s order.

## Take a stair from blockout to kit art

1. **Establish the walk in Mode 1.** Read the existing stair with `modular_describe_cluster_interior(action=authoring)`, then Preview `modular_sync_cluster_rooms` for its exact cluster and floor. For a converted corridor stairwell, use its `stairwell_cluster_id` and room `Stair`. Start or reuse the `procedural_blockout`. Set stair width, going, hand and landings in `room_settings[].stairwell_settings`. Inspect the upper opening, guard lines, doors and walkable route. Apply an approved change once and poll each returned operation ID before inspecting standing output.
2. **Choose the finish per part.** A procedural `Body` with kit rails and newels is mixed. A suitable untouched whole-stair prefab can supply the walking structure via `Stairs.PrefabClass` under `stock_kit_parts` on a two-stop, two-flight switchback. Where stock art misses the approved dimensions, use `kit_part_fitting` with authored pieces or remodel a donor to the ordered size. A stock walking prefab can take remodelled guards. Material alone leaves the blockout’s flat faces and square edges. Preserve the donor’s nosing, bevels, relief, UVs and materials.
3. **Hand the artist the actual order.** Once the stair has validated standing output, read the current sync Preview for its room key. Export with `modular_sync_cluster_rooms` using `cluster_id`, `preview=true`, `stair_order_room_key` and a fresh `stair_order_filename`. Supply the layout’s `root_ref` when needed. Send the returned path and SHA-256 through the native guide’s order bundler. The artist uses the pinned Blender guide in the brief and the donor export. Under `spline_spans_v1`, level and flight rails repeat between independent rigid newels at exposed ends and turns. Preserve the vendor infill. Take the post’s base and required height from `turning_points`.
4. **Verify what is installed.** On an unused kit copy, bind each return with its own `origin` (`stock_kit_part`, `remodelled_kit_part` or `procedural_template`). Preview the kit on the same room and inspect `guard_spans`, `guard_newels`, `guard_outstanding` and `architecture.stairwells[].construction_provenance`. After Apply and polling, read the stair’s `managed_rooms[].construction_provenance` with `modular_describe_cluster_interior(action=authoring)`. Report “fully kit-fitted” only when `stage=built` and `fully_kit_fitted=true`. State which roles are still procedural, stand-ins or unverified. Check the standing guards’ collision, the landing access and the Lit result at player height.

Use Epic `list_toolsets`, `describe_toolset` and `call_tool` with returned identifiers for the Animation, StateTree and Modular tools; ordinary K2 work remains with Epic BlueprintTools. Keep parameters and action lists in the served schemas and owner guide rather than duplicating them here.

## Choose the operation by capability

Epic and BitConstructor operate on native Unreal state. When the integration is enabled, Epic lists the installed `BitConstructor.<Category>` toolsets. The direct plugin connection also exposes its native tools and resources. Confirm that both connections target the same editor.

| Task | Starting point |
|---|---|
| Ordinary Blueprint or PCG graph creation/editing | Epic's native owner toolset. Discover node types, pins, properties, and argument shapes before building. |
| Asset lookup, duplication, saving, or generic UObject properties | Discover the corresponding Epic asset/object operation; use BitConstructor's domain lookup where it provides needed context. |
| Semantic context, focused analysis, capture/import, PCG cook/probe jobs, or modular room and stair workflows | Discover the relevant BitConstructor category and read its installed guide. |
| Animation, Control Rig, Material, Niagara, StateTree, or another overlapping domain | Read the relevant guide and compare the available operations. Choose by the required behavior, not just the vendor or domain name. |

Some ordinary BitConstructor Blueprint/PCG authoring endpoints have been retired in favor of Epic's native tools. Their absence is not a reason to recreate them, infer a renamed alias, or fall back immediately to unrestricted Python. Discover the owning operation first. Keep managed modular room changes with the domain workflow that owns synchronization and generation.

## Combine tools around the same native asset

1. Resolve the intended asset or actor and inspect the relevant context. Carry exact returned references and paths into subsequent operations; labels and short names may be ambiguous.
2. Use the native owner for the edit, with BitConstructor analysis or domain operations where the task needs them. Describe tools on both sides before assuming their reference representations are interchangeable. Reacquire references after operations that reconstruct objects.
3. Verify native state after the edit. Compile Blueprints when required by the operation sequence; PCG has no Blueprint compile step. Cooking or evaluating a graph and saving its asset are separate actions.

For example, editing a Blueprint can combine BitConstructor's semantic context with Epic's native graph edits, followed by Blueprint compilation, focused readback, and saving. A PCG task can combine native graph edits with BitConstructor's cook/probe workflow when generated output needs verification. A simple inspection does not require this full sequence.

## Recognize modular content in a level

When a selection reveals modular content, inspect its class and ownership. Current examples include `ABCModularLayoutActor`, `ABCModularClusterVolumeActor`, managed `ABCRoomActor` and `ABCStairwellActor` instances, and `ABCRoomFeature` actors. Managed rooms expose their layout root, cluster and room identity. Follow a feature’s `OwningRoom` to resolve its source.

Use `modular_describe_layout`, `modular_describe_cluster_volumes` and `modular_describe_cluster_interior` to identify the layout, cluster and interior. Read their served schemas and carry the returned identities into edits. Resolve a selected room or generated component back to its owner. Confirm visible geometry and traversability on the standing result.

Keep layout, cluster, room, doorway and managed generation changes in the Modular workflow. The retained Layout category compiles design input, queries plans/provenance and handles native plan or level-blueprint assets; Modular owns construction and live inspection. Use Epic's scene/object tools for ordinary level objects and the domain's supported presentation edits. Generic actor or generated-instance edits are not substitutes for updating authored modular state.

Room features are authored objects with explicit placement, not merely generated decoration. `modular_get_cluster_room` can return the synchronized `room_ref` and inspect owned features; use that room reference for room operations, not the cluster host. `room_read_floor_ascii` returns the floor boundary, usable-floor mask and live feature occupancy, with exact feature references and floor-local poses in its legend. Use the existing floor-feature tools to preview/apply precise placement, then read back the room.

For objects on a feature, discover its tagged authored surfaces with `feature_list_surfaces`, then use `feature_read_surface_ascii` and the existing surface-prop tools. Carry the exact feature/surface identities and their local coordinate frame into placement. Positioned props are authored records with native mesh components, not necessarily independent gameplay actors. Read ASCII alongside structured geometry and diagnostics; surface occupancy does not test external blockers or establish placement safety. These room and surface workflows do not require a PCG graph edit.

Use BitConstructor PCG tools when the question concerns graphs or generated output. `pcg_list_level_components` supplies exact actor/component references and graph assignments; multiple PCG components can exist on one actor. Use focused graph context, live generated-instance reads and retained execution reports as needed. Instance indices and generated component references can change after regeneration; mesh observations do not establish logical room membership or collision validity.

Modular-managed room components permit observation but refuse external in-place cook and cleanup. Do not bypass that ownership through another execution route. If a fresh diagnostic capture is needed, follow the installed PCG guide: enable inspection on the exact idle component, let the Modular owner generate, read the retained result, then release that inspection interest. Merely discovering or inspecting the actor does not require generation. The current room guard is not proof that every modular actor family has the same guard.

## Reuse, capture, and import

Before authoring reusable functionality from scratch, consider both suitable native project assets and the configured external pattern library. A project asset-registry search does not search the JSON library. Read the installed patterns guide and make a bounded metadata search by function and asset family; compare a few descriptions and prerequisites rather than loading every payload. If the library is unexpectedly empty, check its configured location before concluding that no examples exist. Do not assume a collection on disk is visible to the running editor.

For an independent copy already in the project, start with native asset duplication. For a selected external snapshot, import it, inspect the resulting native asset and decide whether to adapt it or copy useful logic through the owner's existing tools. Use the supported families reported by the guide; complete maps, arbitrary data assets and meshes are not automatically pattern types. Do not force a pattern import when native reuse or a small direct edit is simpler.

Native prepared kits can live in enabled content plugins as well as project content. Discover plugin content roots and search by the relevant asset or Blueprint parent class, then inspect the candidate's native configuration and preparation contract. A prepared placement surface or compatible wall assembly offers functionality that a loose mesh does not. Adapt existing assets first; create a content-only kit plugin when cross-project reuse warrants packaging its required content and declaring dependencies. Consult the Modular guide for kit and feature constraints.

Keep live asset paths, saved pattern IDs, imported destination paths, and pending job IDs distinct. A pattern read does not inspect later edits to its source. Import success does not prove dependency reconnection, compilation, or behavior. Follow the owner guide for required plugins/types, compatible dependency bindings, import hints, and explicit refresh after edits. Do not infer automatic dependency copying or animation retargeting.

## Programmatic batching, when useful

Epic's programmatic executor can combine registered Epic and BitConstructor operations in a finite script when that reduces repeated calls or large intermediate results. Discover its execution-environment tool and read the current contract before writing the script. The installed patterns guide describes the BitConstructor result and error conventions.

Use separate tool calls for simple work. In a script, preserve the distinction between errors and pending jobs, return only the useful result, and stop dependent mutations on failure. There is no automatic batch rollback; inspect partial state before retrying. A tool deliberately excluded from the Epic adapter is not made available by batching, and another connection must not be used to circumvent a permission refusal.
