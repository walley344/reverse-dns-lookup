import argparse
import ipaddress
import time

import dns.resolver
import dns.reversename
import dns.exception


def lookup(address):
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        print('[ERROR] Invalid IP address')
        return 2

    name = dns.reversename.from_address(str(ip))
    print(f'Reverse DNS Lookup: {ip}')
    print(f'Query: {name}')
    resolver = dns.resolver.Resolver()
    resolver.lifetime = 5
    start = time.perf_counter()
    try:
        answers = resolver.resolve(name, 'PTR')
        for answer in answers:
            print(f'[OK] Hostname: {answer.target}')
        print(f'TTL: {answers.rrset.ttl} seconds')
        return 0
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        print('[NO_RECORD] No PTR record found')
        return 1
    except dns.exception.Timeout:
        print('[ERROR] DNS query timed out')
        return 1
    except dns.exception.DNSException as error:
        print(f'[ERROR] DNS query failed: {error}')
        return 1
    finally:
        print(f'Response time: {(time.perf_counter() - start) * 1000:.2f} ms')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Reverse DNS Lookup Tool')
    parser.add_argument('ip', help='IPv4 or IPv6 address to look up')
    args = parser.parse_args()
    raise SystemExit(lookup(args.ip))
