---
name: unreal-mcp
description: "Use for live Unreal Editor inspection, edits and execution over MCP. Recognize .uproject files, Content Browser, Outliner, PlayerStart, UE C++ types and macros, and assets such as BP_, WBP_, PCG_, M_, MI_, NS_, CR_, SK_, SM_ and ABP_. Covers actors, levels, Blueprints, Widgets, PCG, Behavior Trees, State Trees, materials, meshes, animation, Niagara, Sequencer, Control Rig, GAS, automation and compilation. Installed plugins such as BitConstructor can register toolsets and Agent Skills alongside Epic's. Skip conceptual and documentation-only requests."
---

# Unreal MCP

Use the running editor's tools to inspect and change the user's project. Epic's connection can appear as `unreal-mcp` or `unreal-mcp-proxy`. A plugin may also provide a direct MCP connection. Verify the intended editor and project with a read-only call on each route you need.

## Discover and dispatch tools

1. In Epic's default search mode, call `list_toolsets` to find the owner. If you already know the exact toolset name, go straight to `describe_toolset`.
2. Use `describe_toolset` to inspect the available operations and their schemas. Members of a toolset need not appear in the client's `tools/list`.
3. Invoke `call_tool` with the discovered `toolset_name`, short `tool_name` and matching `arguments`. Omit `toolset_name` only for tools registered directly on the server. Never dispatch `call_tool` to itself.

If search is disabled or a direct plugin connection advertises native tools, use client discovery and invoke the advertised tool with its schema. Direct BitConstructor MCP does not proxy Epic operations.

The same plugin operation may be available through both routes. Choose one for each operation; do not repeat a mutation through the other route because its response shape differs.

## Safety rules

- **Preserve recoverability.** Use an appropriate save, duplicate, or existing recovery point before bulk changes. Validate before saving intended changes. Avoid saves that would accept uncommitted drafts.
- **Wait for compilation.** Follow the project's build convention. Where Live Coding is appropriate and available, use `LiveCodingToolset.CompileLiveCoding` and wait for its result before dependent calls.
- **Control concurrent calls.** Serialize dependent calls and mutations affecting the same state. Only overlap independent work when supported. Request order does not guarantee completion order.
- **Read the result's contract.** Epic and plugin replies differ in shape. Not every successful tool has a success flag. Stop dependent work on errors, poll pending jobs through their advertised status operation and verify native state.
- **Mind PIE.** Check whether Play-in-Editor is active before editor-only operations. Return to editor mode when the task permits.

## Project skills

At the start of unfamiliar work, discover `AgentSkillToolset` and inspect its schema.

1. Use `ListSkills` through the discovered route to read the project's skill descriptions.
2. Use `GetSkills` with the relevant returned paths and follow the instructions. Retrieving a skill returns guidance to the caller without launching an agent.
3. If nothing matches, use the tool schemas above.

On a direct-only BitConstructor connection, use `resources/list` to discover `bitconstructor://guides/*` and `bitconstructor://index/*`. Use `resources/read` with the relevant returned URI.

## Reference files

- [Setup](references/setup.md) covers client configuration and the optional proxy.
- [Operations](references/operations.md) covers discovery, missing tools and connection recovery.
- [Live verification](references/live-verification.md) covers checking changes in the editor.

## Companion skills

- Use `create-toolset` to implement or extend editor tools.
- Use `unreal-skill` to author or review an Agent Skill.
