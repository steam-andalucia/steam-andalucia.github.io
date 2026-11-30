# Recursos STEAM 4.0 para el profesorado

Web con guías de la dotación, situaciones de aprendizaje (SdA) y bancos de dudas del Proyecto STEAM 4.0 en Andalucía (Código Escuela 4.0 · CTRL + ALT + FUTURO), organizada por etapas.

Se publica con GitHub Pages: `https://acamand.github.io/steam4.0/`

## Estructura

```
index.html                          Portada: elegir etapa y lo último
assets/site.css                     Estilos comunes
assets/logo-ctrl-alt-futuro.png     Logo del programa
infantil/
  index.html                        Página de la etapa
  guia-materiales/                  Guía interactiva de los 7 materiales + PDF + fotos
primaria/
  index.html
  guia-materiales/                  Guía interactiva de los 9 materiales + PDF + fotos
  banco-de-dudas/                   Preguntas frecuentes por elemento
secundaria/
  index.html
```

## Estilo

- Letra: Outfit (Google Fonts).
- Colores del logo: marino `#323059`, cian `#5BD8F5`, verde `#2AFE7A`, violeta `#CF64EC` y lavanda `#9AA8FF`.
- Patrones: bloques grandes de color, formas escalonadas como las del logo, botones píldora, etiquetas de edad y fotos sobre blanco.
- Pie con la mención «Programa financiado por el Ministerio de Educación y Formación Profesional».

## Cómo añadir contenido

- **Nueva SdA:** carpeta dentro de la etapa (por ejemplo `primaria/sda-makey-makey-tablero/`) con su `index.html` o su PDF, una tarjeta en la página de la etapa y, si es una novedad, otra en «Lo último» de la portada.
- **Nuevo banco de dudas:** página en `<etapa>/banco-de-dudas/<elemento>.html`, copiando la de EchidnaBlack2 como plantilla.
- **Guías de materiales:** los datos de cada material están en el bloque `const M=[...]` de `guia-materiales/index.html`.

Datos técnicos según las fichas de los fabricantes y la web de Código Escuela 4.0; las propuestas de aula son sugerencias pedagógicas.
