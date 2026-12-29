#!/usr/bin/env python3
"""Read a static HTML build without network calls or changes. Python 3.9+."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.anchors = set()
        self.links = []
        self.h1 = 0
        self.title = ""
        self.svg_depth = 0
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get("id"):
            self.ids[data["id"]] += 1
        if tag == "a":
            if data.get("name"):
                self.anchors.add(data["name"])
            if data.get("href") is not None:
                self.links.append((self.getpos()[0], data["href"].strip()))
        if tag == "h1":
            self.h1 += 1
        if tag == "svg":
            self.svg_depth += 1
        if tag == "title" and not self.svg_depth:
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "svg":
            self.svg_depth = max(0, self.svg_depth - 1)
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--origin", help="Also check absolute links to this origin")
    parser.add_argument("--base", default="/", help="URL path of the build root")
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error("Expected a directory containing rendered HTML")
    origin = (args.origin or "https://local.invalid").rstrip("/")
    host = urlsplit(origin)
    if host.scheme not in ("http", "https") or not host.netloc or host.path or host.query or host.fragment:
        parser.error("Use an HTTP(S) origin without a path")
    base = "/" + args.base.strip("/") + "/" if args.base.strip("/") else "/"
    files = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
             if p.is_file() and root in p.resolve().parents}
    pages = {}
    for name in sorted(files):
        if name.lower().endswith(".html"):
            page = Page()
            page.feed(files[name].read_text(encoding="utf-8"))
            page.close()
            pages[name] = page
    if not pages:
        parser.error("No rendered HTML pages found")

    graph = {name: set() for name in pages}
    errors, warnings = [], []
    titles = {}
    for name, page in pages.items():
        title = " ".join(page.title.split())
        if not title:
            errors.append(f"{name}: missing title")
        elif title in titles:
            warnings.append(f"{name}: same title as {titles[title]}")
        else:
            titles[title] = name
        if page.h1 != 1:
            warnings.append(f"{name}: found {page.h1} H1 elements")
        for ident, count in page.ids.items():
            if count > 1:
                errors.append(f"{name}: duplicate id {ident!r}")
        route = name[:-10] if name == "index.html" or name.endswith("/index.html") else name
        source = origin + base + quote(route)
        for line, href in page.links:
            where = f"{name}:{line} {href!r}"
            try:
                link = urlsplit(urljoin(source, href))
            except ValueError:
                errors.append(f"{where}: invalid URL")
                continue
            if link.scheme != host.scheme or link.netloc.lower() != host.netloc.lower():
                continue
            path = unquote(link.path or "/")
            if path == base.rstrip("/"):
                path = base
            if not path.startswith(base):
                warnings.append(f"{where}: outside mount path")
                continue
            rel = path[len(base):]
            choices = [rel + "index.html"] if not rel or rel.endswith("/") else [
                rel, rel + "/index.html", rel + ".html"]
            target = next((choice for choice in choices if choice in files), None)
            if target is None:
                errors.append(f"{where}: missing local destination")
                continue
            if target not in pages:
                continue
            graph[name].add(target)
            anchor = unquote(link.fragment.split(":~:text=")[0])
            dest = pages[target]
            if anchor and anchor.lower() != "top" and anchor not in dest.ids and anchor not in dest.anchors:
                errors.append(f"{where}: missing fragment in {target}")

    if "index.html" in pages:
        seen, stack = set(), ["index.html"]
        while stack:
            node = stack.pop()
            if node not in seen:
                seen.add(node)
                stack.extend(graph[node] - seen)
        for name in sorted(set(pages) - seen - {"404.html", "404/index.html"}):
            warnings.append(f"{name}: unreachable via static links from index.html")
    else:
        warnings.append("No root index.html, skipped reachability")
    for label, messages in [("ERROR", errors), ("WARN", warnings)]:
        for message in messages:
            print(label, message)
    print(f"{len(pages)} pages, {len(errors)} errors, {len(warnings)} warnings")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
