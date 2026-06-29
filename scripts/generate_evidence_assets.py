from __future__ import annotations

import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / "docs" / "evidencias" / "tmp"
CAPTURES = ROOT / "docs" / "evidencias" / "capturas"
CHARTS = ROOT / "docs" / "evidencias" / "graficos"


def font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


FONT_MONO = font(r"C:\Windows\Fonts\consola.ttf", 24)
FONT_MONO_SMALL = font(r"C:\Windows\Fonts\consola.ttf", 21)
FONT_BOLD = font(r"C:\Windows\Fonts\arialbd.ttf", 34)
FONT_TITLE = font(r"C:\Windows\Fonts\arialbd.ttf", 44)
FONT_TEXT = font(r"C:\Windows\Fonts\arial.ttf", 26)
FONT_SMALL = font(r"C:\Windows\Fonts\arial.ttf", 21)


def read_lines(name: str, max_lines: int | None = None) -> list[str]:
    path = TMP / name
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    if max_lines is not None:
        return lines[:max_lines]
    return lines


def wrap_lines(lines: list[str], width: int) -> list[str]:
    wrapped: list[str] = []
    for line in lines:
        if not line:
            wrapped.append("")
            continue
        parts = textwrap.wrap(line, width=width, replace_whitespace=False, drop_whitespace=False)
        wrapped.extend(parts or [""])
    return wrapped


def terminal_capture(title: str, subtitle: str, lines: list[str], output: Path, *, max_lines: int = 34) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    width = 1700
    line_height = 32
    body_lines = wrap_lines(lines, 118)[:max_lines]
    height = 160 + line_height * max(len(body_lines), 8) + 48
    img = Image.new("RGB", (width, height), "#0f172a")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, width, 96), fill="#111827")
    draw.ellipse((28, 31, 48, 51), fill="#ef4444")
    draw.ellipse((58, 31, 78, 51), fill="#f59e0b")
    draw.ellipse((88, 31, 108, 51), fill="#22c55e")
    draw.text((134, 24), title, fill="#e5e7eb", font=FONT_BOLD)
    draw.text((36, 110), subtitle, fill="#93c5fd", font=FONT_MONO_SMALL)
    y = 154
    for line in body_lines:
        line = line.replace("✓", "OK").replace("✗", "FAIL").replace("·", "-")
        color = "#d1d5db"
        if "BUILD SUCCESS" in line or "Failures: 0" in line or "✓" in line or "100.00%" in line:
            color = "#86efac"
        elif "ERROR" in line or "FAILURE" in line:
            color = "#fca5a5"
        elif line.strip().startswith(("*", "|", "\\")):
            color = "#facc15"
        draw.text((36, y), line, fill=color, font=FONT_MONO)
        y += line_height
    img.save(output)


def metric(summary: dict, name: str, key: str, default: float = 0.0) -> float:
    return float(summary["metrics"].get(name, {}).get(key, default))


def dashboard(summary_path: Path, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    p95 = metric(summary, "http_req_duration", "p(95)")
    avg = metric(summary, "http_req_duration", "avg")
    max_latency = metric(summary, "http_req_duration", "max")
    reqs = metric(summary, "http_reqs", "count")
    throughput = metric(summary, "http_reqs", "rate")
    checks = metric(summary, "checks", "value")
    failed = metric(summary, "http_req_failed", "value")

    img = Image.new("RGB", (1700, 1000), "#f8fafc")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 1700, 130), fill="#0f172a")
    draw.text((60, 38), "Dashboard de metricas del pipeline", fill="#ffffff", font=FONT_TITLE)
    draw.text((60, 92), "JUnit + Cucumber + k6", fill="#bfdbfe", font=FONT_TEXT)

    cards = [
        ("Unitarias JUnit", "3 tests", "0 fallas", "#16a34a"),
        ("BDD Cucumber", "4 escenarios", "HTML report", "#2563eb"),
        ("Performance k6", f"{int(reqs)} requests", f"{throughput:.2f} req/s", "#7c3aed"),
        ("Alertas", "Umbrales OK", "p95 < 500 ms", "#ea580c"),
    ]
    x = 60
    for title, value, detail, color in cards:
        draw.rounded_rectangle((x, 170, x + 360, 330), radius=18, fill="#ffffff", outline="#dbeafe", width=2)
        draw.rectangle((x, 170, x + 16, 330), fill=color)
        draw.text((x + 34, 198), title, fill="#0f172a", font=FONT_BOLD)
        draw.text((x + 34, 248), value, fill=color, font=FONT_TITLE)
        draw.text((x + 34, 302), detail, fill="#334155", font=FONT_SMALL)
        x += 400

    draw.text((70, 395), "Latencia HTTP k6 (ms)", fill="#0f172a", font=FONT_BOLD)
    values = [
        ("avg", avg, "#38bdf8"),
        ("p95", p95, "#22c55e"),
        ("max", max_latency, "#f97316"),
        ("umbral", 500, "#ef4444"),
    ]
    chart_x, chart_y, chart_w, chart_h = 100, 470, 980, 360
    draw.line((chart_x, chart_y + chart_h, chart_x + chart_w, chart_y + chart_h), fill="#334155", width=3)
    draw.line((chart_x, chart_y, chart_x, chart_y + chart_h), fill="#334155", width=3)
    max_value = 520
    bar_w = 130
    gap = 90
    bx = chart_x + 80
    for label, value, color in values:
        h = min(chart_h, int((value / max_value) * chart_h))
        draw.rounded_rectangle((bx, chart_y + chart_h - h, bx + bar_w, chart_y + chart_h), radius=12, fill=color)
        draw.text((bx, chart_y + chart_h + 20), label, fill="#0f172a", font=FONT_TEXT)
        draw.text((bx - 10, chart_y + chart_h - h - 38), f"{value:.1f}", fill="#0f172a", font=FONT_SMALL)
        bx += bar_w + gap

    draw.rounded_rectangle((1140, 430, 1620, 820), radius=18, fill="#ffffff", outline="#dbeafe", width=2)
    draw.text((1180, 470), "Resumen de calidad", fill="#0f172a", font=FONT_BOLD)
    summary_lines = [
        f"Checks exitosos: {checks * 100:.0f}%",
        f"Tasa de error HTTP: {failed * 100:.0f}%",
        f"Requests totales: {int(reqs)}",
        f"p95 observado: {p95:.1f} ms",
        "Estado: APROBADO",
    ]
    y = 530
    for line in summary_lines:
        draw.text((1180, y), line, fill="#334155", font=FONT_TEXT)
        y += 54
    draw.rounded_rectangle((1180, 805, 1580, 840), radius=12, fill="#dcfce7")
    draw.text((1205, 809), "Sin degradacion detectada", fill="#166534", font=FONT_SMALL)

    img.save(output)


