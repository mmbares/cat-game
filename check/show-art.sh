#!/bin/bash
# Shows the before and after pictures in the pull request: one comment, replaced on every push. GitHub runs it (.github/workflows/art.yml).
# The pictures go to the branch art-previews, in a folder per pull request. It always has a single commit, so old pictures don't pile up.
set -euo pipefail
pics=$(cd "$1" && ls ./*.jpg | sed 's|^\./||'); repo=$GITHUB_REPOSITORY; dir="pr-$PR/${SHA:0:12}"
git config user.name github-actions; git config user.email 41898282+github-actions[bot]@users.noreply.github.com
for try in 1 2 3; do
  old=$(git ls-remote origin refs/heads/art-previews | cut -f1); export GIT_INDEX_FILE=$(mktemp -u)
  if [ -n "$old" ]; then git fetch -q --depth 1 origin art-previews; git read-tree "$old"; git rm -rq --cached --ignore-unmatch "pr-$PR" > /dev/null; fi
  while read -r f; do git update-index --add --cacheinfo "100644,$(git hash-object -w "$1/$f"),$dir/$f"; done <<< "$pics"
  new=$(git commit-tree "$(git write-tree)" -m "Before and after pictures for pull requests"); unset GIT_INDEX_FILE
  if git push -q --force-with-lease=refs/heads/art-previews:"$old" origin "$new:refs/heads/art-previews"; then break; fi
  [ "$try" = 3 ] && exit 1
done
mark='<!-- art-before-and-after -->'; body=$(mktemp)
{ echo "$mark"; echo "## Before and after"; echo "From ${SHA:0:7}. Tap a picture to zoom in."; while read -r f; do echo; echo "**${f%.jpg}**"; echo; echo "![${f%.jpg}, before above after](https://raw.githubusercontent.com/$repo/art-previews/$dir/$f)"; done <<< "$pics"; } > "$body"
id=$(gh api "repos/$repo/issues/$PR/comments?per_page=100" --jq "[.[] | select(.user.login == \"github-actions[bot]\" and (.body | startswith(\"$mark\")))][0].id // empty")
if [ -n "$id" ]; then gh api -X PATCH "repos/$repo/issues/comments/$id" -F "body=@$body" --jq .html_url; else gh api "repos/$repo/issues/$PR/comments" -F "body=@$body" --jq .html_url; fi
