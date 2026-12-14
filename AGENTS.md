# Mandato de implementación — PokéCharm

**ACTUALIZACIÓN OBLIGATORIA (14 dic): leer [PRODUCT_V2](docs/PRODUCT_V2.md) primero.** El propietario rechazó la experiencia de cuidados y emojis. El nuevo prototipo funcional está en `simulator/adventure.html`. Este mandato V2 prevalece sobre las referencias anteriores a cuidados. Integrar sin perder cambios locales ni detener desarrollo nativo.
Un agente ejecutor (Codex en Don Server), un repositorio, entregas verificables. No tocar Rune-Boy, NEXUS Studio ni servicios ajenos. No dedicar jornadas a documentos o reescribir motores.

## Orden obligatorio
1. Ejecutar tests de servidor y revisar simulador. Preparar upstream fijado mediante scripts/bootstrap_pet.sh; ejecutar sus pruebas headless, luego simulador LVGL real. Registrar SHA, logs y resultado.
2. Compilar upstream para Waveshare ESP32-S3-Touch-AMOLED-2.06 con ESP-IDF 5.5.4 o versión compatible verificada. Conservar el árbol upstream en una rama de integración o aplicar parches versionados reproducibles, no depender de cambios ignorados en vendor.
3. Reutilizar controladores, minijuegos útiles, reloj, persistencia A/B y gestión de energía existentes; sustituir el ciclo de cuidados por expediciones, decisiones y descubrimientos. Añadir pantalla Regalos y sincronización voluntaria/intervalo moderado, fuera del hilo LVGL; aprovechar WiFi existente, agregar STA + TLS con certificado verificado (no desactivar TLS). Confirmar memoria interna y tamaño de partición. El firmware actual es scan-only según upstream: revisar configuración y conflictos radio.
4. Implementar contrato docs/protocol.md. Persistir regalo y su ID atómicamente antes de ACK; reintentos no duplican premios. Mensajes y criaturas son datos, nunca ejecutar código recibido. Al comienzo mostrar criatura externa como ficha coleccionable si el render de mascota no permite cargarla aún. Mantener offline todo el juego.
5. Probar Muse SDK por separado con web flasher oficial y SDK token del propietario; verificar modelo, región/cuenta, emparejamiento y recursos. Integrar solo si no compromete MVP. No asumir que WASM permite red, persistencia o firmware compartido.
6. Instalar servicio local en Don Server solo tras verificar puertos y permisos. Exponer solo /v1/device/* mediante HTTPS autenticado y limitado; admin privado por loopback/Tailscale. Crear secretos localmente, jamás Git. No modificar servicios existentes sin autorización. OTA firmware queda posterior a pruebas de recuperación.
7. Publicar build reproducible, binarios con SHA256, instrucciones backup/flash/rollback y evidencia de tests. La validación física requiere al propietario conectar el reloj e informar puerto. No declarar aprobada batería, pantalla, micrófono ni TLS remoto sin pruebas reales.

## Aceptación
- Arranque y aventura sin WiFi; reinicio conserva progreso.
- Mensaje remoto aparece una vez y se conserva sin internet; regalo recibido tras desconexión; ACK reintentable.
- Credencial inválida denegada; admin no accesible desde el canal público.
- Sin bloqueo UI durante red; pantalla física legible.
- Tres criaturas iniciales, al menos un minijuego, hora correcta.
- Fecha objetivo congelar 21 dic; 22–24 contingencia. Si Muse falla, release local+regalos antes que integración completa.
- Publicar resultados y bloqueos reales en README o PR; avanzar sin solicitar decisiones estéticas menores.
