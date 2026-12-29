# Connect Four

Cuatro en línea para dos jugadores en la **Casio fx-9750GII**. El tablero tiene 20 columnas y 7 filas, y gana quien junta cuatro fichas seguidas en horizontal, vertical o diagonal.

| Inicio | Partida | Final |
|---|---|---|
| ![Pantalla de inicio con el título Connect Four](screenshots/title.png) | ![Partida en curso con la guía activada](screenshots/game.png) | ![Pantalla final: gana X](screenshots/win.png) |

Las capturas están recreadas en la PC con las imágenes y las instrucciones de dibujo del juego. En la calculadora, la tipografía puede variar un poco.

## Cómo se juega

Los jugadores se turnan con la misma calculadora. La ficha del turno actual aparece abajo a la izquierda.

| Tecla | Acción |
|---|---|
| `◄` `►` | Mover el cursor de columna |
| `EXE` | Soltar la ficha, o empezar otra ronda al terminar |
| `MENU` | Activar o desactivar la guía, un punto que marca dónde cae la ficha |
| `EXIT` | Salir (pide confirmación) |

La barra de abajo muestra el turno, si la guía está activada, la cantidad de jugadas y las rondas ganadas por cada uno.

## Archivos

Hay que pasar los tres:

| Archivo | Qué es |
|---|---|
| [`CONNECT4.G1M`](CONNECT4.G1M) | El programa |
| [`PICT7.G1M`](PICT7.G1M) | La pantalla de inicio |
| [`PICT8.G1M`](PICT8.G1M) | El tablero |

**Antes de instalarlo:** se reemplaza lo que tengas guardado en las imágenes 7 y 8. Al jugar, también se borran `List 1`, `List 9` y `Mat A`.

## Instalación

Necesitás una PC con Windows y un cable USB que transmita datos (algunos solo cargan).

### 1. Preparar la PC

1. Bajá [FA-124, el programa de Casio](https://edu.casio.com/forteachers/er/software), para pasar archivos a la calculadora.
2. Instalalo **antes** de conectar la calculadora y aceptá el controlador USB si te lo pide.
3. Descargá los archivos `.G1M` de esta carpeta.

### 2. Conectar la calculadora

1. Conectá el cable a la PC y después a la calculadora. Usá un puerto de la PC, no un hub.
2. Si aparece un menú en la calculadora, apretá `F1` (Data Transfer). Si no aparece, entrá a **LINK** y apretá `F2` (RECV).
3. Esperá a que diga "Receiving...".
4. En FA-124, abrí **Tool > Model Type** y elegí **fx-9860G Series/fx-9750GII/fx-7400GII**.
5. Hacé clic en el botón **Connect** de la ventana Calculator.

### 3. Pasar los archivos

1. En la ventana FA-124, hacé clic derecho en la imagen de memoria, elegí **Import** y seleccioná un archivo `.G1M`. Repetilo con cada uno.
2. Abrí la imagen de memoria y arrastrá los archivos importados a la ventana Calculator.
3. Hacé clic en **Disconnect**.
4. En la calculadora, entrá a **PRGM**, elegí `CONNECT4` y apretá `EXE`.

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

El programa está bloqueado para que no se edite sin querer. La contraseña es `LOCK`.

## Créditos

El juego es de [jeb5](https://github.com/jeb5/Casio-Calculator-FX9860-Apps).
