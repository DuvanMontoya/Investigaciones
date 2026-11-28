"""Comprueba el inventario de procedencia y la navegación de la edición pública."""
import csv
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        for key in ("href", "src", "data-archivo"):
            if key in attributes:
                self.targets.append(attributes[key])


def markdown_slug(text):
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def check_document(path):
    source = path.read_text(encoding="utf-8-sig")
    if path.suffix == ".html":
        html = Links()
        html.feed(source)
        links, anchors = html.targets, html.ids
    else:
        # La edición codifica los espacios y paréntesis del nombre de archivo como URL.
        links = re.findall(r"\]\(([^\s)]+)\)", source)
        anchors = {markdown_slug(title) for title in re.findall(r"^#+ (.+)$", source, re.M)}
    for link in links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        if not url.path and url.fragment and unquote(url.fragment) not in anchors:
            raise ValueError(f"Sección inexistente en {path.name}: {link}")
        if url.path:
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"Enlace sin destino en {path.relative_to(ROOT)}: {link}")
    return len(links)


def main():
    with (ROOT / "archivo/PROCEDENCIA.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    seen = set()
    for row in rows:
        name = row["archivo_publico"]
        path = (ROOT / name).resolve()
        if name in seen or not path.is_relative_to(ROOT):
            raise ValueError(f"Ruta inválida o repetida: {name}")
        seen.add(name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256_publico"]:
            raise ValueError(f"Huella incorrecta: {name}")
    projects = sorted(folder for group in ("proyectos", "complementarios")
                      for folder in (ROOT / group).iterdir() if folder.is_dir())
    docs = ROOT / "docs"
    catalog = docs / "catalogo.html"
    documents = [ROOT / "README.md", *sorted(docs.glob("*.html")), *sorted(docs.glob("*.md"))]
    catalog_links = Links()
    catalog_links.feed(catalog.read_text(encoding="utf-8"))
    targets = set(catalog_links.targets)
    for folder in projects:
        index = folder / "README.md"
        if f"../{index.relative_to(ROOT).as_posix()}" not in targets:
            raise ValueError(f"Falta una ficha en el catálogo: {folder.name}")
        documents.extend([index, folder / "VERSION.md"])
    documents.append(ROOT / "proyectos/negative-binomial-mle/reproduccion_local/README.md")
    links = sum(check_document(path) for path in documents)
    print(f"{len(projects)} fichas, {len(rows)} huellas y {links} enlaces editoriales comprobados.")


if __name__ == "__main__":
    main()
