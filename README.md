# PokéCharm
Mascota virtual para Waveshare ESP32-S3-Touch-AMOLED-2.06 (410×502). Proyecto independiente de Rune-Boy.

## Estado
Base inicial: servidor de regalos, simulador web independiente, preparación reproducible del motor nativo. **No es todavía firmware flasheable de PokéCharm.** Muse y pruebas físicas pendientes.
Objetivo: congelar una versión física estable el 21 de diciembre de 2026.

## Probar servidor y simulador en Ubuntu
Requiere Python 3.10+; no necesita paquetes externos.
```sh
python3 -m unittest discover -s tests -v
umask 077
export POKE_ADMIN_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
export POKE_DEVICE_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
python3 -m server.app
```
Abrir http://127.0.0.1:8765/demo desde el mismo equipo. El simulador guarda la partida en el navegador. Para regalos, introducir el token del dispositivo (no el admin) al sincronizar. En otra terminal con el mismo token admin:
```sh
python3 -m server.send --message "¡Feliz Navidad, hermano!"
python3 -m server.send --creature Voltrix --element eléctrico --message "Un compañero para tus aventuras"
```
Mantener tokens estables y privados para una instalación real. El servidor escucha únicamente loopback. Para acceder desde otro equipo usar túnel privado o proxy HTTPS autorizado; no exponer Ovis, tokens ni SQLite.

## Motor nativo
```sh
bash scripts/bootstrap_pet.sh
make -C vendor/ESP32Watch-Pet/tests test
```
El motor upstream dispone de simulador LVGL y compilación IDF 5.5.4. Ver AGENTS.md para integrar sin alterar innecesariamente su render y persistencia. No flashear sin respaldo y confirmación del dispositivo.

## Licencias
ESP32Watch-Pet: MIT (conservar licencia upstream). Muse Gadget SDK: Apache-2.0 y avisos de terceros. Recursos propios: criaturas originales, no distribuir sprites Pokémon sin autorización. Este repo es público; no incluir datos personales ni secretos.
