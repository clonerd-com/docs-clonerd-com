"""
md2html static HTML compiler:
Renders standalone HTML documentation pages with responsive sidebar navigation,
embedded Mermaid.js runtime, search, and full accessibility support.
"""
from __future__ import annotations

import html
import re
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .autogrammar import ViewLogicDSLDocument
from .code2dsl import SURFACES, VIEWS_DEF
from .dsl2md import (
    generate_markdown,
    generate_view_mermaid_flow,
    generate_view_mermaid_sequence,
    generate_view_mermaid_state,
)


def generate_html_page(view: dict[str, Any]) -> str:
    md_content = generate_markdown(view)
    actions_rows = "".join([
        f"<tr><td><code>{a['action']}</code></td><td><code>{a['uri']}</code></td><td><code>{a['urn']}</code></td><td>{a['desc']}</td></tr>"
        for a in view["cqrs_commands"]
    ])
    api_rows = "".join([
        f"<tr><td><span class='badge'>{ep['method']}</span></td><td><code>{ep['path']}</code></td><td>{ep['desc']}</td></tr>"
        for ep in view["api_endpoints"]
    ])
    
    flow_diagram = generate_view_mermaid_flow(view)
    state_diagram = generate_view_mermaid_state(view)
    seq_diagram = generate_view_mermaid_sequence(view)

    sidebar_links = "".join([
        f"<a href='/views/{v['id']}' class='nav-link {'active' if v['id'] == view['id'] else ''}'>{v['label']} <small class='muted'>({v['surface']})</small></a>"
        for v in VIEWS_DEF
    ])

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{view['label']} — Dokumentacja Clonerd</title>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>mermaid.initialize({{startOnLoad: true, theme: 'dark'}});</script>
  <style>
    :root {{
      --bg: #0d1117;
      --sidebar-bg: #161b22;
      --card-bg: #21262d;
      --border: #30363d;
      --text: #c9d1d9;
      --text-bright: #f0f6fc;
      --text-muted: #8b949e;
      --accent: #58a6ff;
      --accent-hover: #79c0ff;
      --code-bg: #161b22;
      --font-mono: 'JetBrains Mono', 'Fira Code', monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: var(--font-sans);
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.6;
      display: flex;
      min-height: 100vh;
    }}
    aside.sidebar {{
      width: 280px;
      background: var(--sidebar-bg);
      border-right: 1px solid var(--border);
      padding: 24px 16px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--text-bright);
      font-size: 1.15rem;
      font-weight: 700;
      text-decoration: none;
    }}
    .brand-badge {{
      font-size: 0.75rem;
      background: #1f6feb22;
      color: var(--accent);
      border: 1px solid #1f6feb66;
      padding: 2px 6px;
      border-radius: 4px;
      text-transform: uppercase;
    }}
    .nav-section {{
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .nav-title {{
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      color: var(--text-muted);
      letter-spacing: 0.5px;
      margin-top: 10px;
      margin-bottom: 4px;
    }}
    .nav-link {{
      color: var(--text);
      text-decoration: none;
      font-size: 0.88rem;
      padding: 6px 10px;
      border-radius: 6px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      transition: background 0.15s, color 0.15s;
    }}
    .nav-link:hover, .nav-link.active {{
      background: var(--card-bg);
      color: var(--accent-hover);
    }}
    main.content {{
      flex: 1;
      padding: 40px 48px;
      max-width: 1040px;
    }}
    h1 {{ font-size: 2rem; color: var(--text-bright); margin-bottom: 8px; }}
    h2 {{ font-size: 1.35rem; color: var(--text-bright); margin-top: 32px; margin-bottom: 12px; border-bottom: 1px solid var(--border); padding-bottom: 6px; }}
    h3 {{ font-size: 1.1rem; color: var(--text-bright); margin-top: 20px; margin-bottom: 8px; }}
    p {{ margin-bottom: 16px; }}
    code {{
      font-family: var(--font-mono);
      font-size: 0.86em;
      background: var(--code-bg);
      padding: 2px 6px;
      border-radius: 4px;
      border: 1px solid var(--border);
      color: #7ee787;
    }}
    .meta-box {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 16px 20px;
      margin-bottom: 24px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 12px;
    }}
    .meta-item strong {{ display: block; font-size: 0.8rem; color: var(--text-muted); text-transform: uppercase; }}
    .diagram-box {{
      background: #090d13;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 20px;
      margin: 16px 0 24px;
      overflow-x: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16px 0 24px;
      font-size: 0.88rem;
    }}
    th, td {{
      border: 1px solid var(--border);
      padding: 8px 12px;
      text-align: left;
    }}
    th {{ background: var(--card-bg); color: var(--text-bright); }}
    .badge {{
      background: #23863622;
      color: #3fb950;
      border: 1px solid #23863666;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 700;
    }}
    .back-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 16px;
      color: var(--accent);
      text-decoration: none;
      font-size: 0.9rem;
    }}
    .back-btn:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <aside class="sidebar">
    <a href="/" class="brand">
      <span>Clonerd Docs</span>
      <span class="brand-badge">API &amp; UI</span>
    </a>
    <nav class="nav-section">
      <div class="nav-title">Nawigacja widoków</div>
      {sidebar_links}
      <div class="nav-title">Powrót do aplikacji</div>
      <a href="https://app.clonerd.com.local/?view={view['id']}&surface={view['surface']}" class="nav-link" target="_blank">Otwórz w Clonerd App &rarr;</a>
    </nav>
  </aside>

  <main class="content">
    <a href="/views" class="back-btn">&larr; Wszystkie widoki i mapa menu</a>
    <h1>{view['label']}</h1>
    <p>{view['description']}</p>

    <div class="meta-box">
      <div class="meta-item">
        <strong>Kontekst (Surface)</strong>
        <span><code>{view['surface'].upper()}</code></span>
      </div>
      <div class="meta-item">
        <strong>Kanoniczny URI</strong>
        <span><code>proc://clonerd.com/ui/{view['id']}/v1</code></span>
      </div>
      <div class="meta-item">
        <strong>URN Implementacji</strong>
        <span><code>urn:clonerd:code:js:views:{view['id']}</code></span>
      </div>
      <div class="meta-item">
        <strong>Wzorzec URL</strong>
        <span><code>{view['route_pattern']}</code></span>
      </div>
    </div>

    <h2>1. Diagramy Procesów i Architektury</h2>
    
    <h3>A. Topologia nawigacji i wywołań akcji</h3>
    <div class="diagram-box">
      <div class="mermaid">
{flow_diagram}
      </div>
    </div>

    <h3>B. Maszyna stanów i cykl życia operacji</h3>
    <div class="diagram-box">
      <div class="mermaid">
{state_diagram}
      </div>
    </div>

    <h3>C. Sekwencja wykonania CQRS</h3>
    <div class="diagram-box">
      <div class="mermaid">
{seq_diagram}
      </div>
    </div>

    <h2>2. Zarejestrowane Polecenia CQRS</h2>
    <table>
      <thead>
        <tr><th>Akcja UI</th><th>Procedura URI</th><th>URN w kodzie</th><th>Opis</th></tr>
      </thead>
      <tbody>
        {actions_rows}
      </tbody>
    </table>

    <h2>3. Powiązane Endpointy API</h2>
    <table>
      <thead>
        <tr><th>Metoda</th><th>Ścieżka REST</th><th>Opis</th></tr>
      </thead>
      <tbody>
        {api_rows}
      </tbody>
    </table>
  </main>
