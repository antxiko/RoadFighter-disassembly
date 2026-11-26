# What the cartridge draws

Under each picture is where it comes from and what is on it.

![The title screen, built by running the cartridge's own steps. The big wordmark slides in from both sides, which is why the word ROAD is stored backwards in the ROM, with its 0xFF in front](imagenes/titulo.png)

*<b>The title screen</b>, built by running the cartridge's own steps. The big wordmark slides in from both sides, which is why the word ROAD is stored <b>backwards</b> in the ROM, with its 0xFF in front*

![The start line, with the finish arch and the START sign. This screen comes from no list: the routine at 0x77C8 builds it by hand, pasting eight patches one after another, each call inheriting the destination the previous one left behind](imagenes/salida.png)

*The <b>start line</b>, with the finish arch and the START sign. This screen comes from no list: the routine at 0x77C8 builds it by hand, pasting eight patches one after another, each call inheriting the destination the previous one left behind*

![Stage 1, a hundred and twenty rows in a row. Not a capture and not a map: it is the cartridge's road engine run in Python. You can pick out the houses with their hedges, the swimming pool, the parked cars, the tennis courts and a Konami billboard near the top](imagenes/pista_1.png)

*<b>Stage 1</b>, a hundred and twenty rows in a row. Not a capture and not a map: it is the cartridge's road engine run in Python. You can pick out the houses with their hedges, the swimming pool, the parked cars, the tennis courts and a <b>Konami</b> billboard near the top*

![Stage 2: the beach. The road narrows towards the end of the stretch, and the four columns on the left come from this stage's own cyclic list, the one at 0x7DC5](imagenes/pista_2.png)

*<b>Stage 2</b>: the beach. The road narrows towards the end of the stretch, and the four columns on the left come from this stage's own cyclic list, the one at 0x7DC5*

![Stage 3: the only one that draws the whole row from a word of bits, and the only one with its own road tiles - 0x9B and 0x04 instead of 0x80 and 0x0F - which is what gives it that different edge](imagenes/pista_3.png)

*<b>Stage 3</b>: the only one that draws the whole row from a word of bits, and the only one with its own road tiles - 0x9B and 0x04 instead of 0x80 and 0x0F - which is what gives it that different edge*

![Stage 4: the S-bend. Only the seven columns on one side are stored; the ones on the other are computed by adding 0x0D to each tile, which is the jump from a drawing to its mirrored version](imagenes/pista_4.png)

*<b>Stage 4</b>: the S-bend. Only the seven columns on one side are stored; the ones on the other are computed by adding 0x0D to each tile, which is the jump from a drawing to its mirrored version*

![Stage 5, the one that tells the two builds apart. Byte 0x53CB, the only difference between them, is the fifteenth segment of this row of the plan](imagenes/pista_5.png)

*<b>Stage 5</b>, the one that tells the two builds apart. Byte 0x53CB, the only difference between them, is the fifteenth segment of this row of the plan*

![Stage 6: the last one, the one that ends with GOAL instead of CHECK POINT. It brings its own set of scripts - shared with none of the others - and another KONAMI billboard, this one in capitals](imagenes/pista_6.png)

*<b>Stage 6</b>: the last one, the one that ends with GOAL instead of CHECK POINT. It brings its own set of scripts - shared with none of the others - and another <b>KONAMI</b> billboard, this one in capitals*

![The stage 1 tiles with their colour, exactly as they end up in VRAM. At the top the complete font, ordered like ASCII from the space onwards; that is why the cartridge's text reads by subtracting 0x20 from the pattern index. SPEED and FUEL are in there too, and the Konami billboard](imagenes/tiles.png)

*The <b>stage 1 tiles</b> with their colour, exactly as they end up in VRAM. At the top the complete font, ordered like ASCII from the space onwards; that is why the cartridge's text reads by subtracting 0x20 from the pattern index. SPEED and FUEL are in there too, and the Konami billboard*

![The sprite patterns, in white because on the MSX1 a sprite's colour lives in its attribute and not in the pattern. The cars in their poses are all there, the explosions, the flags and the score pop-ups: 300, 500, 800 and 1000](imagenes/sprites.png)

*The <b>sprite patterns</b>, in white because on the MSX1 a sprite's colour lives in its attribute and not in the pattern. The cars in their poses are all there, the explosions, the flags and the score pop-ups: <b>300, 500, 800 and 1000</b>*
