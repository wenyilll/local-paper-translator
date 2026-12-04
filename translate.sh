#!/usr/bin/env bash
set -euo pipefail
if [[ $# -eq 0 || "$1" == "--help" || "$1" == "-h" ]]; then
    echo '用法：./translate.sh "论文.pdf" [--pages 1-3] [--output 输出目录] [其他 pdf2zh_next 参数]'
    echo '试用：按 README 生成示例后，运行 ./translate.sh ./examples/sample.pdf'
    if [[ $# -eq 0 ]]; then
        exit 2
    fi
    exit 0
fi
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ ! -f "$1" ]]; then
    printf '找不到 PDF：%s\n请检查实际路径和扩展名大小写。\n' "$1" >&2
    exit 2
fi
input="$(realpath -- "$1")"
shift
if [[ ! -x "$root/.venv/bin/pdf2zh_next" ]]; then
    echo '请先按 README.md 安装项目环境。' >&2
    exit 1
fi
output="${input%.*}.zh-CN"
exec "$root/.venv/bin/python" "$root/translate_with_links.py" "$input" --ollama --ollama-host http://127.0.0.1:11434 \
    --ollama-model "${PAPER_TRANSLATOR_MODEL:-qwen2.5:3b}" \
    --lang-in en --lang-out zh-CN --qps 1 --pool-max-workers 1 \
    --no-auto-extract-glossary --watermark-output-mode no_watermark \
    --custom-system-prompt 'Translate scientific writing faithfully into fluent Simplified Chinese. Retain every citation, number, mathematical placeholder and proper name. Preserve the requested output structure. Do not add commentary.' \
    --output "$output" "$@"
