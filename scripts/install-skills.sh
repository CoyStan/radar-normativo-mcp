#!/bin/sh
# Copia local de las guías. No descarga archivos ni configura el servidor.
set -eu

fail() {
    printf '%s\n' "$1" >&2
    exit 1
}

if [ "$#" -ne 2 ] || [ "$1" != "--dest" ]; then
    fail "Uso: sh scripts/install-skills.sh --dest ~/.codex/skills"
fi
dest=$2
case "$dest" in
    ""|-*|"~"*) fail "Indica una carpeta de destino válida. Expande ~ en la terminal." ;;
    /*) ;;
    *) dest=$PWD/$dest ;;
esac
while [ "${dest%/}" != "$dest" ]; do dest=${dest%/}; done
if [ -z "$dest" ] || [ -L "$dest" ]; then
    fail "Destino vacío, raíz o enlace simbólico."
fi
src=$(CDPATH='' cd -P "$(dirname "$0")/../skills" && pwd)
mkdir -p "$dest"
dest=$(CDPATH='' cd -P "$dest" && pwd)
[ "$dest" != / ] || fail "No se puede instalar en la raíz."

# Comprueba todo antes de copiar. Una instalación idéntica se puede repetir.
for dir in "$src"/*; do
    if [ ! -d "$dir" ] || [ -L "$dir" ] || [ ! -f "$dir/SKILL.md" ] || [ -L "$dir/SKILL.md" ]; then
        fail "Guía de origen no válida: $dir"
    fi
    target=$dest/${dir##*/}
    if [ -e "$target" ] || [ -L "$target" ]; then
        if [ -L "$target" ] || [ ! -f "$target/SKILL.md" ] || [ -L "$target/SKILL.md" ] ||
            ! cmp -s "$dir/SKILL.md" "$target/SKILL.md"; then
            fail "Conflicto en $target. Revisa la copia local."
        fi
    fi
done
for dir in "$src"/*; do
    target=$dest/${dir##*/}
    [ ! -d "$target" ] || continue
    mkdir "$target"
    cp "$dir/SKILL.md" "$target/SKILL.md"
done
printf 'Guías disponibles en %s\n' "$dest"
