# STEAM 4.0 · Recursos para el profesorado

Web con guías de la dotación, situaciones de aprendizaje (SdA) y bancos de dudas del Proyecto STEAM 4.0 (Andalucía), organizada por etapas.

Se publica con GitHub Pages: `https://acamand.github.io/steam4.0/`

## Estructura

```
index.html                  Portada: elegir etapa y lo último
assets/site.css             Estilos comunes (letra del sistema / Inter, paleta por familias)
tools/build.py              Genera portada, etapas y bancos de dudas
tools/guia-template.html    Plantilla de la guía interactiva de Infantil
infantil/
  index.html                Página de la etapa
  guia-materiales/          Guía interactiva de los 7 materiales + PDF
primaria/
  index.html
  banco-de-dudas/           Preguntas frecuentes por elemento
secundaria/
  index.html
```

## Cómo añadir contenido

- **Nueva SdA:** carpeta dentro de la etapa (por ejemplo `primaria/sda-makey-makey-tablero/`) con su `index.html` o su PDF, y una tarjeta en la página de la etapa (sustituye la de «Próximamente»).
- **Nuevo banco de dudas:** añádelo en `tools/build.py` (como el de EchidnaBlack2) y ejecuta `python3 tools/build.py`.
- **Portada:** añade la novedad en «Lo último».

Estilo: blancos y gris perla `#f5f5f7`, texto `#1d1d1f`, enlaces `#0066cc`; familias en azul `#2f5bea`, mostaza `#c98a0e`, coral `#e9553f` y violeta `#8b5cf6`.

Datos técnicos según las fichas de los fabricantes; las propuestas de aula son sugerencias pedagógicas.
