# QuantEdge Labs — Science, Security & Infrastructure Telegraph Miner (`quantedge-labs-sci-infra`)

Deterministic, zero-API-key Telegraph Protocol V2 Miner serving **4 canonical intents** across Science & Engineering, Healthcare/Biomedical Literature, and Infrastructure Security:

1. **`ACADEMIC_SEARCH_GENERAL`** (`/x402/telegraph/academic-search`) — Live scholarly literature search via official **arXiv API** + **Crossref API** returning paper titles, DOIs, authors, dates, and URLs.
2. **`SSL_VERIFICATION_CERT`** (`/x402/telegraph/ssl-check`) — Real live Python `ssl` TLS handshake verification returning `certificate_valid`, issuer, expiry days, SANs, and TLS version.
3. **`DNS_RECORD_LOOKUP_GENERAL`** (`/x402/telegraph/dns-lookup`) — Authoritative DNS-over-HTTPS (`dns.google`) lookup for A, AAAA, CNAME, MX, NS, TXT, SOA, CAA, SRV, and PTR records (`has_record`).
4. **`CVE_LOOKUP_CVSS`** (`/x402/telegraph/cve-lookup`) — Official **NIST NVD v2.0** (with CIRCL fallback) returning exact `cvss_score`, `severity`, `vector`, `published`, and `references`.

## Quick Verification (Live HTTPS Endpoints)

```bash
curl -sS "https://stylefuse.top/x402/telegraph/academic-search?query=finite+element+analysis"
curl -sS "https://stylefuse.top/x402/telegraph/ssl-check?host=google.com"
curl -sS "https://stylefuse.top/x402/telegraph/ssl-check?host=expired.badssl.com"
curl -sS "https://stylefuse.top/x402/telegraph/dns-lookup?name=stripe.com&record_type=MX"
curl -sS "https://stylefuse.top/x402/telegraph/cve-lookup?cve_id=CVE-2021-44228"
```

## Run Locally (Python 3.10+ Stdlib Only)

```bash
python3 server.py
```

Manifest: `https://stylefuse.top/telegraph/quantedge-sci-miner.yaml` | License: MIT
