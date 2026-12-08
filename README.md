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


## Project Demonstration

The following screenshots demonstrate the functionality
of the Reverse DNS Lookup Tool, including IPv4 and IPv6
reverse resolution, PTR record retrieval, TTL reporting,
DNS response time measurement, input validation,
and error handling.

### IPv4 Reverse Lookup

![IPv4 Lookup](./ipv4-lookup.png)

### IPv6 Reverse Lookup

![IPv6 Lookup](./ipv6-lookup.png)

### Invalid IP Address Handling

![Invalid IP](./invalid-ip.png)

### Missing PTR Record Handling

![Missing PTR](./missing-ptr.png)

### Command-Line Interface

![Help Menu](./help-menu2.png)
