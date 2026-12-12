# Changes — December 2026

## 2026-12-10 01:01 UTC

First report: 50 matches, 369 near misses.

## 2026-12-12 10:15 UTC

- **CVE-2026-105519** added as match — Microsoft Internet Information Services Remote Code Execution Vulnerability
- **CVE-2026-130807** added as near miss — Apache HTTP Server: mod_ssl UAF in connection shutdown with HTTP/2
- **CVE-2026-137827** added as near miss — Apache HTTP Server: mod_http2 RCE via host name lookups
- **CVE-2026-139933** added as near miss — Microsoft Teams SDK Spoofing Vulnerability
- **CVE-2026-142748** vector: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:U/RL:O/RC:C` → `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:F/RL:O/RC:C`; exploited: `False` → `True`
- **CVE-2026-142979** revision: `3` → `4`
- **CVE-2026-142982** revision: `3` → `4`
- **CVE-2026-142983** revision: `3` → `4`
- **CVE-2026-142984** revision: `3` → `4`
- **CVE-2026-142985** revision: `3` → `4`
- **CVE-2026-142986** revision: `3` → `4`
- **CVE-2026-142988** revision: `3` → `4`
- **CVE-2026-142989** revision: `3` → `4`
- **CVE-2026-142992** revision: `3` → `4`
- **CVE-2026-142995** revision: `3` → `4`
- **CVE-2026-143000** revision: `3` → `4`
- **CVE-2026-143003** revision: `3` → `4`
- **CVE-2026-143007** revision: `3` → `4`
- **CVE-2026-143010** revision: `3` → `4`
- **CVE-2026-143017** revision: `3` → `4`
- **CVE-2026-143019** revision: `3` → `4`
- **CVE-2026-143020** revision: `3` → `4`
- **CVE-2026-143022** revision: `3` → `4`
- **CVE-2026-143023** revision: `3` → `4`
- **CVE-2026-143024** revision: `3` → `4`
- **CVE-2026-143031** revision: `3` → `4`
- **CVE-2026-143035** revision: `3` → `4`
- **CVE-2026-143045** revision: `3` → `4`
- **CVE-2026-143046** revision: `3` → `4`
- **CVE-2026-143047** revision: `3` → `4`
- **CVE-2026-143136** added as near miss — net: gro: invalidate frag0 after a pull
- **CVE-2026-143152** added as near miss — tcp: do not coalesce segments after FIN
- **CVE-2026-143229** added as near miss — libeth: xsk: do not free in-flight frags on XDP_TX completion
- **CVE-2026-146431** added as near miss — Dropbear SSH before 2026.95 allows rapid extraction of private keys over a network, in part because ECDSA signing in libtomcrypt leaks information through timing. This can allow extracting host private keys or user authentication keys, by making a number of connections and observing timing differences. On 32-bit systems about 1500 connections are required, and on 64-bit systems about 1.5 million, for nistp256. The timing difference is feasible to observe over a network. (If Dropbear SSH is linked against libtomcrypt from an OS, then a patched libtomcrypt is required to address this issue.)
- **CVE-2026-147502** added as near miss — NFS-Ganesha V4.0 through V15.14 Heap Buffer Overflow via NFSACL SETACL xdr_setaclargs
- **CVE-2026-147660** added as near miss — Hickory DNS 0.26.0-beta.1 before 0.26.4 DNSSEC Validation Bypass via Cache Hash Collision
- **CVE-2026-147665** added as near miss — Hickory DNS 0.26.0-beta.1 before 0.26.4 DNSSEC Validation Bypass via DS/DNSKEY Name Mismatch
- **CVE-2026-149018** added as near miss — SQL injection through values the driver puts into SQL text
- **CVE-2026-149676** added as near miss — dnsmasq 2.93 Signal Handler Race Condition in DNSSEC TCP Child Pipe
- **CVE-2026-149921** added as near miss — Improper input validation in GridFS file operations in the MongoDB Python Driver
