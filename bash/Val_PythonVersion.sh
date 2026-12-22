#!/usr/bin/env bash
# Valida la versión de Python solicitada por la Capa 3 (vía Capa 2).
# Uso: bash Val_PythonVersion.sh <version_solicitada>
set -euo pipefail

PYTHON_VERSION="${1:?Falta la versión de Python solicitada}"

case "$PYTHON_VERSION" in
  3.10|3.11|3.12|3.13|3.14|3.15)
    echo "Versión de Python válida: $PYTHON_VERSION" ;;
  *)
    echo "::error::Versión de Python no permitida: '$PYTHON_VERSION'. Versiones admitidas: 3.10, 3.11, 3.12, 3.13, 3.14, 3.15."
    exit 1 ;;
esac
