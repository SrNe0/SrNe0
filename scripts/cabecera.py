#!/usr/bin/env python3
"""Genera header.svg y header.en.svg con la paleta EndeavourOS-Cosmos.

El texto se convierte a trazos, así se ve con JetBrains Mono aunque quien
visite el perfil no la tenga. Uso (requiere fonttools):

    python scripts/cabecera.py
"""
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FUENTES = Path("/usr/share/fonts/TTF")
RAIZ = Path(__file__).resolve().parent.parent

VOID, DEEP, VIOLET, PURPLE = "#130D21", "#1B1230", "#5E3A9E", "#7F3FBF"
PINK, ORANGE, TEXT = "#C0479F", "#F28B3B", "#E8E3F7"

ANCHO, ALTO = 840, 220
IDIOMAS = {
    "header.svg": ("¡Hola! Soy Diego", [
        "Desarrollador backend junior",
        "APIs REST con Java, Python y TypeScript",
        "Ingeniería de Sistemas · UIS",
        "Docker · CI/CD · Linux",
    ]),
    "header.en.svg": ("Hi! I'm Diego", [
        "Junior backend developer",
        "REST APIs with Java, Python and TypeScript",
        "Systems Engineering · UIS",
        "Docker · CI/CD · Linux",
    ]),
}
T_TECLA, T_PAUSA, T_BORRAR, T_HUECO = 0.07, 1.8, 0.035, 0.35


def trazos(texto, peso, tam, x, y, color):
    """Devuelve (svg, avance) de un texto monoespaciado dibujado con trazos."""
    fuente = TTFont(FUENTES / f"JetBrainsMonoNerdFont-{peso}.ttf")
    glifos, mapa = fuente.getGlyphSet(), fuente.getBestCmap()
    escala = tam / fuente["head"].unitsPerEm
    avance = glifos[mapa[ord("a")]].width
    partes = []
    for i, letra in enumerate(texto):
        pluma = SVGPathPen(glifos)
        glifos[mapa[ord(letra)]].draw(pluma)
        if d := pluma.getCommands():
            partes.append(f'<path transform="translate({i * avance})" d="{d}"/>')
    svg = (f'<g fill="{color}" transform="translate({x:.1f} {y}) '
           f'scale({escala:.5f} {-escala:.5f})">{"".join(partes)}</g>')
    return svg, avance * escala


def linea_de_tiempo(frases):
    """Para cada frase, la lista de (instante, letras visibles)."""
    t, pasos = 0.0, []
    for frase in frases:
        eventos, n = [], len(frase)
        for k in range(1, n + 1):
            eventos.append((t, k))
            t += T_TECLA
        t += T_PAUSA
        for k in range(n - 1, -1, -1):
            eventos.append((t, k))
            t += T_BORRAR
        t += T_HUECO
        pasos.append(eventos)
    return pasos, t


def animar(atributo, puntos, total):
    tiempos = ";".join(f"{t / total:.5f}" for t, _ in puntos)
    valores = ";".join(str(v) for _, v in puntos)
    return (f'<animate attributeName="{atributo}" calcMode="discrete" dur="{total:.3f}s" '
            f'repeatCount="indefinite" keyTimes="{tiempos}" values="{valores}"/>')


def ondas():
    base = [
        ("M-20 70 C90 90 110 200 330 240", PURPLE, 2, .75),
        ("M-20 104 C80 112 130 190 260 240", PINK, 1.5, .70),
        ("M-20 58 C110 92 120 178 420 232", ORANGE, 1.2, .65),
        ("M-20 140 C60 150 120 205 190 240", VIOLET, 2, .80),
    ]
    lineas = "".join(
        f'<path d="{d}" stroke="{c}" stroke-width="{w}" opacity="{o}"/>'
        f'<path d="{d}" stroke="{c}" stroke-width="{w * 9}" opacity="{o * .14:.2f}"/>'
        for d, c, w, o in base)
    # La esquina superior derecha es el reflejo de la inferior izquierda.
    return (f'<g fill="none">{lineas}'
            f'<g transform="rotate(180 {ANCHO / 2} {ALTO / 2})">{lineas}</g></g>')


def generar(archivo, TITULO, FRASES):
    pasos, total = linea_de_tiempo(FRASES)
    descripcion = f"{TITULO}. {'. '.join(FRASES)}."

    _, av = trazos(TITULO, "Bold", 40, 0, 0, TEXT)
    titulo, _ = trazos(TITULO, "Bold", 40, (ANCHO - av * len(TITULO)) / 2, 98, TEXT)

    defs, cuerpo = [], []
    for i, (frase, eventos) in enumerate(zip(FRASES, pasos)):
        _, av = trazos(frase, "Regular", 20, 0, 0, PINK)
        x = (ANCHO - av * len(frase)) / 2
        texto, _ = trazos(frase, "Regular", 20, x, 152, PINK)
        anchos = [(0, 0)] + [(t, f"{k * av:.1f}") for t, k in eventos] + [(total, 0)]
        defs.append(f'<clipPath id="c{i}"><rect x="{x:.1f}" y="130" height="32" width="0">'
                    f'{animar("width", anchos, total)}</rect></clipPath>')
        cuerpo.append(f'<g clip-path="url(#c{i})">{texto}</g>')

        inicio, fin = eventos[0][0], eventos[-1][0] + T_HUECO
        pos = [(0, f"{x:.1f}")] + [(t, f"{x + k * av + 2:.1f}") for t, k in eventos] + [(total, f"{x:.1f}")]
        visible = ([(0, 0)] if inicio else []) + [(inicio, 1), (fin, 0), (total, 0)]
        cuerpo.append(f'<rect y="134" width="9" height="23" fill="{ORANGE}" opacity="0">'
                      f'{animar("x", pos, total)}{animar("opacity", visible, total)}</rect>')

    (RAIZ / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" '
        f'viewBox="0 0 {ANCHO} {ALTO}" role="img" aria-label="{descripcion}">\n'
        f'<title>{descripcion}</title>\n<defs>\n'
        f'<linearGradient id="fondo" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{DEEP}"/><stop offset=".5" stop-color="{VOID}"/>'
        f'<stop offset="1" stop-color="{DEEP}"/></linearGradient>\n'
        f'<linearGradient id="acento"><stop stop-color="{PURPLE}"/><stop offset=".5" stop-color="{PINK}"/>'
        f'<stop offset="1" stop-color="{ORANGE}"/></linearGradient>\n'
        f'<clipPath id="marco"><rect width="{ANCHO}" height="{ALTO}" rx="14"/></clipPath>\n'
        + "\n".join(defs) +
        f'\n</defs>\n<g clip-path="url(#marco)">\n'
        f'<rect width="{ANCHO}" height="{ALTO}" fill="url(#fondo)"/>\n{ondas()}\n{titulo}\n'
        f'<rect x="{ANCHO / 2 - 60}" y="114" width="120" height="3" rx="1.5" fill="url(#acento)"/>\n'
        + "\n".join(cuerpo) + "\n</g>\n</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    for archivo, (titulo, frases) in IDIOMAS.items():
        generar(archivo, titulo, frases)
