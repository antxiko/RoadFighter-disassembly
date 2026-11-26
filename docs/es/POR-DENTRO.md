# Por dentro

## Empezar

El repositorio trae el listado ya generado, pero lo que de verdad importa es
que se puede **rehacer entero desde el cartucho** y que el resultado vuelve a
ser la ROM byte a byte. Eso es lo que hace que las notas se puedan creer.

### Lo que hace falta

- **Python 3** (nada más: ni una dependencia)
- **pasmo**, el ensamblador de Z80, para la prueba del reensamblado
- **make**
- Para las comprobaciones contra la máquina, **openMSX**

### El cartucho

No viaja con el repositorio. Hay que ponerlo en la raíz como
`roadfighter.rom`, 16.384 bytes exactos:

    6d36c9e9b6a6b93f642722dcd314834d01e519ab3a98d7e4ca257468bcaf29e1

La otra compilación, que hace falta sólo para `make coteja`, va como
`roadfighter_dificil.rom`:

    070fc231f979a04bb4652f7c5e585f6445758af32ffcbf60757deb1f7b5856e7

`make comprueba` verifica los dos.

### Lo que hace `make`

    make            traza, genera el listado, verifica y pasa los tests
    make trace      sigue el flujo desde los puntos de entrada
    make listado    escribe src/roadfighter.asm
    make verify     LA PRUEBA: reensambla y compara con la ROM
    make sanity     lo que el reensamblado no puede cazar
    make densidad   cuánto está comentado, rutina por rutina
    make test       los tests
    make web        genera esta web

`make verify` es el que decide si el desensamblado es fiable. Mientras no esté
en verde, cualquier cosa que se diga del cartucho se dice a ciegas.

### Los tests corren sin el cartucho

Los tests no necesitan la ROM. `tests/test_listado.py` reconstruye los bytes de
datos leyendo las filas `defb` y `defw` del propio listado, que llevan su
dirección en el comentario. Así el descompresor, el intérprete de rótulos, el
pegador de retales y el generador de carretera se pueden **ejecutar** en un
clon pelado, sin cartucho y sin `make`.

### Cómo está organizado

    src/roadfighter.asm       el listado, generado
    src/roadfighter.notes     LO ENTENDIDO: de aquí salen los comentarios
    src/roadfighter.entries   los puntos de entrada que no se deducen solos
    src/roadfighter.nocode    lo que no es código aunque lo parezca
    tools/                    las herramientas
    tests/                    lo que vigila que esto no se degrade

El `.asm` **se regenera**: no se edita. Lo que se edita es el `.notes`, y por
eso los comentarios sobreviven a un retrazado.

## El cartucho

**RC-730**, 16.384 bytes, en la **página 1** del MSX. Es un cartucho de ROM sin
mapeador: se ve entero de 0x4000 a 0x7FFF y no hay nada que conmutar.

### La cabecera

Los dieciséis primeros bytes son la cabecera que el MSX busca al arrancar:
`"AB"`, la dirección de INIT (**0x404F**), y STATEMENT, DEVICE y TEXT a cero,
más seis bytes reservados que también valen cero.

### Todo cuelga de la interrupción

INIT no arranca ningún bucle de juego. Lo que hace es enganchar **H.KEYI** con
0x4013 y quedarse en un `jr $`. A partir de ahí, todo el juego se ejecuta
dentro del gancho de interrupción, una vez por cuadro.

El gancho lleva su propio cerrojo de reentrada en (0xE005), porque un cuadro
lento puede pillar al anterior sin terminar.

### El reparto de memoria

    0xE000   la escena, y 0xE001 el paso dentro de ella
    0xE002   las banderas de la partida (el bit 6 es "partida en curso")
    0xE003   el reloj del juego, uno por cuadro
    0xE043   la etapa, de 1 a 6      0xE042  la vuelta
    0xE046   por dónde va el anillo de la carretera
    0xE049   el estado del coche     0xE04B..0xE04C  su Y en punto fijo
    0xE04D..0xE04E  su x             0xE04F  la velocidad
    0xE058..0xE06D  LA FILA NUEVA: 22 columnas
    0xE078   lo recorrido en la etapa, 16 bits
    0xE083   la gasolina
    0xE098..0xE0AF  la cola del arcén: una casilla por fila del anillo
    0xE0E5   los objetos de la carretera, 16 bytes cada uno
    0xE10E..0xE185  la copia en RAM de los treinta atributos de sprite
    0xE186..0xE395  EL ANILLO: 24 filas de 22 columnas

