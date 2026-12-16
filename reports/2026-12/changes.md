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

## 2026-12-16 08:58 UTC

- **CVE-2026-105519** revision: `2` → `2.1`
- **CVE-2026-111182** added as near miss — JSON Key Substitution Through Hash Collisions
- **CVE-2026-130134** no longer a match or near miss (was match)
- **CVE-2026-130807** revision: `1` → `3`
- **CVE-2026-137717** added as near miss — In MIT krb5 (aka Kerberos 5) 1.10 through 1.22.x before 1.22.4, an unauthenticated attacker can crash the KDC by exhausting its stack, by using many padata elements in an AS-REQ.
- **CVE-2026-137827** revision: `1` → `3`
- **CVE-2026-142979** revision: `4` → `5`
- **CVE-2026-142982** revision: `4` → `5`
- **CVE-2026-142983** revision: `4` → `5`
- **CVE-2026-142984** revision: `4` → `5`
- **CVE-2026-142985** revision: `4` → `5`
- **CVE-2026-142986** revision: `4` → `5`
- **CVE-2026-142988** revision: `4` → `5`
- **CVE-2026-142989** revision: `4` → `5`
- **CVE-2026-142992** revision: `4` → `5`
- **CVE-2026-142995** revision: `4` → `5`
- **CVE-2026-143000** revision: `4` → `5`
- **CVE-2026-143003** revision: `4` → `5`
- **CVE-2026-143007** revision: `4` → `5`
- **CVE-2026-143010** revision: `4` → `5`
- **CVE-2026-143017** revision: `4` → `5`
- **CVE-2026-143019** revision: `4` → `5`
- **CVE-2026-143020** revision: `4` → `5`
- **CVE-2026-143022** revision: `4` → `5`
- **CVE-2026-143023** revision: `4` → `5`
- **CVE-2026-143024** revision: `4` → `5`
- **CVE-2026-143031** revision: `4` → `5`
- **CVE-2026-143032** revision: `3` → `4`
- **CVE-2026-143035** revision: `4` → `5`
- **CVE-2026-143042** revision: `2` → `5`
- **CVE-2026-143045** revision: `4` → `5`
- **CVE-2026-143046** revision: `4` → `5`
- **CVE-2026-143047** revision: `4` → `5`
- **CVE-2026-143073** revision: `1` → `5`
- **CVE-2026-143075** revision: `1` → `5`
- **CVE-2026-143153** revision: `2` → `5`
- **CVE-2026-143156** added as near miss — xprtrdma: serialize unmap_sync with xprt_disconnect
- **CVE-2026-143522** added as near miss — net: prevent receive header offset overflow during decapsulation
- **CVE-2026-143540** added as near miss — scsi: sd_zbc: Cap zone report count by buffer size
- **CVE-2026-143551** added as near miss — RDMA/srpt: widen the indirect RDMA context counters
- **CVE-2026-143575** revision: `2` → `4`
- **CVE-2026-143594** revision: `2` → `3`
- **CVE-2026-143753** revision: `2` → `3`
- **CVE-2026-143754** base_score: `8.1` → `9.8`; vector: `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H` → `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; max_severity: `Important` → `Critical`; revision: `2` → `4`
- **CVE-2026-143755** revision: `2` → `4`
- **CVE-2026-143757** revision: `2` → `4`
- **CVE-2026-144714** added as near miss — In MIT krb5 (aka Kerberos 5) before 1.22.4, an authenticated attacker can exhaust the memory resources of a KDC via a single request, due to quadratic memory consumption in the process of looking for an alternate cross-realm TGS principal.
- **CVE-2026-148002** added as near miss — Chromium CVE-2026-148002: Use after free in Network in Google Chrome
- **CVE-2026-148058** added as near miss — Chromium CVE-2026-148058: Use after free in Network in Google Chrome
- **CVE-2026-150139** added as near miss — Gstreamer1-plugins-good: gstreamer1-plugins-good: integer overflow leading to an out-of-bounds write in the iir equalizer plugins
