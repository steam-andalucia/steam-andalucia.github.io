# Recursos STEAM 4.0 para el profesorado

Web con las guías de la dotación y las situaciones de aprendizaje (SdA) del Proyecto STEAM 4.0 en Andalucía (Código Escuela 4.0 · CTRL + ALT + FUTURO), organizada por etapas.

Se publica con GitHub Pages: `https://steam-andalucia.github.io/`

## Estructura

```
index.html                          Portada: elegir etapa
assets/site.css                     Estilos comunes
assets/logo-ctrl-alt-futuro.png     Logo del programa
infantil/
  index.html                        Página de la etapa
  guia-materiales/                  Guía interactiva de los 7 materiales + PDF + fotos
primaria/
  index.html
  guia-materiales/                  Guía interactiva de los 9 materiales + PDF + fotos
secundaria/
  index.html
```

## Estilo

- Letra: Outfit (Google Fonts).
- Colores del logo: marino `#323059`, cian `#5BD8F5`, verde `#2AFE7A`, violeta `#CF64EC` y lavanda `#9AA8FF`.
- Patrones: bloques grandes de color, formas escalonadas como las del logo, botones píldora, etiquetas de edad y fotos sobre blanco.
- Pie con la mención «Programa financiado por el Ministerio de Educación y Formación Profesional».

## Legalidad y privacidad

- La letra Outfit (`assets/fonts`, licencia OFL) y Blockly (`assets/vendor/blockly`, licencia Apache 2.0) se sirven desde la propia web: no se carga nada de servidores de terceros.
- `creditos.html` recoge el origen de imágenes, programas y marcas. Todas las páginas enlazan a ella desde el pie.
- Si se añade una página nueva, copiar el pie de otra para mantener el aviso de marcas y el enlace a créditos.

## Cómo añadir contenido

- **Nueva SdA:** carpeta dentro de la etapa (por ejemplo `primaria/sda-makey-makey-tablero/`) con su `index.html` o su PDF, y una tarjeta en el apartado de situaciones de aprendizaje de la página de la etapa.
- **Retos exprés interactivos:** la práctica en la web está en `primaria/retos/practica/index.html` (editor de bloques con Blockly, licencia Apache 2.0, y micro:bit simulada propia). Cada reto es un bloque de datos dentro de `const RETOS={...}` y se abre con `#nombre` en la dirección. En el listado, la tarjeta lleva `data-web="practica/index.html#nombre"` para mostrar el botón «Hacerlo en la web».
- **Guías de materiales:** los datos de cada material están en el bloque `const M=[...]` de `guia-materiales/index.html`.

Datos técnicos según las fichas de los fabricantes y la web de Código Escuela 4.0; las propuestas de aula son sugerencias pedagógicas.
