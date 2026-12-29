# Buscaminas

El Buscaminas para la **Casio fx-9750GII**, en un tablero de 9×9 con 10 minas. Ganás cuando abrís todas las casillas que no tienen mina.

| Partida | Victoria | Final |
|---|---|---|
| ![Partida en curso, con tres banderas](screenshots/game.png) | ![Tablero completo y mensaje de victoria](screenshots/win.png) | ![Partida perdida, con las minas a la vista](screenshots/over.png) |

Las capturas están recreadas en la PC ejecutando el programa en una simulación. En la calculadora, la tipografía puede variar un poco. Todavía no lo probé en la calculadora real.

## Cómo se juega

- Un punto es una casilla cerrada, y un espacio vacío es una abierta sin minas alrededor.
- Cada número dice cuántas minas hay en las 8 casillas vecinas.
- `F` es una bandera y `X` es una mina, que se muestra al perder.
- La primera casilla que abrís nunca tiene mina, y tampoco sus vecinas.

El número al lado de `MINAS` es cuántas banderas te quedan.

## Controles

| Tecla | Acción |
|---|---|
| `▲` `▼` `◄` `►` | Mover el cursor. Si te pasás de un borde, aparece del otro lado |
| `EXE` | Abrir la casilla. Al terminar, empezar otra partida |
| `F1` | Poner o sacar una bandera. Una casilla con bandera no se puede abrir |
| `EXIT` | Salir. Durante la partida confirmás con `EXE` y cancelás con cualquier otra tecla |

La primera casilla es la que más tarda, porque ahí se reparten las minas. Las zonas vacías grandes se abren de a poco.

## Archivos

Solo hay que pasar [`MINAS.G1M`](MINAS.G1M). Ocupa cerca de 1,5 KB y no usa imágenes.

**Antes de instalarlo:** al jugar se borran las listas de la `List 23` a la `List 26`, y cambian varias variables de la `A` a la `W`. No toca la `L`, donde el 2048 guarda el récord.

## Instalación

Necesitás una PC con Windows y un cable USB que transmita datos (algunos solo cargan).

### 1. Preparar la PC

1. Bajá [FA-124, el programa de Casio](https://edu.casio.com/forteachers/er/software), para pasar archivos a la calculadora.
2. Instalalo **antes** de conectar la calculadora y aceptá el controlador USB si te lo pide.
3. Descargá el archivo `MINAS.G1M` de esta carpeta.

### 2. Conectar la calculadora

1. Conectá el cable a la PC y después a la calculadora. Usá un puerto de la PC, no un hub.
2. Si aparece un menú en la calculadora, apretá `F1` (Data Transfer). Si no aparece, entrá a **LINK** y apretá `F2` (RECV).
3. Esperá a que diga "Receiving...".
4. En FA-124, abrí **Tool > Model Type** y elegí **fx-9860G Series/fx-9750GII/fx-7400GII**.
5. Hacé clic en el botón **Connect** de la ventana Calculator.

### 3. Pasar el archivo

1. En la ventana FA-124, hacé clic derecho en la imagen de memoria, elegí **Import** y seleccioná `MINAS.G1M`.
2. Abrí la imagen de memoria y arrastrá el programa a la ventana Calculator.
3. Hacé clic en **Disconnect**.
4. En la calculadora, entrá a **PRGM**, elegí `MINAS` y apretá `EXE`.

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

## Modificar el juego

El código está en [`MINAS.txt`](MINAS.txt). Para volver a generar el `.G1M` necesitás Python 3. Desde la carpeta principal del repositorio:

```sh
python tools/g1m.py MINAS/MINAS.txt
```
