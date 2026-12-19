#!/bin/sh
# Download the USPS Historian's "Pieces of Mail ... Since 1789" PDF and the Postal Facts table page (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -sSf -A "$UA" -o pieces-of-mail-since-1789.pdf https://about.usps.com/who-we-are/postal-history/pieces-of-mail-since-1789.pdf
curl -sSf -A "$UA" -o table-facts.html https://facts.usps.com/table-facts/
shasum -a 256 pieces-of-mail-since-1789.pdf table-facts.html > SHA256SUMS
