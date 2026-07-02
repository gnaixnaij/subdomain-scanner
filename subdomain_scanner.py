#!/usr/bin/env python3
"""Subdomain scanner — DNS brute force enumeration."""

import subprocess
import sys
import argparse
import shutil
from pathlib import Path

VERSION = "1.0.0"

BANNER = f"""
╔══════════════════════════════════════╗
║     subdomain-scanner v{VERSION}        ║
║  DNS-based subdomain enumeration    ║
╚══════════════════════════════════════╝
"""


def check_deps():
    for cmd in ["dig", "host"]:
        if not shutil.which(cmd):
            print(f"[-] {cmd} not found. Install dnsutils/bind-utils.")
            sys.exit(1)


def resolve(subdomain, domain, resolver=None):
    fqdn = f"{subdomain}.{domain}"
    cmd = ["dig", "+short", fqdn]
    if resolver:
        cmd += [f"@{resolver}"]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        output = r.stdout.strip()
        if output and not output.startswith(";;"):
            ips = [l for l in output.split("\n") if l and not l.startswith(";")]
            if ips:
                return fqdn, ips[0]
    except subprocess.TimeoutExpired:
        pass
    return None, None


def main():
    print(BANNER)
    check_deps()

    parser = argparse.ArgumentParser(
        description="DNS brute force subdomain enumeration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("domain", help="Target domain (e.g., example.com)")
    parser.add_argument("-w", "--wordlist", help="Subdomain wordlist file")
    parser.add_argument("-r", "--resolver", help="Custom DNS resolver IP")
    parser.add_argument("-t", "--threads", type=int, default=10, help="Concurrency (default: 10)")
    parser.add_argument("-o", "--output", help="Save results to file")
    parser.add_argument("--version", action="store_true", help="Show version")
    args = parser.parse_args()

    if args.version:
        print(f"subdomain-scanner v{VERSION}")
        sys.exit(0)

    # Use built-in wordlist if none provided
    wordlist = args.wordlist
    if not wordlist:
        default_words = [
            "www", "mail", "admin", "blog", "dev", "api", "app", "test",
            "vpn", "remote", "webmail", "portal", "cms", "wiki", "demo",
            "shop", "ftp", "ssh", "git", "jenkins", "jira", "confluence",
            "ns1", "ns2", "mx", "smtp", "pop3", "imap", "cloud", "cdn",
            "status", "support", "help", "docs", "forum", "community",
            "download", "files", "static", "assets", "img", "css", "js",
            "backup", "monitor", "logs", "tracking", "analytics", "staging",
        ]
        words = default_words
        print(f"[*] Using default wordlist ({len(words)} entries)")
    else:
        with open(args.wordlist) as f:
            words = [l.strip() for l in f if l.strip()]
        print(f"[*] Loaded {len(words)} subdomains from {args.wordlist}")

    print(f"[*] Target: {args.domain}")
    if args.resolver:
        print(f"[*] Resolver: {args.resolver}")
    print()

    found = []
    for i, sub in enumerate(words):
        fqdn, ip = resolve(sub, args.domain, args.resolver)
        if fqdn:
            print(f"  [+] {fqdn:40s} {ip}")
            found.append((fqdn, ip))

    print()
    print(f"[+] Found {len(found)} subdomains")
    for fqdn, ip in found:
        print(f"  {fqdn:40s} {ip}")

    if args.output:
        with open(args.output, "w") as f:
            for fqdn, ip in found:
                f.write(f"{fqdn},{ip}\n")
        print(f"\n[+] Results saved to {args.output}")


if __name__ == "__main__":
    main()
