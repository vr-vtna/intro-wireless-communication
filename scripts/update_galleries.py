"""Embed generated figures in chapter and root README galleries."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- BEGIN GENERATED GALLERY -->"
END = "<!-- END GENERATED GALLERY -->"

def update(path, lines):
    text = path.read_text()
    if START in text:
        text = text.split(START, 1)[0] + text.split(END, 1)[1]
    text = text.replace("Static figure exports are pending.", "").rstrip()
    path.write_text(text + "\n\n" + START + "\n" + "\n".join(lines) + "\n" + END + "\n")

def main():
    root_lines = ["## Visual gallery"]
    for module in sorted(ROOT.glob("[0-9][0-9]_*")):
        figures = sorted((module / "visuals").glob("*.png"))
        if not figures:
            raise RuntimeError(f"No figures generated for {module.name}")
        lines = ["## Visual gallery"]
        for figure in figures:
            title = figure.stem.replace("_", " ")
            lines += [f"### {title}", f"![{title}](visuals/{figure.name})",
                      f"[SVG version](visuals/{figure.with_suffix('.svg').name})", ""]
        update(module / "README.md", lines)
        figure = figures[0]
        root_lines += [f"### [{module.name.replace('_', ' ')}]({module.name}/README.md)",
                       f"![{figure.stem}]({figure.relative_to(ROOT).as_posix()})", ""]
    update(ROOT / "README.md", root_lines)

if __name__ == "__main__":
    main()
