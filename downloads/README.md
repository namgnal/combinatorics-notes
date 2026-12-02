# Versioned release files

The release contains 11 subject archives, machine-readable indexes, the full portable source package and verification receipts. All files in this directory are those supplied in the public collection. See [the release](https://github.com/namgnal/combinatorics-notes/releases/tag/v2026.12.03) for navigation.

From this directory, verify the topic archives and indexes with:

~~~sh
sha256sum -c SHA256SUMS
sha256sum -c source-2026-12-03.sha256
openssl ts -verify -data SHA256SUMS -in digicert.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
openssl ts -verify -data SHA256SUMS -in freetsa.tsr -CAfile freetsa-ca.pem
~~~

For independent certificate-chain validation, obtain the trust anchors from their issuing authorities. The timestamp receipts cover the subject archives and indexes listed in SHA256SUMS. The portable source ZIP has a separate checksum.
