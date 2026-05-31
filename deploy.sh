#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"

ask_yes_no() {
    local prompt="$1"
    local answer
    read -r -p "${prompt} [y/N]: " answer
    case "${answer}" in
        [yY]|[yY][eE][sS]) return 0 ;;
        *) return 1 ;;
    esac
}

echo "========================================"
echo " My Flask App – deploy"
echo "========================================"
echo

echo "Git remotes:"
git remote -v
echo

if ask_yes_no "Pull latest changes from remote?"; then
    echo
    echo "Pulling..."
    git pull
    echo
else
    echo
    echo "Skipping git pull."
    echo
fi

if ask_yes_no "Restart the server?"; then
    echo
    if ask_yes_no "Also rebuild the Docker image?"; then
        echo "Rebuilding and restarting Docker..."
        docker compose up -d --build
    else
        echo "Restarting Docker (no rebuild)..."
        docker compose restart web
    fi
    echo
    echo "Done. Container status:"
    docker compose ps
else
    echo
    echo "Skipping Docker restart."
fi
