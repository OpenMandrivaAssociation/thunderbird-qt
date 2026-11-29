#!/bin/sh
spec=thunderbird-qt.spec
# XPI filenames for %langlist. language_* defines that are not in
# %langlist are not fetched.
langlist=
for token in $(sed -n 's/^%define langlist //p' "$spec"); do
	code=$(sed -n "s/^%define language_${token} //p" "$spec")
	if [ -z "$code" ]; then
		echo "no language code for $token" >&2
		exit 1
	fi
	langlist="$langlist $code"
done

fversion=$(grep ^Version: "$spec" | awk '{print $2}')
if grep -q '^%define beta ' "$spec"; then
	fversion="$fversion$(grep '^%define beta ' "$spec" |cut -d' ' -f3-)"
fi

echo "Fetching $fversion files:$langlist"
l=
for i in $langlist; do
	rm -f "$i.xpi"
	l="$l https://ftp.mozilla.org/pub/thunderbird/releases/$fversion/linux-x86_64/xpi/$i.xpi"
done

wget $l

# abb store aborts when the filename is already in .abf.yml.
# Remove those lines before storing an updated set.
if [ -x /usr/bin/abb ]; then
	echo "Uploading to file-store"
	for i in $langlist; do
		abb store "$i.xpi"
	done
fi