Que 0xE10E más 0x78 dé exactamente 0xE186 no es casualidad: la copia de
atributos de sprite acaba justo donde empieza el anillo, y por eso los dos
volcados que el cartucho hace a la VRAM —0x34 bytes y 0x78— cuadran sin dejar
hueco.

### La pantalla

SCREEN 2, y con las tablas en un sitio poco habitual. Los ocho bytes que el
cartucho carga en los registros del VDP, de la tabla de 0x46A9, valen
`02 E2 0E 7F 07 76 03 E4`:

| registro | valor | qué queda dónde |
|---|---|---|
| R2 | 0x0E | tabla de NOMBRES en 0x3800 |
| R3 | 0x7F | tabla de COLORES en **0x0000** |
| R4 | 0x07 | tabla de PATRONES en **0x2000** |
| R5 | 0x76 | ATRIBUTOS de sprite en 0x3B00 |
| R6 | 0x03 | PATRONES de sprite en 0x1800 |
| R7 | 0xE4 | en el título; 0xE0 en marcha, con el fondo negro |

Los colores debajo de los patrones, al revés de lo habitual. R3 y R4 no son
direcciones sino una base y una máscara, y leerlos como si lo fueran da un
resultado que engaña: las formas salen bien y los colores a franjas.

### El despachador

El cartucho reparte trabajo con un despachador de nueve instrucciones en
0x4045 que se come su propia dirección de retorno:

    add a,a / pop hl / call 0x403B / ld e,(hl) / inc hl / ld d,(hl)
    ex de,hl / jp (hl)

El `pop hl` recupera la dirección a la que iba a volver, que es justo donde
empieza la tabla, porque **la tabla va pegada detrás del `call`**. Hay seis
tablas así: 0x4099 (las escenas), 0x50C9 (el paisaje por etapa), 0x5526 (la
calzada por etapa), 0x570C (el paisaje de los lados), 0x6A80 (los estados del
coche) y 0x70C9 (los estados de un objeto).

Ninguna se puede deducir siguiendo saltos, así que van declaradas a mano en
`src/roadfighter.entries`, cada una con su justificación escrita al lado.

### Las nueve escenas

El índice es (0xE000) y el paso, (0xE001). Cada escena empieza con una fila de
`djnz` encadenados: el paso no se compara con nada, se **gasta**.

| escena | qué es |
|---|---|
| 0 | el arranque y la portada |
| 1 | la espera |
| 2 | el remate de una partida |
| 3 | la más larga: el menú, el montaje de la carretera y el arranque |
| 4 | la cuenta atrás, con la carretera ya rodando |
| 5 | la partida |
| 6 | el choque |
| 7 | GAME OVER |
| 8 | la vuelta a la portada |

La décima palabra de la tabla sería 0x1310, que no cae en la ROM: esos dos
bytes son ya el `djnz` de 0x40AB, que además es el primer destino de la propia
tabla. Ese encaje es lo que fija el final de la tabla sin tener que suponerlo.

### La marca oculta

Los últimos quince bytes no los lee nadie. Son `RC-730` y el título en
katakana, ロードファイター, escritos del revés y rematados con la longitud, las
dos cifras del RC en BCD y un 0xAA. El formato de esa firma lo descubrió
**Manuel Pazos**.

## El código

7.797 bytes de código y 8.587 de datos. Los dos números suman los 16.384 del
cartucho, y esa suma es la comprobación: **ni un byte sin asignar**.

### El anillo, que es toda la idea

La carretera no se desplaza. Lo que se desplaza es **por dónde se empieza a
leer**.

En 0xE186 hay un anillo de veinticuatro filas por veintidós columnas. La
rutina de 0x5716 retrocede el puntero de (0xE046) veintidós posiciones —una
fila— y mete en el hueco la fila nueva que se acaba de armar. Cuando el puntero
baja de 0xE170 vuelve a 0xE380, que más veintidós da 0xE396, el final del
anillo.

