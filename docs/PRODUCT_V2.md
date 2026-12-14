# PRODUCT V2 — compañero de aventuras
Estado: mandato de producto vigente, 14 dic 2026. Sustituye las prioridades de cuidados de AGENTS.md; conserva seguridad, persistencia, pruebas y fecha de entrega.
El propietario rechazó explícitamente el simulador de emojis y barras de hambre, felicidad y energía. No usarlo como referencia visual ni presentarlo como producto. No necesita comer, dormir ni limpiar mascotas.

## Norte
Una criatura original que acompaña a su dueño en el mundo real. Reloj vivo, pequeñas aventuras de 10–45 segundos, colección y comunicación entre hermanos. No recrear Rune-Boy a escala reducida: sin diálogos largos, sistemas RPG complejos ni dependencia de arte masivo.
- Inicio: criatura de cuerpo entero, fondo vivo, hora, batería real en hardware, gesto/tap con reacción. No menú de seis botones.
- Criaturas iniciales: Brasa (dragón de brasas), Nimbo (ave de tormenta), Brote (guardián vegetal). Identidades distintas, silueta reconocible, ojos expresivos, paleta y proporciones bloqueadas.
- Animaciones mínimas por criatura: idle/respiración, saludo, acción/poder, victoria/reacción. No emoji, no simple rebote de imagen como aceptación. En prototipo usar SVG por capas, en dispositivo exportar sprites o render nativo; mantener mismos maestros. No prometer que el navegador es firmware.
- Explorar: descubrir evento, elegir acción, recibir resultado visible y premio persistente. Un encuentro sencillo por turno, resolución determinista o con azar inyectable. Progresión por descubrimientos, no por pulsar comer. Sin penalización por ausentarse.
- Colección: descubrir y seleccionar compañero; fichas con nombre, elemento, habilidad; no duplicar por ACK. Regalos de hermano: saludos, criatura, evento y luego audio/arte; el protocolo v1 solo soporta mensaje/metadatos. Mostrar lo que soporta realmente.
- Utilidades: reloj, temporizador, cronómetro; después pasos reales y alertas; Muse voz en prueba separada. No indicadores falsos de conectividad, sensores o IA.
- Flujo: inicio > aventura > encuentro > resolución > colección/recompensa > inicio. Regalos y herramientas accesibles con una pulsación desde inicio; gestos opcionales, no única navegación.

## Criterios de aceptación del próximo build
1. 410×502, controles táctiles >=44 px cuando sea posible, contraste, texto corto. Captura real del simulador LVGL y prueba física separadas.
2. Una partida completa, con decisión y consecuencia, en menos de 60 s. Recarga conserva compañero, progreso y regalos. Sin dependencia de red.
3. Tres criaturas distinguibles con mínimo cuatro estados visuales; probar continuidad de silueta y animación. Mostrar acción y reacción, no solo barras.
4. Recibir saludo y ficha de criatura desde servidor autenticado; persistir antes de ACK. No permitir ejecución de contenido remoto.
5. Un simulador revisable por propietario y compilación nativa prioritaria. El archivo simulator/adventure.html es referencia funcional web, no motor final. Integrar sin sobrescribir trabajo local no publicado. Mantener /demo anterior solo como prueba de conectividad si hace falta.
6. No bloquear entrega por Muse, audio, OTA, arte procedural avanzado o pasos. Validar Muse en paralelo limitado: modelo, compilación, memoria, API y permisos. Reutilizar controladores, gestión de energía y persistencia de Don/upstream; aplicar Visual Lock y aceptación física aprendidas en Rune-Boy.

## Ejecución
Codex integra en el Don Server y publica cambios y builds. No crear nuevos agentes ni duplicar motores. Revisar cambios locales antes de cherry-pick/merge. Priorizar un flujo completo visible hoy, luego portarlo al hardware. El propietario no debe dirigir cada microtarea.
