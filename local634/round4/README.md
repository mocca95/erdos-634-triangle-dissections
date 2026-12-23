# Erdős 634 · cuarta etapa

**Estado.** Queda descartado el núcleo de 361 en la posición estudiada en la [tercera etapa](../round3/README.md). No se sabe si ese núcleo entra en otra posición ni si existe alguna disección de 6.859. [RESEARCH.md](../../RESEARCH.md) recoge la pregunta original, el alcance de los trabajos anteriores y los pasos pendientes.

## El núcleo y su posición

En theta, las coordenadas físicas $(x,y)$ representan $x+zy$, con $|z|=1$ y $z+1/z=9/10$. Para convertir una posición de cuadrícula a coordenadas físicas se multiplica la primera coordenada por 19 y la segunda por 90. Los tres números siguientes miden la distancia perpendicular a un lado dividida por el seno del ángulo de la base.

| Figura colocada en la prueba anterior | $XO$ | $XY$ | $YO$ | Resultado |
|---|---:|---:|---:|---|
| Triángulo de 361 | 423 | 450 | 521 | Imposible |
| Trapecio de 741 | 323 | 450 | 431 | Imposible |
| Rectángulo de 1.302 | 304 | 360 | 331 | Imposible |
| Mismo rectángulo desplazado once columnas a la izquierda | 95 | 360 | 540 | Pasa el filtro de distancias enteras |

Cada columna da el mínimo sobre la figura. La [prueba de posición](core.md) utiliza sólo una esquina. También descarta todos los desplazamientos del triángulo hacia arriba y a la derecha por números enteros de filas y columnas. El [generador y comprobador](core.py) calcula los vértices a partir de las piezas y verifica ambas posiciones.

## Alcance de las demostraciones

* El [recorrido hacia un lado](projection.md) acota los exponentes por la distancia inicial y da una obstrucción sin imponer las orientaciones del resto de la disección. El [cálculo para las dos familias](monoids.md) caracteriza las sumas enteras de la relajación en el intervalo de índices indicado. La [componente paralela al lado](tangent.md) excluye además, en ángulo doble, las sumas adicionales hasta 348.
* Para las [seis capas](parallel.md) en theta, con el lado largo abajo y altura entera, las [filas horizontales](rows.md) y el [cálculo a altura 171](ninth.md) dejan inicialmente 33 traslaciones. El [corte derecho](drop.md), la [eliminación de los tramos paralelos](strict.md) y el [último ángulo sobre el borde](terminal.md) reducen esa cota a **32**. También impiden completar un [nuevo ejemplo de 2.886 piezas](frontier.md) que satisface las pruebas de área y paridad. Si los tres márgenes son enteros quedan a lo sumo tres, a altura 190. En ese caso las [condiciones de los cortes](cuts.md) relacionan los dos lados oblicuos. Con $d=38$ en las ocho primeras filas el [desplazamiento paralelo necesario](shifts.md) exige una pared de longitud al menos 900. No se ha supuesto que estas capas deban rodear a todo núcleo de 361.
* Para los índices centrales en theta, sean $e\ge3$, $f=e+1$, $t\le e+f$ y supóngase una única arista corta invertida sin emparejar en la identidad. De los [tres casos](../round3/single.md), queda excluido el de dos entradas y dos salidas en todas las direcciones, por el [análisis horizontal](horizontal.md) y el [oblicuo](oblique.md). En el caso de tres salidas hay una [restricción con hipótesis adicionales](second_source.md).
* En ángulo doble, la [obstrucción de las tres regiones](double_stacks.md) se aplica a la disposición especificada con un triángulo similar en la esquina. La [generalización](macro_general.md) da el umbral necesario $t\ge2v$. Sin ese triángulo y conservando dos bandas estándar queda un [trapecio de 1.881 piezas](trapezoid.md). Sus dos tipos de borde superior están restringidos. En el caso de diez lados cortos, el [análisis de niveles próximos](short_depth.md) sólo permite una sucesión inicial sobre una recta en una de dos listas de distancias.

## Reproducción

Desde la raíz del proyecto, con Python 3.9 o posterior, aserciones habilitadas y un compilador C99 disponible como `cc`, ejecutar

```sh
python3 -B local634/round4/replay.py
python3 -B local634/round3/replay.py
```

[El lanzador](replay.py) compara las trece salidas de la cuarta etapa con sus archivos guardados. [verify.py](verify.py) y [tangent.py](tangent.py) compilan [el filtro de estados](projection_filter.c) en un directorio temporal con cotas de [projection_input.py](projection_input.py). Se comprueban los límites de los enteros y los testigos de las sumas nuevas. Las demostraciones geométricas explican cuándo una cuenta finita es exhaustiva y qué se pierde al olvidar la incidencia. Las comprobaciones de ejemplos y la revisión interna no equivalen a una revisión externa ni establecen prioridad.