Los límites cuadran solos, y por eso se pueden dar por buenos: 0xE186 menos 22
es exactamente 0xE170, y 0xE380 más 22 es exactamente 0xE396.

Después, 0x573A vuelca las veinticuatro filas a la tabla de nombres empezando
en 0x3801 y saltando 0x20 por fila, porque la pantalla tiene treinta y dos
columnas y la carretera sólo ocupa veintidós. Las que sobran a la derecha son
el cuadro de mandos.

### Una fila nueva, paso a paso

    0x551D  motor_de_la_carretera
      0x592A  llena la fila de veintidós columnas con el tile de fondo
      ...     la rama de ESTA etapa pinta la calzada encima
      0x58AF  cada ocho filas pega un tramo de calzada
      0x56F7  el paisaje de los lados, por una de tres puertas
      0x590E  apunta el arcén de esta fila en la cola
      0x5944  el rótulo de meta, si toca
      0x54AF  los tramos sueltos del guion de paisaje
      0x5716  y la fila entra en el anillo

### Las seis calzadas

La tabla de 0x5526 se indexa con (0xE043) **sin restar uno**, y las etapas van
de 1 a 6: la entrada 0 no la usa nadie y por eso repite la de la etapa 1.

| etapa | qué hace su rama |
|---|---|
| 1 | sólo las líneas de la calzada |
| 2 | pega cuatro columnas de una lista cíclica |
| 3 | saca la fila entera de una palabra de dieciséis bits, y el puente |
| 4 | guarda siete columnas y calcula el espejo sumando 0x0D |
| 5 | lo mismo con cuatro columnas y otra tabla |
| 6 | como la 3, y además rehace las líneas encima |

Las seis desembocan en el mismo remate, que acaba con un `pop hl` en 0x5543:
se come la dirección de retorno para salir directamente a quien llamó al
reparto, saltándose un nivel.

### La calzada simétrica de la etapa 3

La rutina de 0x56CC saca tiles de una palabra de dieciséis bits, uno por bit,
empezando por el de más peso. Se le piden **doce** columnas y después **diez**
más.

Pero la segunda llamada entra por 0x56CE, que vuelve a cargar la palabra desde
el puntero, y el puntero no se ha movido. O sea que las columnas 12 a 21
repiten el dibujo de las diez primeras. La calzada sale simétrica sin gastar un
byte de más.

### El espejo de las etapas 4 y 5

Aquí se guarda media calzada y se calcula la otra media. Los siete bytes del
lado izquierdo se vuelven a leer, se les suma **0x0D** —que es el salto de un
tile a su versión espejada en la tabla de patrones— y se escriben hacia atrás
desde el final de la fila.

### El puente de la etapa 3

Cuatro columnas del guion, **siete** de tile 0xD0 en medio y otras cuatro del
guion, de la columna 4 a la 18. Las siete del centro no se escriben una a una:
se pone el 0xD0 en la primera y un `ldir` que se solapa consigo mismo lo
arrastra hasta el final. Por eso son siete y no las seis que dice el
`ld c,006h`.

Y dos filas de cada cuatro llevan un 0xD1 en la columna 11, que es la raya
discontinua del centro.

### La cola del arcén

En 0xE098 hay veinticuatro casillas, una por fila del anillo, y en cada una el
margen del arcén en los seis bits de arriba y el modo de paisaje en los dos de
abajo. Cada fila nueva las corre todas una posición y mete la suya por arriba.

Es la memoria de por dónde iba la calzada en cada altura de la pantalla. Sin
ella, un objeto que lleva veinte filas cayendo no sabría a qué altura está el
borde, y el propio coche no sabría dónde reaparecer después de un choque.

### El coche

    0xE049          el estado, y una tabla de ocho ramas en 0x6A80
    0xE04B..0xE04C  la Y, en punto fijo 8.8
    0xE04D..0xE04E  la x, en el mismo formato
    0xE04F          la velocidad, con tope 0xD7

Los ocho estados: rodando, reventado y ardiendo, gastando gasolina,
retirándose de la pantalla, derrapando, en trompo, esperando, y rebotando
contra el borde.

El byte alto de la Y es, tal cual, la Y del sprite en la VRAM. No es una
suposición: en novecientos fotogramas de la demostración las dos coincidieron
sin una sola excepción.

