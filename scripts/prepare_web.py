#!/usr/bin/env python3
from pathlib import Path
import os
import re
import shutil
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: prepare_web.py <html5-output-directory>")

output = Path(sys.argv[1]).resolve()
index = output / "index.html"
if not index.is_file():
    html_files = list(output.glob("*.html"))
    if len(html_files) == 1:
        index = html_files[0]
    else:
        raise SystemExit(f"Could not identify the HTML5 entry point in {output}")

pwa_source = Path("web/pwa")
for filename in ("manifest.webmanifest", "sw.js", "icon.svg"):
    shutil.copy2(pwa_source / filename, output / filename)

html = index.read_text(encoding="utf-8")
html = re.sub(
    r'<meta[^>]+name=["\']viewport["\'][^>]*>',
    "",
    html,
    flags=re.IGNORECASE,
)
head = re.search(r"<head[^>]*>", html, flags=re.IGNORECASE)
if not head:
    raise SystemExit("The generated index.html has no <head> element")

version = os.environ.get("GITHUB_SHA", "local")[:12]
sw_path = output / "sw.js"
sw = sw_path.read_text(encoding="utf-8").replace("__BUILD_VERSION__", version)
sw_path.write_text(sw, encoding="utf-8")

injection = """
  <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
  <meta name="theme-color" content="#7c3aed">
  <meta name="mobile-web-app-capable" content="yes">
  <link rel="manifest" href="./manifest.webmanifest">
  <link rel="icon" href="./icon.svg" type="image/svg+xml">
  <style>
    html, body { width: 100%; height: 100%; margin: 0; padding: 0; overflow: hidden; background: #090611; overscroll-behavior: none; touch-action: none; -webkit-user-select: none; user-select: none; -webkit-tap-highlight-color: transparent; }
    canvas, #openfl-content { touch-action: none; overscroll-behavior: none; }
    #hr-slice-startup-debug { position: fixed; z-index: 2147483647; inset: 0; display: flex; align-items: center; justify-content: center; padding: 24px; box-sizing: border-box; background: #090611; color: #eee8ff; font: 14px/1.5 system-ui, sans-serif; text-align: center; white-space: pre-wrap; overflow-wrap: anywhere; }
  </style>
  <div id="hr-slice-startup-debug">HR-Slice: iniciando el motor…</div>
  <script>
    (() => {
      const panel = document.getElementById("hr-slice-startup-debug");
      let canvasFound = false;
      const showError = (label, detail) => {
        if (!panel || canvasFound) return;
        panel.textContent = "HR-Slice no pudo iniciar.\\n" + label + "\\n" + String(detail || "Error sin detalles").slice(0, 1600);
      };
      window.addEventListener("error", (event) => showError("Error JavaScript", event.message + (event.filename ? "\\n" + event.filename + ":" + event.lineno : "")));
      window.addEventListener("unhandledrejection", (event) => {
        const reason = event.reason;
        showError("Error asíncrono", reason && (reason.stack || reason.message) || reason);
      });
      const observer = new MutationObserver(() => {
        if (document.querySelector("canvas")) {
          canvasFound = true;
          panel?.remove();
          observer.disconnect();
        }
      });
      observer.observe(document.documentElement, { childList: true, subtree: true });
      window.addEventListener("load", () => setTimeout(() => {
        if (!canvasFound && panel && panel.isConnected) panel.textContent =
          "HR-Slice: el HTML cargó, pero el motor no creó el canvas en 12 segundos.\\nEnvía una captura de este mensaje.";
      }, 12000));
    })();
    if ("serviceWorker" in navigator) {
      window.addEventListener("load", () => navigator.serviceWorker.register("./sw.js", { scope: "./" }).catch((error) => console.error("HR-Slice service worker:", error)));
    }
  </script>
"""
html = html[:head.end()] + injection + html[head.end():]
index.write_text(html, encoding="utf-8")
print(f"Prepared PWA output at {output}")
