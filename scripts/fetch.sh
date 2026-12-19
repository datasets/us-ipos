#!/bin/sh
# Download Jay Ritter's IPO statistics (PDF) into archive/ and extract its text (needs pdftotext, from poppler).
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://site.warrington.ufl.edu/ritter/files/IPO-Statistics.pdf -o archive/IPO-Statistics.pdf
pdftotext -layout archive/IPO-Statistics.pdf archive/IPO-Statistics.txt
