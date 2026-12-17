import argparse, json, sys
from .core import analyze, demo, grafico_svg
from .server import serve
from .web import I18N

VERSION = "ara1058 1.0.0"


def _print(result, lang):
    t = I18N[lang]
    print(f"ARA 1058 — {t['title']} (2026-12-17)")
    for b in result["batches"]:
        acts = "; ".join(t[a] for a in b["actions"])
        print(f"- {b['name']:<18} {t[b['material']]:<12} {b['score']:>5} {t[b['level']]:<9} {acts}")
    print(f"{t['weighted']}: {result['weighted_risk']} · {t['total']}: {result['total_kg']} · {t['worst']}: {result['worst']}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="ara1058", description="ARA 1058 Recycling Guardian")
    p.add_argument("--version", action="store_true")
    p.add_argument("--lang", choices=("en", "pt", "es"), default="en")
    sub = p.add_subparsers(dest="cmd")
    for name in ("demo", "serve"):
        s = sub.add_parser(name); s.add_argument("--lang", choices=("en", "pt", "es"), default=None)
    s = sub.add_parser("analyze"); s.add_argument("file")
    s.add_argument("--lang", choices=("en", "pt", "es"), default=None)
    s = sub.add_parser("grafico"); s.add_argument("out", nargs="?", default="assets/grafico.svg")
    a = p.parse_args(argv)
    lang = getattr(a, "lang", None) or "en"
    if a.version:
        print(VERSION); return 0
    if a.cmd == "demo" or a.cmd is None:
        _print(demo(), lang)
    elif a.cmd == "analyze":
        with open(a.file, encoding="utf-8") as f:
            data = json.load(f)
        _print(analyze(data.get("batches", data)), lang)
    elif a.cmd == "grafico":
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print(a.out)
    elif a.cmd == "serve":
        serve()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
