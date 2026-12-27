#!/bin/bash
# Nahled pripravovane verze: https://robert-marik.github.io/matematika-nova/
# Nahrava jen do repozitare matematika-nova, web pro studenty (upload.sh) se nezmeni.
# Pred spustenim: bash build.sh
set -e
cd "$(dirname "$0")"
nova=../_build/html_nova
adresa=git@github.com:robert-marik/matematika-nova.git

mkdir -p $nova
rsync -a --delete ../_build/html/ $nova/

# vyhledavace nemaji nahled indexovat, na kazde strance je upozorneni
find $nova -name '*.html' -print0 | xargs -0 sed -i \
  -e '0,/<head>/s//<head><meta name="robots" content="noindex, nofollow">/' \
  -e '0,/<body[^>]*>/s//&<div style="background:#b45309;color:#fff;text-align:center;padding:.4rem;font-weight:bold">Připravovaná verze. Platné texty jsou na <a style="color:#fff;text-decoration:underline" href="https:\/\/robert-marik.github.io\/matematika\/">robert-marik.github.io\/matematika<\/a>.<\/div>/'

git remote get-url nova >/dev/null 2>&1 || git remote add nova $adresa
ghp-import -n -o -p -f -r nova -b gh-pages-nova $nova
