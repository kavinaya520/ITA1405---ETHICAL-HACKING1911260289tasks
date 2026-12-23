#!/usr/bin/env python3
"""Conservative Nmap inventory for an explicitly authorized private lab only."""
import argparse, ipaddress, pathlib, shutil, subprocess, sys
from datetime import datetime

def main():
    p = argparse.ArgumentParser(description="Inventory services in an authorized private lab subnet.")
    p.add_argument("--scope", required=True, help="Exact private lab CIDR from your RoE, e.g. 192.168.56.0/24")
    p.add_argument("--out", default="results", help="Output directory")
    args = p.parse_args()
    try:
        net = ipaddress.ip_network(args.scope, strict=False)
    except ValueError as exc:
        sys.exit(f"Invalid network: {exc}")
    if net.version != 4 or not net.is_private or net.is_loopback or net.is_link_local:
        sys.exit("Blocked: scope must be a private, non-loopback IPv4 lab range.")
    if net.num_addresses > 256:
        sys.exit("Blocked: use a lab subnet of 256 addresses or fewer.")
    if shutil.which("nmap") is None:
        sys.exit("Nmap was not found. Install it in your lab assessment VM.")
    print(f"Requested scope: {net}")
    print("Confirm that every address belongs to your own isolated lab and is listed in your RoE.")
    if input("Type LAB-OWNED to continue: ").strip() != "LAB-OWNED":
        sys.exit("Cancelled.")
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = out / f"inventory_{stamp}"
    cmd = ["nmap", "-sV", "--version-light", "--top-ports", "100", "-T2",
           "-oN", str(base)+".txt", "-oX", str(base)+".xml", str(net)]
    print("Running conservative service inventory. No exploit/vulnerability scripts are enabled.")
    result = subprocess.run(cmd, check=False)
    print(f"Finished with exit code {result.returncode}. Review output manually.")
    print(f"Text: {base}.txt")
    print(f"XML:  {base}.xml")
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
