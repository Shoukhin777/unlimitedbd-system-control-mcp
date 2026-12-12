# Created and owned by Shoukhin.
"""Local, narrowly scoped, read-only diagnostics."""
import ctypes,os,platform,shutil,math
from pathlib import Path

def cpu_status():
    count=os.cpu_count()
    try:
        load=os.getloadavg()
        load=list(load) if len(load)==3 and all(math.isfinite(x) and x>=0 for x in load) else None
    except (AttributeError,OSError):load=None
    return {"os_family":platform.system(),"logical_cpu_count":count,"load_average":load}
def parse_linux_memory(text):
    if not isinstance(text,str) or len(text)>131072:raise ValueError("memory inventory too large")
    values={}
    for line in text.splitlines():
        k,sep,v=line.partition(":")
        if k not in ("MemTotal","MemAvailable"):continue
        fields=v.split()
        if not sep or k in values or len(fields)!=2 or fields[1]!="kB" or not fields[0].isascii() or not fields[0].isdecimal() or len(fields[0])>16:raise ValueError("invalid memory field")
        values[k]=int(fields[0])*1024
    total=values.get("MemTotal");available=values.get("MemAvailable")
    if not total or available is None or available>total:raise ValueError("incomplete memory fields")
    return {"supported":True,"total_bytes":total,"available_bytes":available}
def windows_memory():
    class Status(ctypes.Structure):
        _fields_=[("length",ctypes.c_ulong),("load",ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in ("total_phys","avail_phys","total_page","avail_page","total_virtual","avail_virtual","avail_extended")]
    s=Status();s.length=ctypes.sizeof(s)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)):raise OSError("memory query failed")
    if not s.total_phys or s.avail_phys>s.total_phys:raise ValueError("invalid memory result")
    return {"supported":True,"total_bytes":s.total_phys,"available_bytes":s.avail_phys}
def memory_status():
    try:
        name=platform.system()
        if name=="Linux":
            with Path("/proc/meminfo").open("rb") as f:b=f.read(131073)
            return parse_linux_memory(b.decode("ascii"))
        if name=="Windows":return windows_memory()
    except (OSError,ValueError,UnicodeError,AttributeError):
        return {"supported":False,"reason":"memory_source_unavailable"}
    return {"supported":False,"reason":"unsupported_os"}
def volume_status(root):
    usage=shutil.disk_usage(root)
    return {"total_bytes":usage.total,"used_bytes":usage.used,"free_bytes":usage.free}
