set -x
for t in 1 2 3 4; do
 curl -sL --compressed -m 120 "https://web.archive.org/web/20250222050319id_/https://northpavers.com/" -o wb/home.html
 [ -s wb/home.html ] && break; sleep 5
done
grep -oE 'https://northpavers.com/wp-content/uploads/[^"'"'"' ]+\.(jpg|jpeg|png|webp)' wb/home.html | sed -E 's/-[0-9]+x[0-9]+(\.[a-z]+)$/\1/' | sort -u > wb/imgs.txt
i=0
while read u; do i=$((i+1)); f=raw/w$(printf %02d $i)_$(basename $u)
 for t in 1 2 3; do curl -sL -m 90 "https://web.archive.org/web/2025im_/$u" -o "$f"; [ -s "$f" ] && break; sleep 3; done
 echo "$(stat -c %s "$f") $f"
done < wb/imgs.txt
echo DONE
