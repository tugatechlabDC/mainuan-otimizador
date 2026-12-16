#!/bin/sh
# Constrói o pacote .deb do MAINUAN OTIMIZADOR a partir das pastas do projeto.
# Uso: ./build-deb.sh   ->   release/mainuan-otimizador_<versão>_all.deb
set -e
cd "$(dirname "$0")"
VERSION=$(sed -n 's/^Version: *//p' debian/control)
PKG=mainuan-otimizador
OUT=release
BUILD=$(mktemp -d)
ROOT="$BUILD/${PKG}_${VERSION}_all"
trap 'rm -rf "$BUILD"' EXIT

install -d "$ROOT/DEBIAN" "$ROOT/usr/bin" "$ROOT/usr/lib/$PKG" "$ROOT/usr/share/applications" \
           "$ROOT/usr/share/polkit-1/actions" "$ROOT/usr/share/metainfo" "$ROOT/usr/share/doc/$PKG" \
           "$ROOT/usr/share/man/man1"

# programa
for f in src/*.py; do install -m 0644 "$f" "$ROOT/usr/lib/$PKG/"; done
chmod 0755 "$ROOT/usr/lib/$PKG/app.py" "$ROOT/usr/lib/$PKG/helper.py"
install -m 0644 src/logo.png "$ROOT/usr/lib/$PKG/logo.png"
printf '#!/bin/sh\nexec /usr/bin/python3 /usr/lib/%s/app.py "$@"\n' "$PKG" > "$ROOT/usr/bin/$PKG"
chmod 0755 "$ROOT/usr/bin/$PKG"

# integração no sistema
install -m 0644 data/$PKG.desktop "$ROOT/usr/share/applications/"
install -m 0644 data/org.mainuan.otimizador.policy "$ROOT/usr/share/polkit-1/actions/"
install -m 0644 data/org.mainuan.otimizador.metainfo.xml "$ROOT/usr/share/metainfo/"
cp -r data/icons "$ROOT/usr/share/"
find "$ROOT/usr/share/icons" -type d -exec chmod 0755 {} + -o -type f -exec chmod 0644 {} +

# documentação
install -m 0644 debian/copyright "$ROOT/usr/share/doc/$PKG/copyright"
gzip -9n -c CHANGELOG.md > "$ROOT/usr/share/doc/$PKG/changelog.gz"
gzip -9n -c data/man/$PKG.1 > "$ROOT/usr/share/man/man1/$PKG.1.gz"
chmod 0644 "$ROOT/usr/share/doc/$PKG/changelog.gz" "$ROOT/usr/share/man/man1/$PKG.1.gz"

# controlo
SIZE=$(du -sk --exclude=DEBIAN "$ROOT" | cut -f1)
sed "/^Architecture:/a Installed-Size: $SIZE" debian/control > "$ROOT/DEBIAN/control"
for s in postinst postrm; do install -m 0755 debian/$s "$ROOT/DEBIAN/$s"; done
(cd "$ROOT" && find usr -type f -exec md5sum {} + | sort -k2 > DEBIAN/md5sums)
chmod 0644 "$ROOT/DEBIAN/control" "$ROOT/DEBIAN/md5sums"

mkdir -p "$OUT"
dpkg-deb --root-owner-group -Zxz --build "$ROOT" "$OUT/${PKG}_${VERSION}_all.deb"
echo "Pacote criado: $OUT/${PKG}_${VERSION}_all.deb"
