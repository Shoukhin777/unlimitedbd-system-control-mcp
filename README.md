# UnlimitedBD System Control MCP

Created and owned by Shoukhin.

Provide a deliberately read-only local system diagnostics MCP server with bounded CPU, memory and explicitly selected volume capacity reporting.

## Install and use

Use a new Python virtual environment and install the pinned official MCP SDK using `python -m pip install -r requirements.txt`. Launch from an MCP host that supports local stdio subprocesses. Set the host command to the environment Python interpreter, with the absolute server.py path as an argument. Add --volume and an existing trusted directory chosen by the operator. The server speaks MCP on stdout; it is not an interactive shell. No HTTP listener is started.

```sh
python server.py --volume .
```

## MCP tools

- `read_cpu_status`: example arguments `{}`
- `read_memory_status`: example arguments `{}`
- `read_volume_capacity`: example arguments `{}`

## Testing

`python -m unittest -v` runs core and actual subprocess MCP client tests; protocol tests are skipped if the SDK is not installed. Install the pinned dependency for complete verification.

## AI integration

Input: Operator chooses a trusted local directory with --volume at startup. No tool accepts paths, commands, credentials or host destinations.

Output: OS family, logical CPU count, available load average when supported, physical memory where supported, and capacity/free bytes for the selected volume.

Limitations: Read-only v0.1 scope; no remote desktop, command execution, process listing, process termination, reboot, privileged actions or device configuration. Windows physical-memory readings are via GlobalMemoryStatusEx; Linux uses fixed procfs. No host names, serial numbers, paths or user identities returned. Stdio only.

Read-only tool annotations are informational; trust and authorization are the operator’s responsibility. Use only authorized data and trusted local clients. No ChatGPT or Claude connection has been provisioned by this package.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Mcp #SystemMonitoring #Linux #Windows #Nas #Diagnostics #Python #UnlimitedbdLabs #Automation #OpenSource

## License

MIT. See LICENSE. The MCP SDK is installed separately and retains its own license.
