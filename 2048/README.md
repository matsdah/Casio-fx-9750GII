# 2048

El clásico 2048 para la **Casio fx-9750GII**. Juntá fichas iguales para sumarlas hasta llegar a 2048. El juego sigue después de ganar, hasta que no queden movimientos.

| Partida | Victoria | Final |
|---|---|---|
| ![Partida en curso](screenshots/game.png) | ![Mensaje de victoria al llegar a 2048](screenshots/win.png) | ![Fin de la partida, sin movimientos](screenshots/over.png) |

Las capturas están recreadas en la PC ejecutando el programa en una simulación. En la calculadora, la tipografía puede variar un poco. El juego todavía no se probó en una calculadora real.

## Controles

| Tecla | Acción |
|---|---|
| `▲` `▼` `◄` `►` | Mover todas las fichas en esa dirección |
| `EXIT` | Salir. Confirmás con `EXE` y cancelás con cualquier otra tecla |
| `EXE` | Empezar otra partida al terminar |

Cada jugada tarda un poco, porque la calculadora es lenta. Las teclas que aprietes mientras mueve las fichas no cuentan.

## Archivos

Solo hay que pasar [`2048.G1M`](2048.G1M). Ocupa cerca de 1 KB y no usa imágenes.

**Antes de instalarlo:** al jugar se borran `List 25` y `List 26`, y cambian casi todas las variables de la `A` a la `Y`. El récord se guarda en la variable `L`, así que se pierde si la usás para otra cosa.

## Instalación

Necesitás una PC con Windows y un cable USB que transmita datos (algunos solo cargan).

### 1. Preparar la PC

1. Bajá [FA-124, el programa de Casio](https://edu.casio.com/forteachers/er/software), para pasar archivos a la calculadora.
2. Instalalo **antes** de conectar la calculadora y aceptá el controlador USB si te lo pide.
3. Descargá el archivo `2048.G1M` de esta carpeta.

### 2. Conectar la calculadora

1. Conectá el cable a la PC y después a la calculadora. Usá un puerto de la PC, no un hub.
2. Si aparece un menú en la calculadora, apretá `F1` (Data Transfer). Si no aparece, entrá a **LINK** y apretá `F2` (RECV).
3. Esperá a que diga "Receiving...".
4. En FA-124, abrí **Tool > Model Type** y elegí **fx-9860G Series/fx-9750GII/fx-7400GII**.
5. Hacé clic en el botón **Connect** de la ventana Calculator.

### 3. Pasar el archivo

1. En la ventana FA-124, hacé clic derecho en la imagen de memoria, elegí **Import** y seleccioná `2048.G1M`.
2. Abrí la imagen de memoria y arrastrá el programa a la ventana Calculator.
3. Hacé clic en **Disconnect**.
4. En la calculadora, entrá a **PRGM**, elegí `2048` y apretá `EXE`.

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

El código está en [`2048.txt`](2048.txt). Para volver a generar el `.G1M` necesitás Python 3. Desde la carpeta principal del repositorio:

```sh
python tools/g1m.py 2048/2048.txt
```
