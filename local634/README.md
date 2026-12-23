# Erdős 634 · Segunda etapa

La [cuarta etapa](round4/README.md) descarta el propio núcleo de 361 en la posición de control y estudia otras posiciones y las dos formas candidatas.

El [problema 634](https://erdosproblemaday.com/problem/634) pide determinar todos los enteros positivos $n$ para los que algún triángulo no degenerado admite una disección en $n$ triángulos congruentes. Se permiten reflexiones y contactos parciales.

**Estado.** Resultados parciales revisados internamente. La clasificación general sigue abierta. La [bitácora](../RESEARCH.md) separa estos archivos de la contribución anterior.

La [tercera etapa](round3/README.md) continúa con la cuadrícula de 361 piezas, las pruebas de imposibilidad para varias extensiones y los caminos con aristas invertidas.

## Resultados principales

* [Geometría de las componentes mixtas](geometry.md). Para todo primo $p\equiv19\pmod{24}$, una disección de $p^3$ piezas necesitaría al menos siete direcciones de arista, contando cada recta y su inversa una sola vez. Se usan la reducción de Paliy para esos cubos y una prueba por transmisión de corrientes y anchura de secciones. Con cuatro índices inferiores, una rama tiene que ocupar un índice intermedio. Se precisan los casos de theta y ángulo doble.
* [El último tramo horizontal](terminal.md). En theta, con índices de $-3$ a 0 y los signos prescritos en la identidad, la componente que suministra ese tramo tiene que ramificarse. Las [cotas de extensión](span.md) y la [proyección sobre una sola componente](height.md) restringen la profundidad, los signos y los tamaños de las ramas. Una rama lateral de altura menor que $e^2 f$ en las coordenadas del texto necesita [una componente mixta de corriente nula](deep.md).
* [Perfiles que pasan los balances](phase_obstruction.md). Se exhiben datos enteros para 6.859 y 6.156 que superan los controles numéricos especificados. La geometría descarta las configuraciones básicas. Estos datos muestran la información que se pierde al omitir la posición de las piezas.
* [Cuatro recurrencias](recurrence.md) y [versión ponderada](weighted.md). Una caracterización recursiva exacta, con alfabetos fijos y cinco coeficientes enteros para los defectos de longitud. Fuera de las familias clásicas la versión ponderada cuenta las disecciones con base marcada hasta semejanza directa. Las fórmulas siguen requiriendo muchas palabras. [Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SEPARATOR.md) ya proporcionaba un algoritmo finito por separadores.
* [Límites de las recurrencias lineales](limits.md) y [lectura determinista de dígitos](deterministic.md). Son obstrucciones para modelos de cálculo específicos. No hay aquí una cota general de tiempo para decidir el problema.

## Verificación reproducible

Python 3.10 o posterior, sólo biblioteca estándar. Desde esta carpeta, sin activar la opción de suprimir aserciones, se pueden ejecutar las siguientes pruebas.

```sh
python3 -B audit.py
python3 -B exact_checks.py
python3 -B phase_obstruction.py
python3 -B recurrence.py -n 4
python3 -B independent.py 4
python3 -B replay.py
python3 -B layouts/sweep.py
```

| Programa | Qué comprueba | Referencia |
|---|---|---|
| `audit.py` | Familias candidatas en dos cubos, tamaño de las capas iniciales, alturas y desigualdades para $8\le e\le10000$ | [Salida](audit.txt) |
| `exact_checks.py` | Cambios de base en coordenadas racionales, polígonos, congruencias y coeficientes de los dos polinomios de corriente | [Código](exact_checks.py) |
| `phase_obstruction.py` | Perfiles de fase para $9\le f\le200$, desplazamientos y dos variantes de 6.859 | [Salida](phase_output.txt) |
| `recurrence.py`, `independent.py` | Dos enumeraciones con distintos tratamientos de las uniones entre bancos de aristas, hasta cuatro piezas | [Salida conjunta](computations.txt) |
| `replay.py` | Extracción y repetición de trayectorias desde construcciones de 160, 480, 7.560, 9.464 y 16.200 piezas | [Últimas cinco líneas](computations.txt) |
| `layouts/sweep.py` | Búsqueda limitada de configuraciones de ángulo doble | [Alcance](layouts/README.md) y [salida](layouts/sweep.txt) |

El reproductor usa los generadores [F1](../f1_theorem.py) y [de bandas](../strips.py) de la carpeta superior. Las trayectorias grandes parten de disecciones conocidas. Sólo las enumeraciones pequeñas agotan los estados de la recurrencia en los tamaños indicados. Los controles finitos son auxiliares. Las pruebas generales están en los documentos enlazados.

## Qué queda pendiente

Para 6.859 hay dos formas posibles. Ninguna construcción verificada ni exclusión incondicional se obtuvo para ambas. Sigue sin haber una razón general que imponga los signos de la identidad o reduzca cualquier árbol de componentes a los casos tratados. Para 54.872 los parámetros ni siquiera satisfacen la hipótesis del umbral. La búsqueda de antecedentes y la revisión por subagentes no constituyen una certificación de novedad ni arbitraje externo.
