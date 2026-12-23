# Erdős 634 · tercera etapa

**Actualización.** La [cuarta etapa](../round4/README.md) resuelve la posición de control de 1.302 piezas y excluye el segundo caso de una sola arista invertida.

**Estado.** La cuadrícula de 361 piezas tiene un entorno completo dentro de un polígono local. Sigue abierta su extensión al triángulo de 6.859 piezas, y también la existencia de cualquier otra disección con ese recuento.

## Qué se puede prolongar

| Figura en la forma theta de lados 3.610, 3.610, 3.249 | Resultado |
|---|---|
| Triángulo de 361 piezas con una capa en cada lado axial | [Construcción de 741 piezas](shell.md), extensible dentro de una cuadrícula |
| Paralelogramo de 3.420 piezas en la esquina | [Imposible completar](anchor.md). Deja dos triángulos de escalas 9 y 10 |
| Rectángulo interior de 2.982 piezas en la posición ensayada | [Imposible completar](offset.md). El vértice superior derecho tiene distancia normalizada 99 y necesita al menos 107,38 |
| Trapecio de siete capas y 3.021 piezas | Imposible en cualquier traslación de [la posición con el lado largo abajo](margin.md) y [su giro de media vuelta](turned.md), incluidos los reflejos por simetría del objetivo. El [argumento del borde superior](topword.md) termina la segunda prueba |
| Trapecio de seis capas y 2.641 piezas en las mismas orientaciones | [Condición necesaria en los tres residuos](offset.md). Quedan posiciones posibles según este criterio |
| Rectángulo interior de 1.302 piezas | [Posición de control](anchor.md). Las tres distancias mínimas superan 300. Su [complemento de 5.557 unidades resulta imposible](../round4/core.md) |

Las dos exclusiones de trapecios se refieren a los ejes especificados. No se supone que una disección con una cuadrícula de 361 tenga que contener todas esas capas. La prueba de las bandas obligatorias impone hipótesis adicionales.

## Qué se ha demostrado

* Una región similar a la pieza de lados 90, 19, 100 ampliada 19 veces tiene exactamente dos disecciones. El mismo [teorema de rigidez](grid.md) vale para ambas familias a escala $e+f$. Se puede [cambiar el entorno](shell.md) de una de estas regiones, con una [fórmula general](exchange.md). La [prueba de las bandas obligatorias](forced.md) explicita las hipótesis sobre la componente madre.
* La [obstrucción de esquina](anchor.md) vale para cualquier paralelogramo que deje dos huecos triangulares en esa disposición. El [análisis de sectores](offset.md) permite que los índices de orientación sean arbitrarios. En el caso de las siete capas se trata explícitamente el contacto con una pieza que atraviesa el vértice del trapecio.
* En theta con $f=e+1$, $e\ge3$, $t\le e+f$, dentro de los índices inferiores de $-3$ a $0$, el [teorema principal de esta etapa](central.md) obliga a que haya una arista corta de signo contrario en la identidad que no esté emparejada con la misma mano e índice. Permite pares con signos opuestos. La prueba usa las definiciones de [las corrientes](../current.md) y el argumento angular de [theta](../theta.md). Los casos son una [región lateral corta](deform.md), una [región opuesta pequeña](opposite.md) y una [región lateral larga](long_general.md). Los lemas intermedios son [el umbral de altura](sharp_height.md), [la exclusión del segundo índice lateral](no_minus2.md), [la región de la base](short_base.md), [el transporte](transport.md) y [las alturas posibles](lift.md).
* La [clasificación de una sola arista invertida](single.md) reduce su red a tres casos geométricos. En la alternativa con una arista axial enfrente, la inversión horizontal queda excluida tanto [en el camino terminal](one_turn.md) como [en el opuesto](other_turn.md), en este último mediante la [prueba para la región de base pura](yturn.md). El [invariante por paridad](parity.md) ofrece un filtro adicional sobre los recorridos.

## Comprobaciones

Con Python 3.9 o posterior, sin dependencias externas y con las aserciones habilitadas, ejecutar desde la raíz de este repositorio

```sh
python3 -B local634/round3/replay.py
```

[El lanzador](replay.py) repite las ocho comprobaciones y compara las salidas con los archivos de texto. [shell.py](shell.py) y [anchor.py](anchor.py) certifican particiones de polígonos concretos por aritmética exacta y cancelación de bordes orientados. [single.py](single.py) enumera sectores por multiplicidades enteras y [pairfans.py](pairfans.py) comprueba los solapamientos en dos vértices. Estos dos últimos filtros son locales. Los programas [offset.py](offset.py) y [turned.py](turned.py) verifican las cotas por iteración y las posibilidades de contacto en el extremo del trapecio. Los programas [check_long.py](check_long.py) y [audit_general.py](audit_general.py) contrastan partes aritméticas del argumento de alturas en intervalos finitos. La prueba general se encuentra en los textos matemáticos. Ningún programa pretende haber recorrido todas las disecciones posibles de 6.859 piezas.

Las referencias para la reducción a dos familias figuran en [el resumen de la segunda etapa](../geometry.md) y [el primer manuscrito](../../paper.md). La revisión adversarial interna no establece prioridad ni equivale a una validación independiente de la literatura.