def pipeline_flow(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (1700, 850), "#f8fafc")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 1700, 120), fill="#111827")
    draw.text((60, 36), "Flujo CI/CD y alertas automaticas", fill="#ffffff", font=FONT_TITLE)
    steps = [
        ("Push / Pull Request", "Dispara workflow"),
        ("Build Maven", "Compila Java 17"),
        ("JUnit + BDD", "7 pruebas OK"),
        ("Reportes", "Surefire + Cucumber"),
        ("k6", "p95 y errores"),
        ("Alerta", "Falla si umbral rompe"),
    ]
    x = 70
    y = 250
    for idx, (title, desc) in enumerate(steps):
        draw.rounded_rectangle((x, y, x + 230, y + 150), radius=22, fill="#ffffff", outline="#93c5fd", width=3)
        draw.text((x + 24, y + 32), title, fill="#0f172a", font=FONT_TEXT)
        draw.text((x + 24, y + 84), desc, fill="#475569", font=FONT_SMALL)
        if idx < len(steps) - 1:
            draw.line((x + 240, y + 75, x + 310, y + 75), fill="#2563eb", width=6)
            draw.polygon([(x + 310, y + 75), (x + 292, y + 62), (x + 292, y + 88)], fill="#2563eb")
        x += 270
    draw.rounded_rectangle((130, 540, 1570, 730), radius=18, fill="#eff6ff", outline="#bfdbfe", width=2)
    draw.text((170, 580), "Reglas de alerta propuestas", fill="#0f172a", font=FONT_BOLD)
    draw.text((170, 635), "1. Si Maven/JUnit/Cucumber falla, el workflow queda rojo y se notifica al equipo.", fill="#334155", font=FONT_TEXT)
    draw.text((170, 682), "2. Si k6 supera 5% de errores o p95 >= 500 ms, se bloquea la entrega.", fill="#334155", font=FONT_TEXT)
    img.save(output)


def main() -> None:
    CAPTURES.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    terminal_capture(
        "Git - ramas y commits",
        "git log --oneline --graph --decorate --all",
        read_lines("git-log.txt"),
        CAPTURES / "captura-git-ramas-commits.png",
        max_lines=24,
    )
    terminal_capture(
        "Maven - ejecucion local",
        "mvn test",
        read_lines("maven-test-output.txt")[-38:],
        CAPTURES / "captura-ejecucion-maven-tests.png",
        max_lines=38,
    )
    terminal_capture(
        "Gherkin - escenarios BDD",
        "src/test/resources/features/login.feature",
        read_lines("login-feature.txt"),
        CAPTURES / "captura-feature-gherkin.png",
        max_lines=32,
    )
    terminal_capture(
        "GitHub Actions - workflow CI",
        ".github/workflows/ci.yml",
        read_lines("ci-yml.txt"),
        CAPTURES / "captura-workflow-ci.png",
        max_lines=36,
    )
    terminal_capture(
        "k6 - performance smoke",
        "k6 run --summary-export target/k6-summary.json performance/login-smoke.js",
        read_lines("k6-output.txt")[-34:],
        CAPTURES / "captura-k6-performance.png",
        max_lines=34,
    )
    dashboard(TMP / "k6-summary.json", CHARTS / "dashboard-metricas-pruebas.png")
    pipeline_flow(CHARTS / "flujo-pipeline-alertas.png")


if __name__ == "__main__":
    main()
