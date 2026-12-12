# Created and owned by Shoukhin.
from typing import Any
from pathlib import Path
import argparse
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
import core
READ=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
def make_server(volume:Path):
    if not volume.is_dir():raise ValueError("volume directory must exist")
    mcp=MCPServer("unlimitedbd-system-control-mcp",version="0.1.0",instructions="Local read-only diagnostics. No command or write capabilities.")
    @mcp.tool(annotations=READ,structured_output=True)
    def read_cpu_status()->dict[str,Any]:
        """Return operating system family, logical CPU count and available load averages."""
        return core.cpu_status()
    @mcp.tool(annotations=READ,structured_output=True)
    def read_memory_status()->dict[str,Any]:
        """Return physical memory total and available bytes, or unsupported status."""
        return core.memory_status()
    @mcp.tool(annotations=READ,structured_output=True)
    def read_volume_capacity()->dict[str,Any]:
        """Return capacity for the fixed operator-selected startup volume."""
        return core.volume_status(volume)
    return mcp
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--volume",required=True);a=p.parse_args()
    try:server=make_server(Path(a.volume).resolve(strict=True))
    except (OSError,ValueError):p.error("select an existing trusted local directory")
    server.run(transport="stdio")
