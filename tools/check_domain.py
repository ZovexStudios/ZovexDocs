#!/usr/bin/env python3
"""Checks that docs.zovexstudios.com redirects to the docs on the studio website (standard library only).

docs.zovexstudios.com is a Cloudflare Redirect Rule (HTTP 302) to https://zovexstudios.com/docs/, where
the website builds these pages at every deployment. This script checks, with real requests:
  - the name resolves (Cloudflare proxy) and HTTPS works with a valid certificate for the name;
  - http:// and https:// answer with a redirect, https:// with 302 to the website's docs;
  - page paths and query strings are kept, no double slash, the target stays on the website;
  - the redirect targets load with HTTP 200 (after the website adds the trailing slash);
  - the main website (apex) still answers 200 and www still redirects to the apex.

    python3 tools/check_domain.py            # exit code 0 when every check passes
"""

import http.client
import socket
import ssl
import sys
import urllib.parse

DOCS = "docs.zovexstudios.com"
TARGET = "https://zovexstudios.com/docs"
APEX = "zovexstudios.com"


def request(scheme, host, path, method="HEAD"):
    conn_cls = http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection
    for attempt in range(3):
        conn = conn_cls(host, timeout=30)
        try:
            conn.request(method, path, headers={"User-Agent": "zovex-docs-domain-check"})
            r = conn.getresponse()
            r.read()
            return r.status, r.getheader("Location")
        except OSError:
            if attempt == 2:
                raise
        finally:
            conn.close()


def main():
    results = []

    def check(name, ok, detail=""):
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + (f": {detail}" if detail else ""))

    addrs = sorted({a[4][0] for a in socket.getaddrinfo(DOCS, 443, proto=socket.IPPROTO_TCP)})
    check("DNS resolves", bool(addrs), ", ".join(addrs))

    ctx = ssl.create_default_context()  # verifies the chain and the host name
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    with socket.create_connection((DOCS, 443), timeout=30) as sock, ctx.wrap_socket(sock, server_hostname=DOCS) as tls:
        cert = tls.getpeercert()
        names = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
        issuer = dict(x[0] for x in cert["issuer"])
        check("TLS certificate valid for the name", True,
              f"{tls.version()}, issuer {issuer.get('organizationName')} {issuer.get('commonName')}, "
              f"valid until {cert['notAfter']}, names {', '.join(names)}")

    status, loc = request("http", DOCS, "/")
    check("HTTP answers with a redirect", status in (301, 302, 307, 308) and loc is not None, f"{status} -> {loc}")

    cases = [
        ("/", "", TARGET + "/"),
        ("/programming/rust", "", TARGET + "/programming/rust"),
        ("/getting-started/installation", "?a=1&b=two", TARGET + "/getting-started/installation?a=1&b=two"),
        ("/", "?ref=x", TARGET + "/?ref=x"),
    ]
    for path, query, want in cases:
        status, loc = request("https", DOCS, path + query)
        check(f"HTTPS 302 {path + query}", status == 302 and loc == want, f"{status} -> {loc}")

    status, loc = request("https", DOCS, "//example.com/x")
    host = urllib.parse.urlsplit(loc or "").hostname
    check("no open redirect (//host path)", status == 302 and host == APEX, f"{status} -> {loc}")

    # The rule keeps the path as it is; the website then adds the trailing slash of its page addresses.
    u = urllib.parse.urlsplit(TARGET + "/programming/rust")
    status, loc = request("https", u.hostname, u.path, method="GET")
    check("website adds the trailing slash", status in (301, 308) and (loc or "").endswith("/docs/programming/rust/"), f"{status} -> {loc}")
    for path in ("/", "/programming/rust/"):
        u = urllib.parse.urlsplit(TARGET + path)
        status, loc = request("https", u.hostname, u.path, method="GET")
        check(f"target loads {TARGET + path}", status == 200, str(status))

    status, _ = request("https", APEX, "/", method="GET")
    check("main website https://zovexstudios.com/", status == 200, str(status))
    status, loc = request("https", "www." + APEX, "/")
    check("www redirects to the apex", status == 301 and loc == f"https://{APEX}/", f"{status} -> {loc}")

    print(f"{sum(results)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
