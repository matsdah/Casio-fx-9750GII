# Backgrounds

Siete fondos de pantalla completa para la **Casio fx-9750GII**.

| | | |
|---|---|---|
| ![Clawd, la mascota de Claude](screenshots/clawd.png) | ![Montañas nevadas de noche](screenshots/mountains.png) | ![Ciudad con ventanas iluminadas](screenshots/city.png) |
| ![Atardecer a rayas](screenshots/sunset.png) | ![Planeta con anillos](screenshots/planet.png) | ![Olas de estilo japonés](screenshots/waves.png) |
| ![Cubos en 3D](screenshots/cubes.png) | | |

Las capturas están hechas en la PC a partir de los archivos `PICT`. El programa todavía no se probó en una calculadora real.

## Controles

| Tecla | Acción |
|---|---|
| `◄` `►` | Cambiar de fondo |
| `EXIT` | Salir |

## Archivos

Hay que pasar los ocho: [`BACKGRND.G1M`](BACKGRND.G1M), que es el programa, y las imágenes de `PICT10.G1M` a `PICT16.G1M`. Ocupan unos 15 KB.

**Antes de instalarlo:** se reemplaza lo que tengas guardado en las imágenes 10 a 16. Al usarlo, también cambian las variables `B` y `K`.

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
4. En la calculadora, entrá a **PRGM**, elegí `BACKGRND` y apretá `EXE`.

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

## Modificar los fondos

El programa está en [`BACKGRND.txt`](BACKGRND.txt) y los dibujos en [`build.py`](build.py). Para volver a generar los archivos `.G1M` necesitás Python 3. Desde la carpeta principal del repositorio:

```sh
python BACKGRND/build.py
```

## Créditos

Clawd es la mascota de Claude Code, de [Anthropic](https://www.anthropic.com).
