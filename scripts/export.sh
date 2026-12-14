#!/bin/sh
# Copy each built CV version into its own subfolder of a destination folder,
# replacing the previous copies. Every file is named Ed-Singleton-CV-<date>,
# so the name does not reveal that several versions exist. The date is when
# that version's built files were last committed.
set -eu

dest="${1:?usage: scripts/export.sh <destination folder>}"
test -d "$dest" || { echo "Destination folder does not exist: $dest" >&2; exit 1; }

if [ -n "$(git status --porcelain -- dist)" ]; then
	echo "dist/ has uncommitted changes: commit the build first" >&2
	exit 1
fi

for dir in dist/*/; do
	version="$(basename "$dir")"
	date="$(git log -1 --format=%cd --date=short -- "$dir")"
	mkdir -p "$dest/$version"
	rm -f "$dest/$version"/Ed-Singleton-CV-*.docx \
		"$dest/$version"/Ed-Singleton-CV-*.html \
		"$dest/$version"/Ed-Singleton-CV-*.pdf
	for ext in docx html pdf; do
		cp "$dir/Ed_Singleton_CV.$ext" "$dest/$version/Ed-Singleton-CV-$date.$ext"
	done
	echo "$dest/$version/Ed-Singleton-CV-$date.{docx,html,pdf}"
done