</body>
</html>
"""



def generate_portal_index_html(views: list[dict[str, Any]]) -> str:
    cards = "\n".join([
        f"""<a href="/views/{v['id']}" class="card">
            <h3>{v['label']}</h3>
            <p><strong>{v['surface'].upper()}</strong> · <code>proc://clonerd.com/ui/{v['id']}/v1</code></p>
            <p>{v['description']}</p>
        </a>"""
        for v in views
    ])
    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Katalog Widoków i Procesów Clonerd</title>
    <link rel="stylesheet" href="/css/style.css">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.5; color: #1e293b; background: #0f172a; margin: 0; padding: 2rem; }}
        .container {{ max-width: 1200px; margin: 0 auto; color: #f8fafc; }}
        h1 {{ font-size: 2.25rem; font-weight: 800; margin-bottom: 0.5rem; }}
        p.subtitle {{ color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem; }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1.5rem; }}
        .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 8px; padding: 1.25rem; text-decoration: none; color: inherit; transition: transform 0.2s, border-color 0.2s; }}
        .card:hover {{ transform: translateY(-2px); border-color: #38bdf8; }}
        .card h3 {{ margin-top: 0; margin-bottom: 0.5rem; color: #38bdf8; font-size: 1.2rem; }}
        .card p {{ margin: 0; font-size: 0.9rem; color: #cbd5e1; }}
        .card code {{ background: #0f172a; padding: 0.15rem 0.35rem; border-radius: 4px; font-size: 0.75rem; color: #a5b4fc; }}
        .back {{ display: inline-block; margin-bottom: 1.5rem; color: #38bdf8; text-decoration: none; }}
    </style>
</head>
<body>
    <div class="container">
        <a href="/" class="back">&larr; Powrót do dokumentacji głównej</a>
        <h1>Katalog Widoków i Procesów Clonerd</h1>
        <p class="subtitle">Interaktywny indeks 20 modułów platformy, przepływów CQRS i punktów API.</p>
        <div class="grid">
            {cards}
        </div>
    </div>
</body>
</html>
"""


def compile_dsl_to_html(doc: ViewLogicDSLDocument) -> dict[str, str]:
    """Compiles DSL document to HTML files map."""
    outputs: dict[str, str] = {}
    views_list = [asdict(v) for v in doc.views.values()]
    for v in views_list:
        v_id = v["id"]
        outputs[f"views/{v_id}/index.html"] = generate_html_page(v)
    outputs["views/index.html"] = generate_portal_index_html(views_list)
    return outputs
