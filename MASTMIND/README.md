# Mastermind

El Mastermind para la **Casio fx-9750GII**. La calculadora elige un código secreto de 4 cifras y tenés 10 intentos para adivinarlo.

| Partida | Victoria | Final |
|---|---|---|
| ![Partida en curso, con cuatro intentos](screenshots/game.png) | ![Código adivinado en el sexto intento](screenshots/win.png) | ![Fin de la partida, con el código a la vista](screenshots/over.png) |

Las capturas están recreadas en la PC ejecutando el programa en una simulación. En la calculadora, la tipografía puede variar un poco. Todavía no lo probé en la calculadora real.

## Cómo se juega

El código usa cifras del 1 al 6, y se pueden repetir. Después de cada intento aparecen dos pistas:

- **B**: cuántas cifras están bien y en su lugar.
- **R**: cuántas cifras están en el código, pero en otro lugar.

Por ejemplo, si el código es `1 1 2 6` y probás `1 6 2 6`, la respuesta es `3B 0R`. El `6` de más no suma, porque en el código hay uno solo.

## Controles

| Tecla | Acción |
|---|---|
| `1` a `6` | Escribir una cifra |
| `DEL` | Borrar la última cifra |
| `EXE` | Probar el código, cuando están las 4 cifras. Al terminar, empezar otra partida |
| `EXIT` | Salir. Durante la partida confirmás con `EXE` y cancelás con cualquier otra tecla |

## Archivos

Solo hay que pasar [`MASTMIND.G1M`](MASTMIND.G1M). Ocupa cerca de 1 KB y no usa imágenes.

**Antes de instalarlo:** al jugar se borran `List 24`, `List 25` y `List 26`, y cambian varias variables de la `A` a la `Y`. No toca la `L`, donde el 2048 guarda el récord.

## Instalación

Necesitás una PC con Windows y un cable USB que transmita datos (algunos solo cargan).

### 1. Preparar la PC

1. Bajá [FA-124, el programa de Casio](https://edu.casio.com/forteachers/er/software), para pasar archivos a la calculadora.
2. Instalalo **antes** de conectar la calculadora y aceptá el controlador USB si te lo pide.
3. Descargá el archivo `MASTMIND.G1M` de esta carpeta.

### 2. Conectar la calculadora

1. Conectá el cable a la PC y después a la calculadora. Usá un puerto de la PC, no un hub.
2. Si aparece un menú en la calculadora, apretá `F1` (Data Transfer). Si no aparece, entrá a **LINK** y apretá `F2` (RECV).
3. Esperá a que diga "Receiving...".
4. En FA-124, abrí **Tool > Model Type** y elegí **fx-9860G Series/fx-9750GII/fx-7400GII**.
5. Hacé clic en el botón **Connect** de la ventana Calculator.

### 3. Pasar el archivo

1. En la ventana FA-124, hacé clic derecho en la imagen de memoria, elegí **Import** y seleccioná `MASTMIND.G1M`.
2. Abrí la imagen de memoria y arrastrá el programa a la ventana Calculator.
3. Hacé clic en **Disconnect**.
4. En la calculadora, entrá a **PRGM**, elegí `MASTMIND` y apretá `EXE`.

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

El código está en [`MASTMIND.txt`](MASTMIND.txt). Para volver a generar el `.G1M` necesitás Python 3. Desde la carpeta principal del repositorio:

```sh
python tools/g1m.py MASTMIND/MASTMIND.txt
```
