"""Genera las páginas estáticas de la web (portada, etapas y bancos de dudas).
La guía interactiva de Infantil se mantiene a mano en infantil/guia-materiales/index.html.
Uso: python3 tools/build.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def head(title, depth):
    up = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>'''


def gnav(depth, current=""):
    up = "../" * depth
    def item(key, href, label, extra=""):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{up}{href}"{cur}{extra}>{label}</a>'
    return f'''<nav class="gnav" aria-label="Principal"><div class="in">
<a class="brand" href="{up}">STEAM 4.0</a>
{item("infantil", "infantil/", "Infantil")}
{item("primaria", "primaria/", "Primaria")}
{item("secundaria", "secundaria/", "Secundaria", ' class="hide-s"')}
</div></nav>'''


def foot():
    return '''<footer><div class="in"><span>Proyecto STEAM 4.0 · Recursos para el profesorado elaborados por la asesoría técnica de innovación.</span><span>Datos técnicos según las fichas de los fabricantes. Las propuestas de aula son sugerencias pedagógicas.</span></div></footer>
</body>
</html>
'''


def write(rel, html):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html)


# ---------- portada ----------
home = head("STEAM 4.0 · Recursos para el profesorado", 0) + gnav(0) + '''
<main>
<section class="sec hero center">
<div class="wrap">
<p class="eyebrow">Proyecto STEAM 4.0</p>
<h1>Pensar, construir,<br>programar.</h1>
<p class="sub">Guías, situaciones de aprendizaje y respuestas para sacar todo el partido a la dotación del centro.</p>
<div class="ctas"><a class="more" href="infantil/guia-materiales/">Guía de Infantil</a><a class="more" href="#etapas">Elegir etapa</a></div>
<img src="infantil/guia-materiales/img/gatorbot.png" alt="Robot sigue-líneas" style="width:min(340px,70%);margin:56px auto 0">
</div>
</section>

<section class="sec alt" id="etapas">
<div class="wide">
<h2 class="h2 center" style="margin-bottom:48px">Elige tu etapa.</h2>
<div class="cards">
<a class="card" href="infantil/"><span class="k" style="color:var(--robots)">3 a 6 años</span><h3>Infantil</h3><p>Robots de suelo, tapetes, bases de goma EVA, bolígrafo 3D y plotter de corte.</p><span class="more">Ver recursos</span></a>
<a class="card" href="primaria/"><span class="k" style="color:var(--esc)">6 a 12 años</span><h3>Primaria</h3><p>micro:bit, Makey Makey, impresora 3D, EchidnaBlack2 y mucho más.</p><span class="more">Ver recursos</span></a>
<a class="card" href="secundaria/"><span class="k" style="color:var(--crear)">12 a 16 años</span><h3>Secundaria</h3><p>ESP32, cortadora láser, sensores y actuadores.</p><span class="more">Próximamente</span></a>
</div>
</div>
</section>

<section class="sec">
<div class="wide">
<h2 class="h2" style="margin-bottom:12px">Lo último.</h2>
<p class="lead" style="margin-bottom:40px">Nuevos materiales a medida que se prueban.</p>
<div class="cards">
<a class="card" href="infantil/guia-materiales/"><div class="pic"><img src="infantil/guia-materiales/img/tapetes.jpg" alt=""></div><span class="k" style="color:var(--robots)">Infantil · Guía</span><h3>Siete materiales. Infinitas ideas.</h3><p>Qué es cada material, qué aprende el alumnado y cómo empezar.</p><span class="more">Abrir la guía</span></a>
<a class="card" href="primaria/banco-de-dudas/echidnablack2.html"><div class="pic"><img src="primaria/img/echidnablack2.png" alt="" style="mix-blend-mode:normal"></div><span class="k" style="color:var(--esc)">Primaria · Banco de dudas</span><h3>EchidnaBlack2 y LearningML.</h3><p>Errores típicos, trucos y lo que la IA enseña sin querer.</p><span class="more">Consultar</span></a>
</div>
</div>
</section>
</main>
''' + foot()
write("index.html", home)

# ---------- Infantil ----------
inf = head("Infantil · STEAM 4.0", 1) + gnav(1, "infantil") + '''
<div class="lnav"><div class="in"><h2>Infantil</h2><a href="guia-materiales/">Guía de materiales</a><a href="guia-materiales/guia-dotacion-steam40-infantil.pdf">PDF</a><a class="btn-s" href="guia-materiales/">Abrir la guía</a></div></div>
<main>
<section class="sec hero center">
<div class="wrap">
<h1>Siete materiales.<br>Infinitas ideas.</h1>
<p class="sub">Robots que se programan sin saber leer, escenarios que se llenan de cuentos y un plotter que convierte dibujos en piezas.</p>
<div class="ctas"><a class="more" href="guia-materiales/">Explorar la guía</a><a class="more" href="guia-materiales/guia-dotacion-steam40-infantil.pdf">Descargar el PDF</a></div>
<div class="trio">
<img src="guia-materiales/img/gatorbot.png" alt="Robot sigue-líneas" style="mix-blend-mode:multiply">
<img src="guia-materiales/img/plotter.png" alt="Plotter de corte" style="mix-blend-mode:multiply">
<img src="guia-materiales/img/boligrafo3d.jpg" alt="Bolígrafo 3D" style="mix-blend-mode:multiply">
</div>
</div>
</section>
<section class="sec alt">
<div class="wide">
<h2 class="h2" style="margin-bottom:40px">Recursos de Infantil.</h2>
<div class="cards">
<a class="card" href="guia-materiales/"><span class="k" style="color:var(--robots)">Guía interactiva</span><h3>Los siete materiales.</h3><p>Fichas con foto, filtro por edad, ideas para el aula y primeros pasos.</p><span class="more">Abrir</span></a>
<a class="card" href="guia-materiales/guia-dotacion-steam40-infantil.pdf"><span class="k" style="color:var(--esc)">PDF · 10 páginas</span><h3>La guía, para llevar.</h3><p>Maquetada para leer en pantalla o imprimir.</p><span class="more">Descargar</span></a>
<div class="card soon"><span class="k" style="color:var(--soft)">Situaciones de aprendizaje</span><h3>Muy pronto.</h3><p>Aquí irán las SdA de Infantil a medida que se prueben.</p></div>
</div>
</div>
</section>
</main>
''' + foot()
write("infantil/index.html", inf)

# ---------- Primaria ----------
pri = head("Primaria · STEAM 4.0", 1) + gnav(1, "primaria") + '''
<div class="lnav"><div class="in"><h2>Primaria</h2><a href="banco-de-dudas/echidnablack2.html">Banco de dudas</a></div></div>
<main>
<section class="sec hero center">
<div class="wrap">
<h1>De la idea<br>al prototipo.</h1>
<p class="sub">Placas programables, impresión 3D, robótica e inteligencia artificial para el aula de Primaria.</p>
<img src="img/echidnablack2.png" alt="Placa EchidnaBlack2" style="width:min(420px,80%);margin:56px auto 0">
</div>
</section>
<section class="sec alt">
<div class="wide">
<h2 class="h2" style="margin-bottom:40px">Recursos de Primaria.</h2>
<div class="cards">
<a class="card" href="banco-de-dudas/echidnablack2.html"><span class="k" style="color:var(--esc)">Banco de dudas · EchidnaBlack2</span><h3>IA con números.</h3><p>Lo que sale al entrenar LearningML con el acelerómetro y el micrófono de la placa.</p><span class="more">Consultar</span></a>
<div class="card soon"><span class="k" style="color:var(--soft)">Situaciones de aprendizaje</span><h3>Muy pronto.</h3><p>Aquí irán las SdA de Primaria a medida que se prueben.</p></div>
</div>
</div>
</section>
</main>
''' + foot()
write("primaria/index.html", pri)

# ---------- Secundaria ----------
sec = head("Secundaria · STEAM 4.0", 1) + gnav(1, "secundaria") + '''
<div class="lnav"><div class="in"><h2>Secundaria</h2></div></div>
<main>
<section class="sec hero center">
<div class="wrap">
<h1>Muy pronto.</h1>
<p class="sub">Guías y situaciones de aprendizaje con ESP32, cortadora láser, sensores y actuadores.</p>
<div class="ctas"><a class="more" href="../">Volver al inicio</a></div>
</div>
</section>
</main>
''' + foot()
write("secundaria/index.html", sec)

# ---------- Banco de dudas EchidnaBlack2 ----------
eb = head("Banco de dudas: EchidnaBlack2 · STEAM 4.0", 2) + gnav(2, "primaria") + '''
<div class="lnav"><div class="in"><h2>Banco de dudas</h2><a href="../">Primaria</a></div></div>
<main>
<section class="sec hero center" style="padding-bottom:40px">
<div class="wrap">
<p class="eyebrow" style="color:var(--esc)">EchidnaBlack2 · LearningML</p>
<h1>¿Qué siente<br>la Echidna?</h1>
<p class="sub">Dudas, errores y trucos de la primera práctica de IA con números: la placa mide su movimiento y el ruido, y aprende a reconocer emociones.</p>
</div>
</section>
<article class="sec" style="padding-top:24px">
<div class="prose">
<h2>Confirmado en la práctica</h2>
<ul>
<li>EchidnaBlocks tiene los bloques «leer acelerómetro [x/y/z]», «leer micrófono», «leer sensor luz», «leer temperatura», «leer joystick», servo en D4 y «LED R G B».</li>
<li>La categoría learningml incluye clasificar texto, clasificar imagen (disfraz), imagen de vídeo / activar vídeo (usa la cámara), clasificar números y los bloques de confianza.</li>
<li>LearningML en modo números pide el «número de columnas», y cada ejemplo se escribe separado por comas, con punto decimal: <code>57.67,5</code>.</li>
<li>En «Modo avanzado» se elige el algoritmo: red neuronal (épocas, tamaño de lote, ritmo de aprendizaje) o KNN (número de vecinos). Muestra la gráfica de evolución y el mapa de decisión.</li>
<li>En Scratch en español, el bloque para incrementar una variable aparece como «sumar a [variable] (1)», y el de asignar como «dar a [variable] el valor ( )».</li>
</ul>
<h2>Errores típicos</h2>
<ul>
<li><b>Los huecos del LED con texto raro</b> («0.0 y 255»): en cada hueco va un solo número, de 0 a 255.</li>
<li><b>El «esperar» fuera del bucle:</b> debe ir dentro de «por siempre» o «repetir».</li>
<li><b>No se pueden renombrar las clases</b> de LearningML: si te equivocas de clase al meter ejemplos, bórralos o empieza con Archivo → Nuevo.</li>
<li><b>La placa siempre da la misma emoción o se equivoca mucho:</b> comprobad que el algoritmo elegido es el que se ha entrenado (volver a pulsar «Aprender» tras cambiarlo).</li>
<li><b>La red neuronal con 20 épocas duda (58 % / 41 %)</b> con datos de escalas muy distintas. KNN lo resolvió (100 %).</li>
<li><b>Ruido alto al mecer en silencio:</b> el roce de los dedos cerca del micrófono (Mic A7) dispara la lectura. Sujetad la placa por los bordes.</li>
<li><b>«Si hay algo de ruido, es alegría»:</b> la calma se entrenó con ruido 0 y la alegría con ruido de 1 a 5, y la IA aprendió un atajo. Solución: entrenar la calma en condiciones reales, con su poco de ruido.</li>
<li><b>KNN duda aunque el ejemplo sea idéntico a uno entrenado:</b> con 5 vecinos, el ejemplo idéntico es solo un voto. Bajar el número de vecinos lo resolvió.</li>
</ul>
<h2>Trucos</h2>
<ul>
<li>Medir durante 3 segundos y «congelar» el resultado (movimiento acumulado y ruido máximo) evita leer números en movimiento.</li>
<li>Marcar con un gomet por dónde se coge la placa para que todo el alumnado mida igual.</li>
<li>El micrófono es poco sensible: voz normal a 30 cm da de 0 a 15; hay que hablar cerca y alto para que destaque.</li>
<li>En el aula, cambiar de red neuronal a KNN con los mismos datos y comparar los mapas de decisión es una demostración muy potente.</li>
</ul>
<h2>Lo que la IA enseña sin querer</h2>
<ul>
<li>La IA aprende lo que hay en los datos, no lo que tenemos en la cabeza (aprendizaje por atajo).</li>
<li>Los datos de entrenamiento deben parecerse a las condiciones reales de uso.</li>
<li>El mismo conjunto de datos da resultados distintos según el algoritmo y sus ajustes.</li>
</ul>
<h2>Pendiente de comprobar</h2>
<ul>
<li>Si LearningML normaliza las columnas internamente (hipótesis, sin confirmar).</li>
<li>Segunda práctica: reconocimiento de caras con la cámara (bloques de vídeo).</li>
</ul>
</div>
</article>
</main>
''' + foot()
write("primaria/banco-de-dudas/echidnablack2.html", eb)
print("ok")
