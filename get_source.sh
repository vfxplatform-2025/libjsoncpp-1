#!/bin/bash
set -e

VER="1.9.5"
ARCHIVE="jsoncpp-${VER}.tar.gz"
DIR="jsoncpp-${VER}"

cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "📦 Downloading $ARCHIVE"
    wget "https://github.com/open-source-parsers/jsoncpp/archive/refs/tags/${VER}.tar.gz" -O "$ARCHIVE"
else
    echo "✅ Archive already exists: $ARCHIVE"
fi

if [ -d "$DIR" ]; then
    echo "⚠️ Removing existing source directory: $DIR"
    rm -rf "$DIR"
fi

echo "📂 Extracting $ARCHIVE"
tar -xzf "$ARCHIVE"
mv "jsoncpp-${VER}" "$DIR"

