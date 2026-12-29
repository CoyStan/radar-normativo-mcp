#!/bin/sh
# Copia local de las guías. No descarga archivos ni configura el servidor.
set -eu

fail() {
    printf '%s\n' "$1" >&2
    exit 1
}

usage() {
    fail "Uso: sh scripts/install-skills.sh --dest ~/.codex/skills [--force]"
}

force=false
dest=
while [ "$#" -gt 0 ]; do
    case "$1" in
        --dest)
            [ "$#" -ge 2 ] || usage
            [ -z "$dest" ] || usage
            dest=$2
            [ -n "$dest" ] || usage
            shift 2 ;;
        --force)
            [ "$force" = false ] || usage
            force=true
            shift ;;
        *) usage ;;
    esac
done
case "$dest" in
    ""|-*|"~"*) usage ;;
    /*) ;;
    *) dest=$PWD/$dest ;;
esac
while [ "${dest%/}" != "$dest" ]; do dest=${dest%/}; done
[ -n "$dest" ] || usage
parent=$dest
while [ -n "$parent" ]; do
    [ ! -L "$parent" ] || fail "Enlace simbólico en el destino: $parent"
    parent=${parent%/*}
done
src=$(CDPATH='' cd -P "$(dirname "$0")/../skills" && pwd)
mkdir -p "$dest"
dest=$(CDPATH='' cd -P "$dest" && pwd)
[ "$dest" != / ] || fail "No se puede instalar en la raíz."

# Comprueba todo antes de copiar. --force solo permite diferencias de contenido.
for dir in "$src"/*; do
    if [ ! -d "$dir" ] || [ -L "$dir" ] || [ ! -f "$dir/SKILL.md" ] || [ -L "$dir/SKILL.md" ]; then
        fail "Guía de origen no válida: $dir"
    fi
    target=$dest/${dir##*/}
    if [ -e "$target" ] || [ -L "$target" ]; then
        if [ -L "$target" ] || [ ! -f "$target/SKILL.md" ] || [ -L "$target/SKILL.md" ]; then
            fail "Destino de guía no válido: $target"
        fi
        if [ "$force" = false ] && ! cmp -s "$dir/SKILL.md" "$target/SKILL.md"; then
            fail "Conflicto en $target. Revisa la copia local antes de usar --force."
        fi
    fi
done
for dir in "$src"/*; do
    target=$dest/${dir##*/}
    if [ ! -d "$target" ]; then
        mkdir "$target"
        cp "$dir/SKILL.md" "$target/SKILL.md"
    elif [ "$force" = true ] && ! cmp -s "$dir/SKILL.md" "$target/SKILL.md"; then
        # Sustituye el archivo completo sin escribir sobre el original ni sus enlaces duros.
        tmp=$target/.install-skills.$$
        mkdir "$tmp"
        trap 'rm -f "$tmp/SKILL.md"; rmdir "$tmp"' EXIT
        cp "$dir/SKILL.md" "$tmp/SKILL.md"
        mv -f "$tmp/SKILL.md" "$target/SKILL.md"
        rmdir "$tmp"
        trap - EXIT
    fi
done
printf 'Guías disponibles en %s\n' "$dest"
