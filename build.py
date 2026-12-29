"""Genera el micrositio estático con Python 3 y su biblioteca estándar."""

import json
import re
import sys
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from textwrap import indent
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
PUBLIC = ROOT / "public"
PAGES = SRC / "pages"
TEMPLATES = SRC / "templates"
DEFAULT = "es"
LANGUAGE_NAMES = {"es": "Español", "en": "English", "pt": "Português (Brasil)"}
EXTRAS = ("head_extra", "header_extra", "footer_extra")


def read(path):
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"{path}: archivo vacío")
    return text


def object_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"clave repetida: {key}")
        fields[key] = value
    return fields


def config(text):
    data = json.loads(text, object_pairs_hook=object_fields)
    if not isinstance(data, dict):
        raise ValueError("se esperaba un objeto JSON")
    return data


def check_text(fields):
    for key, value in fields.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key}: se esperaba texto no vacío")


def translations(code):
    path = SRC / "i18n" / f"{code}.json"
    try:
        labels = config(read(path))
        menu = labels.pop("menu", None)
        if not isinstance(menu, dict) or "/" not in menu:
            raise ValueError("el menú debe incluir la portada /")
        check_text(menu)
        check_text(labels)
        if not re.fullmatch(r"[a-z]{2,3}", code) or not re.fullmatch(
            code + r"(?:-[a-zA-Z0-9]{2,8})*", labels.get("lang", "")
        ):
            raise ValueError(f"lang incompatible con el idioma {code}")
        if "site_title" not in labels:
            raise ValueError("falta site_title")
        for route in menu:
            if not re.fullmatch(r"/(?:[\w-]+/)*(?:[\w-]+\.html)?", route):
                raise ValueError(f"ruta de menú inválida: {route}")
        # El nombre de la biblioteca conserva las comillas literales en el párrafo.
        return {k: escape(v, quote=k != "bc_name") for k, v in labels.items()}, menu
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error


def page_source(path):
    text = read(path)
    metadata, separator, body = text[4:].partition("\n---\n")
    if not text.startswith("---\n") or not separator or not body.strip():
        raise ValueError("se requieren metadatos JSON entre líneas --- y contenido HTML")
    meta = config(metadata)
    unknown = meta.keys() - {"title", "description", "title_suffix", "header", "footer", *EXTRAS}
    if unknown:
        raise ValueError(f"campos desconocidos: {', '.join(sorted(unknown))}")
    for field in ("title", "description"):
        if field not in meta:
            raise ValueError(f"falta {field}")
    for component in ("header", "footer"):
        meta.setdefault(component, component + ".html")
        if meta[component] is None:
            if component + "_extra" in meta:
                raise ValueError(f"{component} desactivado con fragmento adicional")
            del meta[component]
    check_text(meta)
    return meta, body.rstrip("\n")


def substitute(text, values, source):
    try:
        return Template(text).substitute(values)
    except KeyError as error:
        raise ValueError(f"{source}: variable sin definir {error}") from error
    except ValueError as error:
        raise ValueError(f"{source}: {error}") from error


def template(name, values):
    if not re.fullmatch(r"[\w-]+\.html", name):
        raise ValueError(f"nombre de plantilla inválido: {name}")
    path = TEMPLATES / name
    return substitute(read(path), values, path).rstrip("\n")


def prefix(code):
    return "" if code == DEFAULT else "/" + code


def normalize_route(path):
    return path[:-len("index.html")] if path.endswith("/index.html") else path


def route(path):
    return normalize_route("/" + path.as_posix())


def navigation(code, current, menu, values):
    items = []
    parents = sorted((u for u in menu if u != current and current.startswith(u)), key=len)
    section = parents[-1] if parents and current not in menu else None
    for url, label in menu.items():
        href = prefix(code) + url
        active = ""
        if current == url:
            active = ' aria-current="page"'
        elif url == section and url != "/":
            active = ' aria-current="true"'
        items.append(f'  <li><a href="{href}"{active}>{escape(label)}</a></li>')
    listing = template("menu.html", {"items": "\n".join(items)})
    values["menu"] = indent(listing, "      ")
    values["mobile_menu"] = indent(listing, "        ")
    values["parents"] = " / ".join(
        f'<a href="{prefix(code)}{url}">{escape(menu[url])}</a>' for url in parents
    )
    values["trail"] = indent(template("trail.html", values), "    ")
    values["terms_current"] = ' aria-current="page"' if current == "/condiciones-de-uso.html" else ""


def language_links(code, page, locales):
    # Solo las rutas que existen en más de un idioma tienen equivalencias.
    alternates, links = [], []
    for other, (labels, _) in locales.items():
        if not (PAGES / other / page).is_file():
            continue
        lang = labels["lang"]
        url = escape(prefix(other) + route(page))
        alternates.append(f'  <link rel="alternate" hreflang="{lang}" href="{url}">\n')
        name = escape(LANGUAGE_NAMES.get(other, lang))
        active = ' aria-current="true"' if other == code else ""
        links.append(
            f'<a lang="{lang}" hreflang="{lang}" href="{url}" '
            f'aria-label="{name}" title="{name}"{active}>{other.upper()}</a>'
        )
    if len(links) < 2:
        return "", ""
    label = locales[code][0]["language_nav"]
    items = indent(" ·\n".join(links), "  ")
    selector = f'<div class="languages" role="group" aria-label="{label}">\n{items}\n</div>\n'
    return "".join(alternates), indent(selector, "      ")


