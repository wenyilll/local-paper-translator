# Local Paper Translator · 本地论文 PDF 英译中

在 Linux 终端把英文论文翻成简体中文，一次生成中文版和左英右中的对照版。翻译由本机 Ollama 完成，无需 API 密钥。脚本使用 PDFMathTranslate-next 和 BabelDOC 识别段落、公式和图表，并按原稿布局回排译文。[PDFMathTranslate-next](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next) · [BabelDOC](https://github.com/funstory-ai/BabelDOC)

## 安装

已验证环境为 Linux x86_64、Bash 和 Python 3.11。先安装 Git、uv 和 Ollama。运行 `ollama list` 可确认本机服务已启动；若提示连接失败，在另一个终端运行 `ollama serve`。脚本默认连接 `127.0.0.1:11434`。[uv 安装说明](https://docs.astral.sh/uv/getting-started/installation/) · [Ollama Linux 安装说明](https://docs.ollama.com/linux)

```bash
git clone https://github.com/wenyilll/local-paper-translator.git
cd local-paper-translator
uv venv --python 3.11 .venv
uv pip sync --python .venv/bin/python requirements.lock
ollama pull qwen2.5:3b
```

首次安装需要联网获取 Python 依赖和约 1.9 GB 的模型。首次翻译时，BabelDOC 还会获取版面模型和字体，默认缓存在 `~/.cache/babeldoc/`。日常运行脚本无需手动激活虚拟环境。[Qwen2.5 3B 模型](https://ollama.com/library/qwen2.5:3b)

## 先翻一页试试

下面两条命令在当前仓库生成一页英文示例，再把它翻成中文。可以直接复制运行。

```bash
.venv/bin/python examples/make_sample.py
./translate.sh ./examples/sample.pdf
```

终端最后会列出输出目录及两份 PDF 的绝对路径。在支持终端超链接的 Linux 终端里，通常可用 Ctrl+单击打开。示例结果保存在 `examples/sample.zh-CN/`。

| 文件后缀 | 内容 |
| --- | --- |
| `*.mono.pdf` | 中文初译，适合连续阅读 |
| `*.dual.pdf` | 每页左侧为原文，右侧为译文，适合核对术语、公式与数值 |

## 翻译自己的论文

假设已将论文保存为下载目录中的 `paper.pdf`，从仓库目录运行以下命令。使用自己的文件名时保留引号，Linux 区分 `.pdf` 和 `.PDF`。

```bash
./translate.sh "$HOME/Downloads/paper.pdf"
```

默认输出到输入文件旁的 `paper.zh-CN/`。若要保留不同配置的结果，可以用 `--output` 为每次运行指定单独的目录。

| 需求 | 示例命令 |
| --- | --- |
| 指定输出目录 | `./translate.sh ./examples/sample.pdf --output "./示例译本"` |
| 翻译正文第 1–9 页，保留其余页原文 | `./translate.sh "$HOME/Downloads/paper.pdf" --pages 1-9` |
| 试翻前两页，只输出这两页 | `./translate.sh "$HOME/Downloads/paper.pdf" --pages 1-2 --only-include-translated-page` |
| 使用物体导航术语表 | `./translate.sh "$HOME/Downloads/paper.pdf" --glossaries ./objectnav.csv` |
| 忽略旧译文缓存，重新翻译 | `./translate.sh "$HOME/Downloads/paper.pdf" --ignore-cache` |
| 列出上游支持的全部参数 | `./.venv/bin/pdf2zh_next --help` |

页码从 PDF 的第一页算起。术语表采用 UTF-8 CSV，列名为 `source,target,tgt_lng`。可以复制物体导航示例，换成自己领域的术语后传给 `--glossaries`。[术语表示例](objectnav.csv)

## 长文与模型选择

默认模型是 `qwen2.5:3b`。仓库附带一份实际用于长稿的 Ollama 配置，共用同一份权重，将上下文设为 8192、提示词处理批量设为 64、温度设为 0。下面第一行只需执行一次，第二行仅为本次翻译选择该配置。[模型配置](Modelfile)

```bash
ollama create qwen2.5-paper-local:3b -f ./Modelfile
PAPER_TRANSLATOR_MODEL=qwen2.5-paper-local:3b ./translate.sh "$HOME/Downloads/paper.pdf"
```

也可把 `PAPER_TRANSLATOR_MODEL` 设成 `ollama list` 中已有的其他本地文本模型。模型和论文的复杂度会影响速度与译文质量。

## 阅读机翻结果

此流程适合带可选择文字层的论文。扫描件可先做 OCR。图片中的栅格化标注通常保留原文，段落会按中文长度调整换行和字号。投稿行号、稠密公式和跨栏表格容易影响识别，核对实验数值时可直接看对照版。使用 `--only-include-translated-page` 时，上游 0.7.1 可能在写出选页后提示目录书签迁移失败。

## 许可证

本仓库的脚本、示例和模型配置采用 GNU AGPL v3.0（AGPL-3.0-only）。本工具调用独立发行的 PDFMathTranslate-next 2.10.2 与 BabelDOC 0.7.1。模型权重由 Ollama 获取，适用模型发布方的许可证。[仓库许可证](LICENSE) · [Qwen2.5 3B 模型许可](https://ollama.com/library/qwen2.5:3b)
