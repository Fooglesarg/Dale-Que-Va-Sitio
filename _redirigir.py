"""dalequeva.byfoogles.app: dirección vieja de Lokibera. Cada página lleva a la misma ruta de lokibera.byfoogles.app.
NO BORRAR ESTE REPO: la app 1.0.0 ya instalada abre dalequeva.byfoogles.app/comprar/, y las descargas
del APK (releases) viven acá. El sitio se edita en Lokibera-Sitio. Uso: python _redirigir.py"""
import os
NUEVO = "https://lokibera.byfoogles.app"
for ruta in ["", "comprar/", "gracias/", "terminos/", "privacidad/", "arrepentimiento/", "404"]:
    destino = NUEVO + "/" + ("" if ruta == "404" else ruta)
    html = f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Lokibera</title>
  <link rel="canonical" href="{destino}">
  <link rel="icon" href="/img/favicon.png">
  <meta property="og:title" content="Lokibera · Juegos de previa para el celu">
  <meta property="og:url" content="{destino}">
  <meta property="og:image" content="{NUEVO}/img/compartir.jpg">
  <script>location.replace("{NUEVO}" + location.pathname + location.search + location.hash);</script>
  <noscript><meta http-equiv="refresh" content="0; url={destino}"></noscript>
  <style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#07060d;color:#f4f1ff;font:18px system-ui,sans-serif;text-align:center}}a{{color:#22e5ff}}</style>
</head>
<body><p>Lokibera se mudó a <a href="{destino}">lokibera.byfoogles.app</a></p></body>
</html>
"""
    archivo = "404.html" if ruta == "404" else ruta + "index.html"
    os.makedirs(os.path.dirname(archivo) or ".", exist_ok=True)
    with open(archivo, "w", encoding="utf-8", newline="\n") as f: f.write(html)
