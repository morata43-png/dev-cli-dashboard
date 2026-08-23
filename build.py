"""Build script: render Jinja2 templates to static HTML in dist/.

Run: python3 build.py
"""
from pathlib import Path

PRODUCTS = [
    {
        "id": "codequality-rs",
        "name": "codequality-rs",
        "tagline": "Fast code quality analyzer for Python. Built in Rust, 133x faster than alternatives.",
        "install": "pipx install codequality-rs",
        "pypi": "https://pypi.org/project/codequality-rs/",
        "github": "https://github.com/morata43-png/codequality-rs",
        "category": "Linter",
        "free": True,
    },
    {
        "id": "codecrawler-rs",
        "name": "codecrawler-rs",
        "tagline": "Lightning-fast code search. BM25 relevance ranking, ripgrep-like speed.",
        "install": "pipx install codecrawler-rs",
        "pypi": "https://pypi.org/project/codecrawler-rs/",
        "github": "https://github.com/morata43-png/codecrawler-rs",
        "category": "Search",
        "free": True,
    },
    {
        "id": "pydox",
        "name": "pydox",
        "tagline": "Python documentation generator. Google/NumPy/Sphinx docstring support.",
        "install": "pipx install pydox",
        "pypi": "https://pypi.org/project/pydox/",
        "github": "https://github.com/morata43-png/pydox",
        "category": "Documentation",
        "free": True,
    },
    {
        "id": "transcribeai",
        "name": "transcribeai",
        "tagline": "Whisper-based audio transcription. 100% local, no API costs.",
        "install": "pipx install transcribeai",
        "pypi": "https://pypi.org/project/transcribeai/",
        "github": "https://github.com/morata43-png/transcribeai",
        "category": "Audio",
        "free": True,
    },
    {
        "id": "localink",
        "name": "localink",
        "tagline": "Local-first bookmark manager. SQLite-backed, CLI + browser extension.",
        "install": "pipx install localink",
        "pypi": "https://pypi.org/project/localink/",
        "github": "https://github.com/morata43-png/localink",
        "category": "Productivity",
        "free": True,
    },
]

ROOT = Path(__file__).parent
APP = ROOT / "app"
DIST = ROOT / "dist"

# Read templates and assets
index_html = (APP / "templates" / "index.html").read_text()
style_css = (APP / "static" / "style.css").read_text()
favicon_svg = (APP / "static" / "favicon.svg").read_text()


# Simple template renderer (avoids Jinja2 dependency)
def render(template: str, **kwargs) -> str:
    result = template
    for key, value in kwargs.items():
        result = result.replace(f"{{{{ {key} }}}}", str(value))
    return result


# Render index.html (manually fill in all placeholders)
substitutions = {
    "products": PRODUCTS,
    "category1": PRODUCTS[0]["category"],
    "name1": PRODUCTS[0]["name"],
    "tagline1": PRODUCTS[0]["tagline"],
    "install1": PRODUCTS[0]["install"],
    "pypi1": PRODUCTS[0]["pypi"],
    "github1": PRODUCTS[0]["github"],
    "category2": PRODUCTS[1]["category"],
    "name2": PRODUCTS[1]["name"],
    "tagline2": PRODUCTS[1]["tagline"],
    "install2": PRODUCTS[1]["install"],
    "pypi2": PRODUCTS[1]["pypi"],
    "github2": PRODUCTS[1]["github"],
    "category3": PRODUCTS[2]["category"],
    "name3": PRODUCTS[2]["name"],
    "tagline3": PRODUCTS[2]["tagline"],
    "install3": PRODUCTS[2]["install"],
    "pypi3": PRODUCTS[2]["pypi"],
    "github3": PRODUCTS[2]["github"],
    "category4": PRODUCTS[3]["category"],
    "name4": PRODUCTS[3]["name"],
    "tagline4": PRODUCTS[3]["tagline"],
    "install4": PRODUCTS[3]["install"],
    "pypi4": PRODUCTS[3]["pypi"],
    "github4": PRODUCTS[3]["github"],
    "category5": PRODUCTS[4]["category"],
    "name5": PRODUCTS[4]["name"],
    "tagline5": PRODUCTS[4]["tagline"],
    "install5": PRODUCTS[4]["install"],
    "pypi5": PRODUCTS[4]["pypi"],
    "github5": PRODUCTS[4]["github"],
}

# Replace the Jinja for loop with manually rendered HTML
products_html = []
for p in PRODUCTS:
    products_html.append(f"""
      <article class="product-card">
        <span class="product-category">{p["category"]}</span>
        <h3>{p["name"]}</h3>
        <p>{p["tagline"]}</p>
        <pre><code>{p["install"]}</code></pre>
        <div class="product-links">
          <a href="{p["pypi"]}">PyPI →</a>
          <a href="{p["github"]}">GitHub →</a>
        </div>
        <span class="product-free">Free forever</span>
      </article>""")

# Replace the products grid block
import re

products_block = re.search(
    r'<div class="products-grid">.*?</div>\s*</section>',
    index_html,
    re.DOTALL,
)

if products_block:
    index_html = index_html.replace(
        products_block.group(0),
        '<div class="products-grid">\n    ' + ''.join(products_html) + '\n    </div>\n  </section>',
    )

# Now substitute all remaining placeholders
index_rendered = render(index_html, **substitutions)

# Write
DIST.mkdir(exist_ok=True)
(DIST / "index.html").write_text(index_rendered)
(DIST / "styles.css").write_text(style_css)
(DIST / "favicon.svg").write_text(favicon_svg)

print(f"Built static site in {DIST}")
print(f"  index.html: {len(index_rendered)} bytes")
print(f"  styles.css: {len(style_css)} bytes")
