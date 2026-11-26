#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada cartucho. Teniendolo separado
no hay que ir buscando los textos del juego anterior dentro del generador, que
es justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).
"""


GALERIA = [
    ("titulo.png",
     "<b>La pantalla de titulo</b>, montada ejecutando los pasos del propio "
     "cartucho. El rotulo grande entra deslizandose desde los dos lados, y por "
     "eso la palabra ROAD esta guardada <b>al reves</b> en la ROM, con su 0xFF "
     "por delante",
     "<b>The title screen</b>, built by running the cartridge's own steps. The "
     "big wordmark slides in from both sides, which is why the word ROAD is "
     "stored <b>backwards</b> in the ROM, with its 0xFF in front"),
    ("salida.png",
     "La <b>salida</b>, con el arco de meta y el rotulo START. Esta pantalla "
     "no sale de ninguna lista: la monta a mano la rutina de 0x77C8, pegando "
     "ocho retales uno detras de otro y heredando cada llamada el destino que "
     "dejo la anterior",
     "The <b>start line</b>, with the finish arch and the START sign. This "
     "screen comes from no list: the routine at 0x77C8 builds it by hand, "
     "pasting eight patches one after another, each call inheriting the "
     "destination the previous one left behind"),
    ("pista_1.png",
     "<b>Etapa 1</b>, ciento veinte filas seguidas. No es una captura ni un "
     "mapa: es el motor de carretera del cartucho ejecutado en Python. Se ven "
     "las casas con su seto, la piscina, los coches aparcados, las pistas de "
     "tenis y un cartel de <b>Konami</b> al principio",
     "<b>Stage 1</b>, a hundred and twenty rows in a row. Not a capture and "
     "not a map: it is the cartridge's road engine run in Python. You can pick "
     "out the houses with their hedges, the swimming pool, the parked cars, "
     "the tennis courts and a <b>Konami</b> billboard near the top"),
    ("pista_2.png",
     "<b>Etapa 2</b>: la playa. La calzada se estrecha hacia el final del "
     "tramo, y las cuatro columnas de la izquierda salen de una lista ciclica "
     "propia de esta etapa, la de 0x7DC5",
     "<b>Stage 2</b>: the beach. The road narrows towards the end of the "
     "stretch, and the four columns on the left come from this stage's own "
     "cyclic list, the one at 0x7DC5"),
    ("pista_3.png",
     "<b>Etapa 3</b>: la unica que dibuja la fila entera desde una palabra de "
     "bits, y la unica que tiene tiles de calzada propios -0x9B y 0x04 en vez "
     "de 0x80 y 0x0F-, que es lo que le da ese borde distinto",
     "<b>Stage 3</b>: the only one that draws the whole row from a word of "
     "bits, and the only one with its own road tiles - 0x9B and 0x04 instead "
     "of 0x80 and 0x0F - which is what gives it that different edge"),
    ("pista_4.png",
     "<b>Etapa 4</b>: la curva en S. Aqui solo estan guardadas las siete "
     "columnas de un lado; las del otro se calculan sumando 0x0D a cada tile, "
     "que es el salto de un dibujo a su version espejada",
     "<b>Stage 4</b>: the S-bend. Only the seven columns on one side are "
     "stored; the ones on the other are computed by adding 0x0D to each tile, "
     "which is the jump from a drawing to its mirrored version"),
    ("pista_5.png",
     "<b>Etapa 5</b>, la que separa las dos compilaciones. El byte 0x53CB, el "
     "unico que las diferencia, es el decimoquinto tramo de esta fila del plan",
     "<b>Stage 5</b>, the one that tells the two builds apart. Byte 0x53CB, "
     "the only difference between them, is the fifteenth segment of this row "
     "of the plan"),
    ("pista_6.png",
     "<b>Etapa 6</b>: la ultima, la que remata con GOAL en vez de CHECK POINT. "
     "Trae su propio juego de guiones -no lo comparte con ninguna- y otro "
     "cartel de <b>KONAMI</b>, este en mayusculas",
     "<b>Stage 6</b>: the last one, the one that ends with GOAL instead of "
     "CHECK POINT. It brings its own set of scripts - shared with none of the "
     "others - and another <b>KONAMI</b> billboard, this one in capitals"),
    ("tiles.png",
     "Los <b>tiles de la etapa 1</b> con su color, tal como quedan en la VRAM. "
     "Arriba la fuente completa, ordenada como el ASCII a partir del espacio; "
     "por eso los textos del cartucho se leen restando 0x20 al indice de "
     "patron. Se ven tambien SPEED y FUEL, y el cartel de Konami",
     "The <b>stage 1 tiles</b> with their colour, exactly as they end up in "
     "VRAM. At the top the complete font, ordered like ASCII from the space "
     "onwards; that is why the cartridge's text reads by subtracting 0x20 from "
     "the pattern index. SPEED and FUEL are in there too, and the Konami "
     "billboard"),
    ("sprites.png",
     "Los <b>patrones de sprite</b>, en blanco porque en el MSX1 el color de "
     "un sprite va en su atributo y no en el patron. Estan los coches en sus "
     "posturas, las explosiones, las banderas y los rotulos de puntos: "
     "<b>300, 500, 800 y 1000</b>",
     "The <b>sprite patterns</b>, in white because on the MSX1 a sprite's "
     "colour lives in its attribute and not in the pattern. The cars in their "
     "poses are all there, the explosions, the flags and the score pop-ups: "
     "<b>300, 500, 800 and 1000</b>"),
]

NOMBRE = 'Road Fighter'

ANIO = 1985

REPOSITORIO = 'https://github.com/antxiko/RoadFighter-disassembly'
ANILLO = 528
CODIGO = 7797
DATOS = 8587
DENSIDAD = '55,1'
DENSIDAD_EN = '55.1'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
ETAPAS = 6
RUTINAS = 482

EDITOR = 'Konami'

PORTADA = {
    'es': dict(
        titulo='Road Fighter - desensamblado comentado',
        claim='Un juego que no guarda por donde va la carretera -la LEE de la pantalla-, una rutina escondida dentro de su propia tabla de punteros, y dos compilaciones que se diferencian en UN solo byte.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'Cartucho <b>RC-730</b>, 16 KB', 'MSX1 - <b>pagina 1</b>', 'Volcado <b>6d36c9e9...</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('482', 'rutinas con nombre'), ('55,1 %', 'del listado comentado'), ('7.797', 'bytes de codigo'), ('8.587', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python los dos interpretes de guiones que corre el Z80. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.',
    ),
    'en': dict(
        titulo='Road Fighter - a commented disassembly',
        claim='A game that stores nowhere where the road is -it READS it off the screen-, a routine hidden inside its own pointer table, and two builds that differ by a single byte.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'An <b>RC-730</b> 16 KB cartridge', 'MSX1 - <b>page 1</b>', 'Dump <b>6d36c9e9...</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('482', 'named routines'), ('55.1%', 'of the listing commented'), ('7,797', 'bytes of code'), ('8,587', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same two script interpreters the Z80 runs. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>.',
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('482', 'rutinas con nombre'), ('55,1 %', 'del listado comentado'), ('7.797', 'bytes de codigo'), ('8.587', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('482', 'named routines'), ('55.1%', 'of the listing commented'), ('7,797', 'bytes of code'), ('8,587', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python los dos interpretes de guiones que corre el Z80. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.'
PORTADA['en']['aviso'] = '<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same two script interpreters the Z80 runs. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>.'

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': '<em>Road Fighter</em> lo publico Konami para MSX en 1985; su numero de catalogo es RC-730 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>Road Fighter</em> was published by Konami for the MSX in 1985; its catalogue number is RC-730 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}
