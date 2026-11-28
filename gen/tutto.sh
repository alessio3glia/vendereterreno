#!/bin/sh
# Rigenera tutti i contenuti di vendereterreno.com nell'ordine giusto.
# I dati VAM: python3 gen/vam_parse.py <pdf> <scelti> && python3 gen/vam_lazio.py <pdf lazio> (scrivono gen/dati/vam.json)
set -e
cd "$(dirname "$0")"
rm -rf ../content
python3 guide.py && python3 guide2.py && python3 guide3.py && python3 vam.py && python3 colture.py && python3 sfoltisci.py ../content/guide && python3 regioni.py
