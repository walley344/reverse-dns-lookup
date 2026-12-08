# Reverse DNS Lookup Tool

A lightweight Python command-line tool that queries PTR records for IPv4 and IPv6 addresses. It reports hostnames, TTL values, query response times, and DNS errors.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage and manual tests

```bash
python reverse_lookup.py 8.8.8.8
python reverse_lookup.py 2001:4860:4860::8888
python reverse_lookup.py 999.999.999.999
python reverse_lookup.py 192.0.2.1
python reverse_lookup.py --help
```

The first two commands test IPv4 and IPv6 lookups. The third tests input validation. The fourth tests a documentation address that normally has no PTR record; results depend on the resolver. The last displays usage instructions.

## Limitations

PTR records are optional and do not prove ownership or identity. Response times depend on the network and resolver cache.

## Technologies

Python, dnspython, DNS PTR records.
