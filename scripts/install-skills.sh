#!/bin/sh
# Copia local de las guías. No descarga archivos ni configura el servidor.
set -eu

fail() {
    printf '%s\n' "$1" >&2
    exit 1
}

usage() {
    fail "Uso: sh scripts/install-skills.sh --dest ~/.agents/skills [--force]"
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

# Los ancestros existentes pueden ser enlaces del sistema, como /var en macOS.
create_path() {
    [ -d "$1" ] && return 0
    [ ! -L "$1" ] || fail "Enlace simbólico en el destino: $1"
    if [ -n "${1%/*}" ]; then
        create_path "${1%/*}"
    fi
    mkdir "$1"
    if [ ! -d "$1" ] || [ -L "$1" ]; then
        fail "Directorio no válido: $1"
    fi
}

src=$(CDPATH='' cd -P -- "$(dirname "$0")/../skills" && pwd)
[ ! -L "$dest" ] || fail "Enlace simbólico en el destino: $dest"
create_path "$dest"
[ ! -L "$dest" ] || fail "Enlace simbólico en el destino: $dest"
dest=$(CDPATH='' cd -P -- "$dest" && pwd)
[ "$dest" != / ] || fail "No se puede instalar en la raíz."

check_target() {
    if [ -L "$target" ] || [ -L "$file" ]; then
        fail "Enlace simbólico en $target"
    fi
    [ -e "$target" ] || return 0
    [ -d "$target" ] || fail "Destino de guía no válido: $target"
    if [ -e "$file" ]; then
        [ -f "$file" ] || fail "Archivo no válido: $file"
        if [ "$force" = false ] && ! cmp -s "$dir/SKILL.md" "$file"; then
            fail "Conflicto en $target. Revisa la copia local antes de usar --force."
        fi
    else
        # Solo se recupera un mkdir interrumpido si el directorio sigue vacío.
        for entry in "$target"/* "$target"/.[!.]* "$target"/..?*; do
            if [ -e "$entry" ] || [ -L "$entry" ]; then
                fail "Directorio sin guía no vacío: $target"
            fi
        done
    fi
}

# Comprueba todo antes de copiar. --force solo permite diferencias de contenido.
for dir in "$src"/*; do
    if [ ! -d "$dir" ] || [ -L "$dir" ] || [ ! -f "$dir/SKILL.md" ] || [ -L "$dir/SKILL.md" ]; then
        fail "Guía de origen no válida: $dir"
    fi
    target=$dest/${dir##*/}
    file=$target/SKILL.md
    check_target
done

tmp=
trap 'if [ -n "$tmp" ]; then rm -f "$tmp"; fi' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
for dir in "$src"/*; do
    target=$dest/${dir##*/}
    file=$target/SKILL.md
    if [ ! -d "$target" ]; then
        mkdir "$target"
    fi
    check_target
    if [ -f "$file" ] && cmp -s "$dir/SKILL.md" "$file"; then
        continue
    fi
    # El cambio de nombre en el mismo directorio conserva intactos los enlaces duros.
    tmp=$(mktemp "$target/.install-skills.XXXXXXXX")
    cp "$dir/SKILL.md" "$tmp"
    mv -f "$tmp" "$file"
    tmp=
done
printf 'Guías disponibles en %s\n' "$dest"
