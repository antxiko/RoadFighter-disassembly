# Lo que el cartucho dibuja

Debajo de cada imagen esta de donde sale y que se esta viendo.

![La pantalla de titulo, montada ejecutando los pasos del propio cartucho. El rotulo grande entra deslizandose desde los dos lados, y por eso la palabra ROAD esta guardada al reves en la ROM, con su 0xFF por delante](../imagenes/titulo.png)

*<b>La pantalla de titulo</b>, montada ejecutando los pasos del propio cartucho. El rotulo grande entra deslizandose desde los dos lados, y por eso la palabra ROAD esta guardada <b>al reves</b> en la ROM, con su 0xFF por delante*

![La salida, con el arco de meta y el rotulo START. Esta pantalla no sale de ninguna lista: la monta a mano la rutina de 0x77C8, pegando ocho retales uno detras de otro y heredando cada llamada el destino que dejo la anterior](../imagenes/salida.png)

*La <b>salida</b>, con el arco de meta y el rotulo START. Esta pantalla no sale de ninguna lista: la monta a mano la rutina de 0x77C8, pegando ocho retales uno detras de otro y heredando cada llamada el destino que dejo la anterior*

![Etapa 1, ciento veinte filas seguidas. No es una captura ni un mapa: es el motor de carretera del cartucho ejecutado en Python. Se ven las casas con su seto, la piscina, los coches aparcados, las pistas de tenis y un cartel de Konami al principio](../imagenes/pista_1.png)

*<b>Etapa 1</b>, ciento veinte filas seguidas. No es una captura ni un mapa: es el motor de carretera del cartucho ejecutado en Python. Se ven las casas con su seto, la piscina, los coches aparcados, las pistas de tenis y un cartel de <b>Konami</b> al principio*

![Etapa 2: la playa. La calzada se estrecha hacia el final del tramo, y las cuatro columnas de la izquierda salen de una lista ciclica propia de esta etapa, la de 0x7DC5](../imagenes/pista_2.png)

*<b>Etapa 2</b>: la playa. La calzada se estrecha hacia el final del tramo, y las cuatro columnas de la izquierda salen de una lista ciclica propia de esta etapa, la de 0x7DC5*

![Etapa 3: la unica que dibuja la fila entera desde una palabra de bits, y la unica que tiene tiles de calzada propios -0x9B y 0x04 en vez de 0x80 y 0x0F-, que es lo que le da ese borde distinto](../imagenes/pista_3.png)

*<b>Etapa 3</b>: la unica que dibuja la fila entera desde una palabra de bits, y la unica que tiene tiles de calzada propios -0x9B y 0x04 en vez de 0x80 y 0x0F-, que es lo que le da ese borde distinto*

![Etapa 4: la curva en S. Aqui solo estan guardadas las siete columnas de un lado; las del otro se calculan sumando 0x0D a cada tile, que es el salto de un dibujo a su version espejada](../imagenes/pista_4.png)

*<b>Etapa 4</b>: la curva en S. Aqui solo estan guardadas las siete columnas de un lado; las del otro se calculan sumando 0x0D a cada tile, que es el salto de un dibujo a su version espejada*

![Etapa 5, la que separa las dos compilaciones. El byte 0x53CB, el unico que las diferencia, es el decimoquinto tramo de esta fila del plan](../imagenes/pista_5.png)

*<b>Etapa 5</b>, la que separa las dos compilaciones. El byte 0x53CB, el unico que las diferencia, es el decimoquinto tramo de esta fila del plan*

![Etapa 6: la ultima, la que remata con GOAL en vez de CHECK POINT. Trae su propio juego de guiones -no lo comparte con ninguna- y otro cartel de KONAMI, este en mayusculas](../imagenes/pista_6.png)

*<b>Etapa 6</b>: la ultima, la que remata con GOAL en vez de CHECK POINT. Trae su propio juego de guiones -no lo comparte con ninguna- y otro cartel de <b>KONAMI</b>, este en mayusculas*

![Los tiles de la etapa 1 con su color, tal como quedan en la VRAM. Arriba la fuente completa, ordenada como el ASCII a partir del espacio; por eso los textos del cartucho se leen restando 0x20 al indice de patron. Se ven tambien SPEED y FUEL, y el cartel de Konami](../imagenes/tiles.png)

*Los <b>tiles de la etapa 1</b> con su color, tal como quedan en la VRAM. Arriba la fuente completa, ordenada como el ASCII a partir del espacio; por eso los textos del cartucho se leen restando 0x20 al indice de patron. Se ven tambien SPEED y FUEL, y el cartel de Konami*

![Los patrones de sprite, en blanco porque en el MSX1 el color de un sprite va en su atributo y no en el patron. Estan los coches en sus posturas, las explosiones, las banderas y los rotulos de puntos: 300, 500, 800 y 1000](../imagenes/sprites.png)

*Los <b>patrones de sprite</b>, en blanco porque en el MSX1 el color de un sprite va en su atributo y no en el patron. Estan los coches en sus posturas, las explosiones, las banderas y los rotulos de puntos: <b>300, 500, 800 y 1000</b>*
