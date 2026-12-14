# Protocolo de regalos v1
Un dispositivo, dos secretos distintos. HTTPS obligatorio fuera de loopback.
Authorization: Bearer <token>. Admin y dispositivo separados.
- POST /v1/admin/gifts : {"id":"UUID", "kind":"message", "message":"texto"}
- POST /v1/admin/gifts : {"id":"UUID","kind":"creature","message":"texto","creature":{"name":"Voltrix","element":"eléctrico"}}
- GET /v1/device/inbox : {"version":1,"gifts":[...]} (hasta 20 no confirmados, por antigüedad).
- POST /v1/device/ack : {"id":"UUID"} (repetir es seguro).
- GET /health : estado sin datos privados.
Límites: JSON hasta 8 KiB; mensaje 500 caracteres; nombre y elemento hasta 40. IDs UUID canónicos. Un ID no puede reutilizarse con otro contenido: 409.
El dispositivo valida esquema, almacena contenido e ID en una operación duradera y solo entonces confirma. ACK significa almacenado, no leído. Al reiniciar, no otorgar de nuevo si el ID existe. Guardar mensajes descargados localmente. Sin red, cuidados y reloj siguen disponibles.
v1 acepta metadatos de criaturas, no imágenes remotas ni firmware. v2 podrá agregar paquetes con manifiesto, hashes, tamaño máximo, formato de sprite y activación transaccional. No permitir URL arbitraria ni comandos en payload. El agente genera contenido, revisa y usa CLI admin; no necesita acceso al reloj.
