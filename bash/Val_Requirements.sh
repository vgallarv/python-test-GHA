#!/usr/bin/env bash
# Valida que el archivo de dependencias definido en la Capa 3 exista en la raíz del repositorio.
# Debe ejecutarse después del checkout (Capa 1).
# Uso: bash bash/Val_Requirements.sh <nombre_archivo>
set -euo pipefail

REQUIREMENTS_FILE="${1:?Falta el nombre del archivo de dependencias}"

if [ ! -f "$REQUIREMENTS_FILE" ]; then
  echo "::error::No se encontró '$REQUIREMENTS_FILE' en la raíz del repositorio."
  exit 1
fi

echo "$REQUIREMENTS_FILE encontrado."
