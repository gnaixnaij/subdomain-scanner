# subdomain-scanner

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.6+-3776AB?logo=python&logoColor=white)](https://python.org)

DNS-based subdomain enumeration tool. Uses `dig` to resolve subdomains against a target domain.

## Usage

```bash
# Quick scan with built-in wordlist
./subdomain_scanner.py example.com

# Use custom wordlist
./subdomain_scanner.py example.com -w subdomains.txt

# Use specific DNS resolver
./subdomain_scanner.py example.com -r 8.8.8.8

# Save results
./subdomain_scanner.py example.com -o results.csv
```

## Requirements

- Python 3.6+
- `dig` (dnsutils / bind-utils)

## License

MIT
