from html.parser import HTMLParser
from pathlib import Path
import re
import sys


CSS = """<style id="persian-rtl-fix">
.jp-RenderedMarkdown {
  font-family: "Vazirmatn", "IRANSans", Tahoma, system-ui, sans-serif;
}

.jp-RenderedMarkdown h1,
.jp-RenderedMarkdown h2,
.jp-RenderedMarkdown h3,
.jp-RenderedMarkdown h4,
.jp-RenderedMarkdown h5,
.jp-RenderedMarkdown h6,
.jp-RenderedMarkdown p,
.jp-RenderedMarkdown ul,
.jp-RenderedMarkdown ol,
.jp-RenderedMarkdown ul li,
.jp-RenderedMarkdown ol li,
.jp-RenderedMarkdown blockquote,
.jp-RenderedMarkdown table {
  direction: rtl !important;
  text-align: right !important;
  unicode-bidi: plaintext !important;
}

.jp-RenderedMarkdown ul,
.jp-RenderedMarkdown ol {
  padding-left: 0;
  padding-right: 2em;
}

.jp-RenderedMarkdown table {
  margin-left: auto;
  margin-right: auto;
  max-width: 100%;
}

.jp-RenderedMarkdown th,
.jp-RenderedMarkdown td {
  direction: rtl !important;
  text-align: right !important;
  unicode-bidi: plaintext !important;
}

.jp-CodeCell,
.jp-CodeCell .jp-InputArea,
.jp-CodeCell .jp-OutputArea,
.jp-Cell-inputWrapper,
.jp-Cell-outputWrapper,
.jp-OutputArea-output,
.jp-RenderedText,
.jp-RenderedLatex,
.jp-RenderedMarkdown pre,
.jp-RenderedMarkdown code,
.jp-OutputArea figure,
.jp-RenderedImage,
.jp-RenderedImage figure,
.jp-RenderedImage canvas,
.jp-RenderedImage svg,
.MathJax,
.MathJax_Display,
.MathJax_SVG,
.mjx-chtml {
  direction: ltr !important;
  text-align: left !important;
  unicode-bidi: isolate !important;
}

@page {
  size: A4;
  margin: 16mm;
}

@media print {
  .jp-RenderedMarkdown h1,
  .jp-RenderedMarkdown h2,
  .jp-RenderedMarkdown h3,
  .jp-RenderedMarkdown h4,
  .jp-RenderedMarkdown h5,
  .jp-RenderedMarkdown h6 {
    break-after: avoid;
    page-break-after: avoid;
  }

  figure,
  .jp-RenderedMarkdown table,
  .jp-RenderedMarkdown pre,
  .jp-CodeCell pre,
  .jp-OutputArea figure {
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .jp-RenderedMarkdown p,
  .jp-RenderedMarkdown li {
    orphans: 3;
    widows: 3;
  }
}
</style>"""

STYLE_BLOCK = re.compile(
    r'(?:\r?\n)?<style\b(?=[^>]*\bid=["\']persian-rtl-fix["\'])[^>]*>.*?</style\s*>(?:\r?\n)?',
    re.IGNORECASE | re.DOTALL,
)
PERSIAN = re.compile(r"[\u0600-\u06ff]")
LEFT_ALIGN = re.compile(r"(?:^|;)\s*text-align\s*:\s*left\b", re.IGNORECASE)
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class MarkdownOverrideCounter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.contexts = []
        self.count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set((attrs.get("class") or "").split())
        if tag == "div" and "jp-RenderedMarkdown" in classes:
            context = {"persian": False, "overrides": 0}
            self.contexts.append(context)
        else:
            context = self.contexts[-1] if self.contexts else None

        if context:
            style = attrs.get("style", "")
            is_ltr = attrs.get("dir", "").strip().lower() == "ltr"
            is_left = bool(LEFT_ALIGN.search(style))
            if is_ltr or is_left:
                context["overrides"] += 1

        if tag not in VOID_TAGS:
            self.stack.append((tag, context if tag == "div" and "jp-RenderedMarkdown" in classes else None))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                closed = self.stack[index:]
                del self.stack[index:]
                for _, context in reversed(closed):
                    if context is not None:
                        if context["persian"]:
                            self.count += context["overrides"]
                        if context in self.contexts:
                            self.contexts.remove(context)
                return

    def handle_data(self, data):
        if PERSIAN.search(data):
            for context in self.contexts:
                context["persian"] = True


def apply_fix(path):
    original = path.read_bytes()
    html = original.decode("utf-8")
    counter = MarkdownOverrideCounter()
    counter.feed(html)
    counter.close()

    backup = path.with_suffix(path.suffix + ".bak")
    if not backup.exists():
        backup.write_bytes(original)

    html = STYLE_BLOCK.sub("", html)
    head_close = re.search(r"</head\s*>", html, re.IGNORECASE)
    if not head_close:
        raise ValueError("Notebook HTML has no closing </head> tag.")
    html = html[:head_close.start()] + CSS + "\n" + html[head_close.start():]
    path.write_bytes(html.encode("utf-8"))
    print("Inline LTR overrides in Persian Markdown blocks:", counter.count)
    print("Updated:", path)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("Notebook.html")
    apply_fix(target)
