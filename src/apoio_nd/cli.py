import argparse, json, sys
from .core import analyze, chart_svg, demo_data
from .server import serve

TITLES = {"en": "ARA 1178 — Neurodiversity Support (demo, 2026-12-17)",
          "pt": "ARA 1178 — Apoio de Neurodiversidade (demo, 2026-12-17)",
          "es": "ARA 1178 — Apoyo a la Neurodiversidad (demo, 2026-12-17)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for it in summary["items"]:
        print(f"- {it['area']:<11} urgency {it['urgency']:.0f}  coverage {it['value']:>3}%  "
              f"{it['tag']:<8} {it['detail']}")
    print(f"coverage {summary['score']}% ({summary['level']}) · "
          f"{summary['covered']}/{summary['count']} needs covered · {summary['gaps']} gaps · "
          f"{summary['supports']} supporters · tips: {', '.join(summary['tips'])}")
    print("Note: it does not diagnose; it only maps the support you describe.")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1178 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1178")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "support", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_data()), a.lang)
        elif a.cmd == "support":
            if not a.arg:
                print("usage: ara1178 support exemplo/rede.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                show(analyze(json.load(f)), a.lang)
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
