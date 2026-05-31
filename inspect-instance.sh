#!/usr/bin/env bash
# Listar contenido de instance/ en el servidor (volumen Docker).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

CONTAINER="${CONTAINER:-my_flask_app_web}"
PATH_IN_CONTAINER="${INSTANCE_DIR:-/app/instance}"

if docker ps --format '{{.Names}}' | grep -qx "$CONTAINER"; then
    echo "=== $CONTAINER:$PATH_IN_CONTAINER ==="
    docker exec "$CONTAINER" ls -la "$PATH_IN_CONTAINER"
else
    VOLUME="${VOLUME:-my-flask-app_my_flask_app_instance}"
    echo "Contenedor $CONTAINER no corre. Montando volumen $VOLUME ..."
    docker run --rm -it \
        -v "${VOLUME}:${PATH_IN_CONTAINER}:ro" \
        alpine ls -la "$PATH_IN_CONTAINER"
fi
