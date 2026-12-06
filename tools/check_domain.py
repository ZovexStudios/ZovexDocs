#!/usr/bin/env python3
"""Checks that docs.zovexstudios.com redirects to the published GitBook site (standard library only).

docs.zovexstudios.com is a Cloudflare Redirect Rule (HTTP 302), not a GitBook custom domain: visitors
end up on the GitBook URL. This script checks, with real requests:
  - the name resolves (Cloudflare proxy) and HTTPS works with a valid certificate for the name;
  - http:// and https:// answer with a redirect, https:// with 302 to the GitBook site;
  - page paths and query strings are kept, no double slash, the target stays on the GitBook host;
  - the redirect target loads with HTTP 200;
  - the main website (apex) still answers 200 and www still redirects to the apex.

    python3 tools/check_domain.py            # exit code 0 when every check passes
"""

import http.client
import socket
import ssl
import sys
import urllib.parse

DOCS = "docs.zovexstudios.com"
TARGET = "https://zovex-studios.gitbook.io/zovex-studios-docs"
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
        ("/", "", TARGET),
        ("/programming/rust", "", TARGET + "/programming/rust"),
        ("/getting-started/installation", "?a=1&b=two", TARGET + "/getting-started/installation?a=1&b=two"),
        ("/", "?ref=x", TARGET + "?ref=x"),
    ]
    for path, query, want in cases:
        status, loc = request("https", DOCS, path + query)
        check(f"HTTPS 302 {path + query}", status == 302 and loc == want, f"{status} -> {loc}")

    status, loc = request("https", DOCS, "//example.com/x")
    host = urllib.parse.urlsplit(loc or "").hostname
    check("no open redirect (//host path)", status == 302 and host == "zovex-studios.gitbook.io", f"{status} -> {loc}")

    for path in ("", "/programming/rust"):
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
