# Probabilidad y Estadística

Un programa con menú para la **Casio fx-9750GII**. Calcula cosas de Probabilidad y Estadística que la calculadora no trae resueltas. Para binomial, Poisson, hipergeométrica y normal, usá **STAT > DIST**.

| Menú | Test de proporción | Datos |
|---|---|---|
| ![Menú con las cinco opciones](screenshots/menu.png) | ![Valores críticos, beta, potencia y p-valor](screenshots/test.png) | ![Promedio, desvío, simetría y kurtosis](screenshots/datos.png) |
| **Integral doble** | **Markov** | **Tiempo Poisson** |
| ![Integral, esperanzas, varianzas y covarianza](screenshots/integral.png) | ![Distribución estacionaria de tres estados](screenshots/markov.png) | ![Tiempo con la aproximación normal y exacto](screenshots/poisson.png) |

Las capturas están recreadas en la PC ejecutando el programa en una simulación. En la calculadora, la tipografía puede variar un poco. Los resultados coinciden con los de varios finales resueltos, pero todavía no lo probé en la calculadora real.

## Cómo se usa

Elegí una opción, escribí cada dato y apretá `EXE`. Podés escribir cuentas, como `1÷12`. Con los resultados en pantalla, cualquier tecla sigue. Para cortar en cualquier momento, apretá `AC`.

La calculadora muestra los números chicos en notación científica: `3.665E-04` es 0,0003665.

### 1. Test de proporción

| Pide | Qué poner |
|---|---|
| `P0` | La proporción de la hipótesis nula |
| `N` | El tamaño de la muestra |
| `COLA` | `1` si H1 es p > p0, `2` si es p < p0, `3` si es p ≠ p0 |
| `ALFA` | El nivel de significación. Con `0` te pide el valor crítico (`PC`) y calcula alfa |
| `P REAL` | La proporción real, para calcular beta y la potencia. Con `0` lo saltea |
| `P OBS` | La proporción observada, para calcular el p-valor. Con `0` lo saltea |

Las proporciones y alfa van como `0.25` o como `25`. Desde `1` en adelante las toma como porcentaje, así que `1` es 1 %. Usa la aproximación normal, sin corrección por continuidad.

**Ejemplo:** `P0` 0.25, `N` 400, `COLA` 3, `ALFA` 0.06, `P REAL` 0.18 y `P OBS` 0.29 dan la captura de arriba.

### 2. Datos

En `N` poné cuántos datos vas a escribir, o `0` para usar los que ya están en `List 1`. Muestra la suma, el promedio, el desvío `S`, la simetría (`SIM`) y la kurtosis (`KURT`).

- `S` divide por n-1.
- La simetría es Σ(x - promedio)³ / (n·S³).
- La kurtosis es Σ(x - promedio)⁴ / (n·S⁴) - 3.

Otros libros y programas usan fórmulas un poco distintas, así que fijate cuál usa tu cátedra.

### 3. Integral doble

Integra `F(X,T)`, con `X` adentro y `T` afuera. Los límites de `X` pueden depender de `T`, y los de `T` son números. Si tu ejercicio usa otras letras, cambialas por `X` y `T`.

**Ejemplo:** para f = 1/50 con 20 ≤ t ≤ 40 y t ≤ x ≤ 5t/4 - 5:

| Pide | Qué poner |
|---|---|
| `F(X,T)` | `1÷50` |
| `X DESDE` | `T` |
| `X HASTA` | `5T÷4-5` |
| `T DESDE` | `20` |
| `T HASTA` | `40` |

- `INT` es la integral. Si pusiste una densidad, es la probabilidad de esa región.
- Las esperanzas, las varianzas y la covarianza son las de la región que integraste. Para las de todo el problema, integrá la densidad completa: `INT` tiene que dar 1.
- Para una probabilidad condicional, hacé dos integrales y dividilas.
- Si aparece `APROXIMADO`, los decimales pueden no ser exactos. Suele pasar cuando la función o los límites cambian de fórmula. Partí la región ahí y sumá.

### 4. Markov

Pide la cantidad de estados (de 2 a 6) y las probabilidades fila por fila. La última de cada fila no la pide, porque es lo que falta para llegar a 1. Si la fila se pasa de 1, la vuelve a pedir.

