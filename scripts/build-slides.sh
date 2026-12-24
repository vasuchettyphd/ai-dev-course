#!/bin/sh
# Build slide decks to PDF and HTML with Marp in Docker. Run from anywhere: it works on this repo's lessons.
# With no arguments, builds every lessons/*/slides.md. Each slides.pdf and slides.html lands next to its slides.md.
cd "$(dirname "$0")/.." || exit 1
if [ "$#" -eq 0 ]; then
  set -- lessons/*/slides.md
  if [ ! -e "$1" ]; then
    echo "no slides yet"
    exit 0
  fi
fi
if ! command -v docker >/dev/null 2>&1; then
  echo "docker not found on PATH: install Docker and start it, then try again" >&2
  exit 1
fi
docker info >/dev/null 2>&1 || { echo "Docker is installed but not running: start Docker Desktop and try again" >&2; exit 1; }
# Two files per deck: slides.pdf (the handout, no motion) and slides.html (open it in a browser to
# present: slide transitions and entrance animations only exist there). The look is themes/course.css.
run_marp() {
  docker run --rm --init -v "$PWD":/home/marp/app -e MARP_USER="$(id -u):$(id -g)" marpteam/marp-cli:v4.1.2 --theme-set themes --allow-local-files "$@"
}
# --html lets a deck hold raw HTML, such as the video clip on lesson 1's title slide.
run_marp --html --pdf "$@" && run_marp --html "$@"