### Los objetos

Un objeto son dieciséis bytes, y en juego hay dos. El reparto va por **tramos**:
un puntero recorre la fila de dieciséis bytes que le toca a la etapa en el plan
de 0x537D, y cada valor indexa una tabla de quince registros. Cada registro
trae seis bytes, o sea dos objetos de tres campos, que se arman en dos ranuras
y desde ahí se copian enteros al primer hueco libre.

Todo el acceso a un objeto pasa por dos rutinas: 0x72F6, que trae el campo C, y
0x72E7, que le suma DE a la palabra que acaba en el campo C. De ahí el
`ld c,006h` —la Y— y el `ld c,009h` —la velocidad— que salen por todas partes.

### El descompresor

Los gráficos van comprimidos con un RLE que escribe **directamente en la
VRAM**, con `out (c),a` sobre el puerto de datos del VDP:

    0x00           cierra el bloque
    0x01..0x7F     el byte que sigue, repetido esa cuenta
    0x80           los dos bytes que siguen son una dirección de VRAM nueva
    0x81..0xFF     copia tal cual los (mandato & 0x7F) bytes que siguen

Hay dos puertas: por 0x4611 el destino llega en HL y por 0x460B va dentro del
propio bloque, en sus dos primeros bytes. Y 0x45E0 llama al descompresor tres
veces sumándole 0x800 a HL, que es la geometría de SCREEN 2: un solo bloque
llena los tres tercios.

Los límites de los veintidós bloques no están estimados: los mide
`tools/rle.py` ejecutando ese mismo descompresor, y cada uno cierra en su
propio 0x00.

### Tres bloques encabalgados

Tres de esos bloques no acaban donde empieza el siguiente: **acaban después**.
El cartucho reaprovecha la cola de uno como cuerpo del que viene detrás.

| bloque | cierra en | lo que comparte |
|---|---|---|
| 0x5DEC | 0x5F45 | sus 32 últimos bytes son la cabeza del bloque de 0x5F25 |
| 0x601D | 0x6022 | se come entero el bloque de 0x601F |
| 0x602D | 0x603E | se come entero el bloque de 0x6031 |

No es un error de lectura: los tres cierran solos en su 0x00 y los tres cuadran
con la VRAM del emulador.

## En el emulador

Mirar un dibujo no basta para darlo por bueno. Lo que cierra la duda es volcar
la memoria de la máquina y compararla, byte a byte, con lo que dicen las notas.
Todo lo que se afirma en esta web sobre lo que el cartucho hace en marcha está
medido así.

### Los guiones

En `tools/` hay cuatro guiones de openMSX. Ninguno pone un punto de ruptura
salvo el que lo necesita: los demás van por reloj emulado, que es lo único que
no ahoga al emulador.

    tools/omsx_vram.tcl       vuelca los 16 KB de VRAM y los registros del VDP
    tools/omsx_coche.tcl      apunta el movimiento del coche, fotograma a fotograma
    tools/omsx_carretera.tcl  vuelca el estado del generador de carretera
    tools/omsx_etapa.tcl      lo mismo, forzando qué etapa se juega

Se corren así:

    "C:/Program Files/openMSX/openmsx.exe" -machine Philips_VG_8020 \
        -cart roadfighter.rom -script tools/omsx_vram.tcl

### Los gráficos, contra la VRAM

`tools/graficos.py` rehace las pantallas ejecutando en Python los pasos del
propio cartucho: el descompresor, el intérprete de rótulos, los espejos y el
pegador de retales. Después se compara con lo que el VDP tiene de verdad.

    PANTALLA DE TITULO   color, sprites, patrón y nombres: 0 diferencias en las cuatro
    ESCENA DE JUEGO      color 0/6144   sprites 0/2048   patrón 0/6144
                         nombres 2/528

Las dos casillas que no cuadran son el **arco de meta**, fila 4, columnas 6 y
7, que está animado: alterna 0x46/0x47 con 0x48/0x49. O sea que las dos que
fallan fallan porque tienen que fallar.

### La carretera, paso a paso

Ésta es la comprobación que más cuesta y la que más vale. La carretera es
procedural, así que comparar un volcado suelto no dice nada: no hay forma de
saber en qué punto del guion estaba.

