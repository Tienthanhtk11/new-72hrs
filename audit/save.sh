#!/bin/bash
# usage: save.sh <dir> <n>  -- copy newest connector result into audit/raw/<dir>/<n>.json, print count + cursor
src=$(ls -t /Users/Krizpham/.claude/projects/-Users-Krizpham-Work-72HRS-new-72hours-ca/c5a51938-ae8b-4f45-9540-3ac5548eda79/tool-results/mcp-fd690e59-*graphql_query*.txt | head -1)
dst=/Users/Krizpham/Work/72HRS/new-72hours-ca/audit/raw/$1/$(printf %03d $2).json
cp "$src" "$dst"
jq -r '[(.data[].nodes|length), .data[].pageInfo.hasNextPage, .data[].pageInfo.endCursor] | @tsv' "$dst"
