# Verifying changes in a live editor

Read this when you need to prove what an edit did to the real editor state: generated output, Undo/Redo, a cold reopen, or a check that runs without a person at the editor. Keep tool parameters in the guides the plugin serves; this page covers the harness around them.

## Work on a disposable copy

Never test against the map you are checking. Copy it first, and only edit and save the copy.

1. Hash the source map and the assets it uses before you start.
2. Register a scratch mount point, then save the loaded source under it and load the copy:

   ```python
   import unreal as u
   w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
   u.SystemLibrary.execute_console_command(w, 'PackageName.RegisterMountPoint /Scratch/ "<absolute scratch folder>/"')
   levels = u.EditorLoadingAndSavingUtils
   w = levels.load_map('<source map package>')
   assert levels.save_map(w, '/Scratch/copy')
   w = levels.load_map('/Scratch/copy')
   assert w.get_outermost().get_name() == '/Scratch/copy'
   ```

3. Before every mutation, assert that the loaded world is the copy.
4. At the end, hash the source files again. They must be unchanged.

## Run the editor without a person

For an automated check, launch one editor yourself and keep it for the whole check:

```text
UnrealEditor.exe <project>.uproject <startup map> -unattended -nop4 -nosplash -NullRHI -NoSound -NoLiveCoding -SCCProvider=None -abslog=<log path>
```

The MCP server must start with the editor (see [setup](setup.md)). Wait until a read-only call succeeds before sending anything else. Use only the installed binaries: do not compile while this editor is running. Run one editor per project at a time.

## Call the direct BitConstructor server without an MCP client

A script can call the direct server with JSON-RPC 2.0 over HTTP. Take the URL and the authorization header from the project's `.mcp.json`. The token comes from the environment variable that file names.

- Send `{"jsonrpc":"2.0","id":1,"method":"tools/list"}` first to confirm the connection and the installed tool names. Use `resources/read` to load the guides.
- Call a tool with `"method":"tools/call"` and `"params":{"name": <tool>, "arguments": {...}}`.
- The tool's own result is a JSON string in `result.content[0].text`. Parse it and check the fields its contract names. A successful HTTP response does not mean the operation succeeded.
- Read the token from the environment inside the script. Never print it, log it or write it to a file.
- Save every request and response pair, failed ones included. Name them in order.

## Undo and Redo

The direct server has no undo tool. Send the editor's transaction commands through `editor_execute_python`:

```python
import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
u.SystemLibrary.execute_console_command(w, 'TRANSACTION UNDO')   # or 'TRANSACTION REDO'
```

This has worked in a headless (`-NullRHI -unattended`) UE 5.8 editor. The plain console command `Undo` did nothing there, and `unreal.EditorTransactionLibrary` is not available in that build. The command returns no result, so read the state afterwards to confirm what it undid. One Undo reverts one transaction: count the mutations you made. Undo or Redo on a managed procedural or modular actor can start regeneration. Follow its domain guide's status check before reading output.

## Wait for generation to settle

A write can return before its generated output exists. After each mutation, poll the owning domain's status until it reports current output, following the domain guide's status check for the managed procedural or modular actor. Only then read the generated output. A busy or pending status is not a failure; record it and poll again.

## Measure the output

Compare generated output by what it is, not by count alone. Record the owner, mesh and exact world transform of every instance, then compare the sets before and after:

```python
import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
rows = []
for actor in u.GameplayStatics.get_all_actors_of_class(w, <owner class>):
    for comp in actor.get_components_by_class(u.InstancedStaticMeshComponent):
        for i in range(comp.get_instance_count()):
            t = comp.get_instance_transform(i, world_space=True)
            rows.append([actor.get_name(), comp.static_mesh.get_path_name(), t.export_text()])
```

Write the rows to a file rather than returning them through the call. Instance indices can change on regeneration, so never compare by index.

## Finish cleanly

- Close the editor you launched and confirm that no editor process remains.
- Record the final source hashes, the commands you ran, and anything you did not complete, with the reason.
- Keep the raw evidence. A summary is not a substitute for the responses it summarizes.
