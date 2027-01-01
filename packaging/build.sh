#!/usr/bin/env bash
# Usage: packaging/build.sh setup|portable|appimage|deb|rpm
set -euo pipefail
cd "$(dirname "$0")/.."

format="$1"
export VERSION
VERSION=$(python -c 'import tomllib; print(tomllib.load(open("pyproject.toml", "rb"))["project"]["version"], end="")')

pyinstaller --noconfirm --clean --windowed --name forest-blaze --paths src \
  --add-data src/assets/fonts:assets/fonts --add-data assets/icon/icon.png:assets/icon \
  --icon assets/icon/icon.png src/main.py

case "$format" in
  portable) ;;
  setup)
    "/c/Program Files (x86)/Inno Setup 6/ISCC.exe" packaging/installer.iss
    ;;
  appimage)
    rm -rf build/AppDir
    mkdir -p build/AppDir/usr/lib
    cp -r dist/forest-blaze build/AppDir/usr/lib/
    ln -s usr/lib/forest-blaze/forest-blaze build/AppDir/AppRun
    cp packaging/forest-blaze.desktop build/AppDir/
    cp assets/icon/icon.png build/AppDir/forest-blaze.png
    curl -fsSL -o build/appimagetool \
      https://github.com/AppImage/appimagetool/releases/download/1.9.0/appimagetool-x86_64.AppImage
    chmod +x build/appimagetool
    ARCH=x86_64 build/appimagetool --appimage-extract-and-run build/AppDir dist/forest-blaze.AppImage
    ;;
  deb | rpm)
    nfpm package --config packaging/nfpm.yaml --packager "$format" --target "dist/forest-blaze.$format"
    ;;
  *)
    echo "Unknown format: $format" >&2
    exit 1
    ;;
esac