Lo que sí vale es esto. `tools/omsx_carretera.tcl` apunta el estado **entero**
del generador —las variables de 0xE040 a 0xE0C0 y el anillo de 528 bytes— en
fotogramas seguidos. Después, en Python, se carga el estado del fotograma N, se
ejecuta **un paso** del motor rehecho y se compara con el estado del N+1.

Resultado, con las seis etapas forzadas una a una:

| etapa | pasos comparados | idénticos |
|---|---|---|
| 1 | 44 | **44** |
| 2 | 44 | **44** |
| 3 | 44 | **44** |
| 4 | 44 | **44** |
| 5 | 44 | **44** |
| 6 | 43 | **43** |

Idénticos quiere decir el anillo entero, los 528 bytes, y todas las variables
del generador. En los 263 pasos, ni una diferencia.

Esa comprobación destapó tres errores de lectura que sólo se ven así: que la
rutina de 0x5784 empieza con un `ldi` propio, que el `ldir` del puente se
solapa consigo mismo y arrastra siete casillas en vez de seis, y que el vaivén
de los dos guiones estaba leído al revés.

### Forzar una etapa

La demostración sortea la etapa con el registro R, y en un arranque limpio de
openMSX el sorteo sale siempre igual: la 2. Para ver las otras cinco hay que
forzarla, y **el sitio importa**.

`tools/omsx_etapa.tcl` pone un punto de ruptura en 0x504C, la primera
instrucción de `prepara_la_etapa`, y escribe (0xE043) **antes** de que la
rutina monte nada. Así el decorado, los guiones y las listas se eligen todos
para la etapa forzada y el estado queda coherente.

Forzarla a mitad de partida no vale: el decorado se queda en el de la etapa
anterior y la pantalla sale con basura. La lectura del plan de tramos sí sirve
—sólo depende de (0xE043) y del puntero—, pero las capturas no.

### El coche

`tools/omsx_coche.tcl` apunta, novecientas veces, la Y del coche junto al
acelerador y la velocidad. De ahí salen tres cosas:

- **(0xE04C) es la Y del sprite del coche**: coincidió con la que el VDP tenía
  en la tabla de atributos en las 900 muestras, sin una excepción.
- Los topes del código se alcanzan de verdad: la Y se clava en 0x9A y la
  velocidad en 0xD7.
- La franja muerta de velocidad de 0x6C93 se cumple en 57 de los 58 fotogramas
  comparables.

### Cómo jugarlo

Cualquier emulador de MSX1 sirve. Con openMSX:

    openmsx -machine Philips_VG_8020 -cart roadfighter.rom

Y si se quiere ver la otra compilación, la misma orden con
`roadfighter_dificil.rom`. La diferencia está en la etapa 5, y es un tramo.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**54** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 22 | 258 | `descomprime_con_destino_dentro` (0x460B) = `descomprime` |
| [Konami’s Soccer](https://antxiko.github.io/KonamisSoccer-disassembly/es/) | 22 | 272 | `lee_el_mando` (0x46C3) = `lee_el_mando_1` |
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 21 | 245 | `descomprime_con_destino_dentro` (0x460B) = `guion_rle` |
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 20 | 244 | `lee_el_mando` (0x46C3) = `lee_mando_y_teclado` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 19 | 247 | `lee_el_mando` (0x46C3) = `lee_mando_y_teclado` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 19 | 215 | `descomprime_con_destino_dentro` (0x460B) = `descomprime_a_vram` |
| [King's Valley](https://antxiko.github.io/KingsValley-disassembly/es/) | 17 | 218 | `init_del_cartucho` (0x404F) = `arranca_el_juego` |
| [Yie Ar Kung-Fu](https://antxiko.github.io/YieArKungFu-disassembly/es/) | 17 | 162 | `escribe_rotulo` (0x45F0) = `dibuja_la_lista` |
| [Nemesis / Gradius](https://antxiko.github.io/Nemesis-disassembly/es/) | 16 | 199 | `descomprime_con_destino_dentro` (0x460B) = `descomprime_con_destino` |
| [Konami's Boxing](https://antxiko.github.io/Boxing-disassembly/es/) | 15 | 143 | `escribe_rotulo` (0x45F0) = `pinta_texto` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