Después pide el estado inicial, la cantidad de pasos y un estado a evitar (`0` si no hay). Muestra:

1. La probabilidad de estar en cada estado después de esos pasos. Si evitás un estado, `TOT` es la probabilidad de no haber pasado por él.
2. La distribución estacionaria. Si hay más de una, avisa.

Que exista la distribución estacionaria no alcanza para usarla a largo plazo. La cadena también tiene que ser regular.

### 5. Tiempo Poisson

Calcula cuánto tiempo hace falta para que la probabilidad de tener al menos `EVENTOS` sea `PROB`. `TASA` es la cantidad de eventos por unidad de tiempo.

Da dos resultados: con la aproximación normal y corrección por continuidad, y el exacto. No son iguales, y la diferencia crece con pocos eventos.

**Ejemplo:** `TASA` 1÷12, `EVENTOS` 50 y `PROB` 0.9 dan 712,5 con la normal y 710,99 exacto.

## Archivos

Solo hay que pasar [`PROBA.G1M`](PROBA.G1M). Ocupa cerca de 3,5 KB.

**Antes de instalarlo:** al usarlo se borran `List 25`, `List 26`, `Mat A`, `Mat B` y las funciones `Y1`, `Y2` e `Y3` del modo GRAPH. Si escribís datos en la opción 2, también se borra `List 1`. Cambian casi todas las variables, menos la `L`, donde el 2048 guarda el récord.

Antes de llevarlo a un examen, preguntá si se pueden usar programas.

## Instalación

Necesitás una PC con Windows y un cable USB que transmita datos (algunos solo cargan).

### 1. Preparar la PC

1. Bajá [FA-124, el programa de Casio](https://edu.casio.com/forteachers/er/software), para pasar archivos a la calculadora.
2. Instalalo **antes** de conectar la calculadora y aceptá el controlador USB si te lo pide.
3. Descargá el archivo `PROBA.G1M` de esta carpeta.

### 2. Conectar la calculadora

1. Conectá el cable a la PC y después a la calculadora. Usá un puerto de la PC, no un hub.
2. Si aparece un menú en la calculadora, apretá `F1` (Data Transfer). Si no aparece, entrá a **LINK** y apretá `F2` (RECV).
3. Esperá a que diga "Receiving...".
4. En FA-124, abrí **Tool > Model Type** y elegí **fx-9860G Series/fx-9750GII/fx-7400GII**.
5. Hacé clic en el botón **Connect** de la ventana Calculator.

### 3. Pasar el archivo

1. En la ventana FA-124, hacé clic derecho en la imagen de memoria, elegí **Import** y seleccioná `PROBA.G1M`.
2. Abrí la imagen de memoria y arrastrá el programa a la ventana Calculator.
3. Hacé clic en **Disconnect**.
4. En la calculadora, entrá a **PRGM**, elegí `PROBA` y apretá `EXE`.

### Si no conecta

- Fijate que la calculadora siga diciendo "Receiving...". Ese mensaje puede aparecer aunque el cable no haga contacto, así que empujá la ficha hasta el fondo. Windows tiene que hacer el sonido de dispositivo conectado una sola vez. Si se repite, la conexión se está cortando.
- En **LINK**, apretá `F4` (CABL) y elegí **USB**, no 3PIN.
- Probá con otro cable u otro puerto.
- Si FA-124 se traba al conectar, reiniciá la conexión en este orden:
  1. Cerrá FA-124 desde el Administrador de tareas.
  2. Desenchufá la calculadora, apagala y volvé a prenderla.
  3. Abrí FA-124 y revisá **Tool > Model Type**.
  4. Enchufá la calculadora y esperá a que diga "Receiving...".
  5. Hacé clic en **Connect** una sola vez y esperá hasta un minuto.
- En Windows 11 puede aparecer un aviso de que se bloqueó `CESG64.sys`, el controlador USB de Casio. Lo más seguro es usar una PC con Windows 10. Hay otra opción en [esta guía (en inglés)](https://github.com/matsdah/Casio-fx-9750GII/blob/7aef2ce/docs/windows-11-driver.md).

## Modificar el programa

El código está en [`PROBA.txt`](PROBA.txt). Para volver a generar el `.G1M` necesitás Python 3. Desde la carpeta principal del repositorio:

```sh
python tools/g1m.py PROBA/PROBA.txt
```