def localize_links(body, code, routes):
    # Solo prefijar rutas de página. Dejar intactos los fragmentos y las consultas.
    def replace(match):
        start, path = match.groups()
        if normalize_route(path) in routes:
            return start + prefix(code) + path
        return match.group()

    return re.sub(r"""(<a\b[^>]*?\shref\s*=\s*["'])(/[^"'?#]*)""", replace, body, flags=re.I)


def render(code, page, locales, routes):
    path = PAGES / code / page
    meta, body = page_source(path)
    labels, menu = locales[code]
    values = dict(labels, home=prefix(code) + "/", title=escape(meta["title"]),
                  description=escape(meta["description"]))
    values["title_suffix"] = escape(meta["title_suffix"]) if "title_suffix" in meta else labels["site_title"]
    navigation(code, route(page), menu, values)
    values["alternates"], values["languages"] = language_links(code, page, locales)
    values["content"] = indent(substitute(localize_links(body, code, routes), values, path), "    ")
    for field in (*EXTRAS, "header", "footer"):
        values[field] = indent(template(meta[field], values), "  ") + "\n" if field in meta else ""
    html = template("layout.html", values) + "\n"
    unresolved = re.search(r"\$\{?[a-zA-Z_]\w*\}?", html)
    if unresolved:
        raise ValueError(f"variable sin resolver: {unresolved.group()}")
    return html


class References(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id":
                if not value or value in self.ids:
                    raise ValueError(f"id vacío o duplicado: {value}")
                self.ids.add(value)
            if name in ("href", "src", "poster"):
                if not value or value == "#":
                    raise ValueError(f"{tag}: {name} vacío")
                self.links.append(value)


def validate(pages, assets):
    # Verificar contra la generación nueva, sin depender de archivos viejos en public/.
    for url, page in pages.items():
        for link in page.links:
            target = urlsplit(link)
            if target.scheme or target.netloc:
                continue
            dest = normalize_route(unquote(target.path) or url)
            if dest in assets:
                continue
            if dest not in pages:
                raise ValueError(f"{url}: destino local inexistente o sin ruta raíz: {link}")
            if target.fragment and unquote(target.fragment) not in pages[dest].ids:
                raise ValueError(f"{url}: ancla inexistente: {link}")


def static_files():
    assets = {}
    for path in sorted((SRC / "assets").rglob("*")):
        relative = path.relative_to(SRC)
        if any(p.startswith(".") for p in relative.parts) or path.name.endswith(("~", ".bak", ".tmp")):
            continue
        if path.is_symlink():
            raise ValueError(f"recurso con enlace simbólico: {path}")
        if path.is_file():
            assets["/" + relative.as_posix()] = path
    assets["/robots.txt"] = SRC / "robots.txt"
    for required in ("/robots.txt", "/assets/vendor/bootstrap/LICENSE"):
        if required not in assets or not assets[required].is_file():
            raise ValueError(f"falta src{required}")
    return assets


def write_files(files):
    # Nunca vaciar public/ ni seguir enlaces simbólicos hacia otros archivos.
    for relative in files:
        dest = PUBLIC / relative
        if dest.resolve() != dest or (dest.exists() and not dest.is_file()):
            raise ValueError(f"destino no seguro: {dest}")
    for relative, data in files.items():
        dest = PUBLIC / relative
        if not dest.exists() or dest.read_bytes() != data:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)


def build():
    sources = sorted(PAGES.rglob("*.html"))
    for required in ("index.html", "404.html"):
        path = PAGES / DEFAULT / required
        if not path.is_file():
            raise ValueError(f"falta {path}")
    codes = sorted({path.relative_to(PAGES).parts[0] for path in sources},
                   key=lambda code: (code != DEFAULT, code))
    routes = {route(Path(*path.relative_to(PAGES).parts[1:])) for path in sources}
    locales = {code: translations(code) for code in codes}
    assets = static_files()
    files = {Path(url[1:]): path.read_bytes() for url, path in assets.items()}
    pages = {}
    for path in sources:
        code, *parts = path.relative_to(PAGES).parts
        page = Path(*parts)
        output = page if code == DEFAULT else Path(code) / page
        try:
            if output in files:
                raise ValueError(f"destino duplicado: {output}")
            html = render(code, page, locales, routes)
            pages[route(output)] = References(html)
            files[output] = html.encode("utf-8")
        except (ValueError, KeyError) as error:
            raise ValueError(f"{path}: {error}") from error
    validate(pages, assets)
    write_files(files)
    print(f"public/ · {len(pages)} páginas ({', '.join(codes)}) y {len(assets)} recursos. Enlaces internos verificados.")


if __name__ == "__main__":
    try:
        build()
    except (ValueError, OSError) as error:
        sys.exit(f"Error de generación: {error}")
