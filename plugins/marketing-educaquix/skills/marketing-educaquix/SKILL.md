---
name: marketing-educaquix
description: Playbook de marketing y publicidad pagada para EducaQuix (facturación electrónica SRI, POS y webs para negocios en Ecuador) y otros negocios ecuatorianos del usuario. Úsala SIEMPRE que se hable de anuncios en Facebook, Instagram, Meta Ads, TikTok o Google Ads; de captar clientes, vender más, campañas, presupuesto publicitario, costo por cliente, ROAS/ROI, fechas especiales o temporadas (Black Friday, CyberDay, Día de la Madre, Navidad, declaraciones del SRI), posicionamiento, marca, contenido para redes, referidos o alianzas con contadores; aunque el usuario no diga «marketing» (p. ej. «quiero sacar una campaña», «¿cuánto le meto al anuncio?», «no me llegan clientes», «arma la publicidad de diciembre», «¿vale la pena pautar?»).
---

# Marketing y publicidad para EducaQuix (Ecuador)

El objetivo del usuario es claro: **hacer publicidad sin perder ni un centavo**. Eso no significa que cada anuncio gane desde el día 1. Significa:
1. Saber antes de gastar cuánto se puede pagar como máximo por un cliente.
2. Probar con poco dinero y reglas de corte fijadas de antemano.
3. Escalar solo lo que ya demostró que deja plata.

Todo lo de esta skill está pensado para un negocio chico, con poco presupuesto, en Ecuador.

## Reglas del usuario (no negociables)

- **Todo se crea en PAUSA.** Solo se activa cuando el usuario dice «dale». Activar, subir el presupuesto o reactivar gasta su dinero, así que siempre se pregunta antes.
- **Presupuesto:** el mensual y los topes diarios que el usuario acordó (están en la memoria local o en el panel de anuncios; si no hay dato, preguntar). Para subirlo hay que proponerlo con números (ver `scripts/calc_campana.py`).
- **Nada de trucos, vacíos ni «bugs» de Meta.** No se crean cuentas paralelas para esquivar restricciones. Eso es «evasión de sistemas» y Meta cierra el portafolio entero.
- **Claude no hace diseños.** Se escribe la ficha creativa (gancho, guion, texto, formato) y el usuario se la pasa a su diseñador o a su equipo.
- **Diseño sobrio** y crédito «Designed by EducaQuix.com» en las webs de los clientes.
- **Ahorro de tokens:** se trabaja secuencial, sin enjambres de subagentes. Si algo amerita varios agentes, se avisa el costo y se pregunta.
- **Nunca se muestran ni se copian tokens o claves.** Viven fuera de este repo, en la carpeta de secretos del servidor.

## Antes de tocar nada: contexto vivo

Las notas viejas pueden estar desactualizadas. Antes de proponer, revisa:
1. La memoria local de publicidad en Meta, si existe: cuenta de anuncios, página, Instagram, pixel, campañas en pausa e historial de gasto.
2. Los precios vigentes en el panel de Planes o en la base. La web carga los planes por API, así que no los saques de memoria. El último dato conocido (20-oct-2026) es Esencial $30/año, Negocio $50 y Empresa $70, más «A tu medida», todo con IVA 15 %.
3. Qué embudo existe hoy: prueba gratis en `educaquix.com/prueba-gratis` (5 facturas, todos los módulos), bot de ventas por WhatsApp y eventos del servidor hacia Meta (solo si el clic trae `fbclid`).

## Flujo para cualquier campaña

Sigue estos pasos en orden, porque cada uno depende del anterior. Si el usuario pide saltar directo a «arma el anuncio», hazlo, pero con los pasos 1 y 2 hechos en una línea.

**1. Números primero.** Corre la calculadora con el precio real, la conversión de prueba a pago y la vida esperada del cliente:
```bash
python3 ~/.claude/skills/marketing-educaquix/scripts/calc_campana.py plan --precio 30 --meses-vida 24 --conv-prueba 0.15
```
Te da el **costo máximo por cliente**, el **costo máximo por registro de prueba** y por conversación de WhatsApp, y el **presupuesto mínimo** para que Meta aprenda. Si el presupuesto del usuario no alcanza para aprender, dilo claro y propone otra forma (ver el paso 3).

**2. Un solo objetivo medible.** Elige la acción que más cerca está de la venta y que se puede contar:
- registro en la prueba gratis (evento por el servidor);
- conversación de WhatsApp atendida rápido;
- en el último caso, lead del formulario instantáneo con preguntas que filtren.

Con poco presupuesto, una campaña y un conjunto. No abras cinco.

**3. Elige la táctica según el presupuesto.** Lee `references/meta-ads-playbook.md`:
- **< $10 al día:** la fase de aprendizaje no se completa, y es normal. Optimiza a un evento más arriba del embudo (conversaciones o registros), público amplio de Ecuador, 3 a 5 creativos de verdad distintos, y juzga por el costo por venta real, no por la etiqueta «aprendizaje limitado».
- **Retargeting** (visitas web, interacción con IG/FB y quienes escribieron) casi siempre es lo más rentable con presupuesto chico.

**4. Creativos.** Escribe la ficha para el diseñador:
- 3 a 5 conceptos de verdad distintos (no la misma foto con otro color);
- gancho en los primeros 3 segundos;
- video vertical 9:16 de 5 a 15 s con subtítulos, más una imagen 4:5 de control;
- textos cortos en lenguaje del dueño de negocio ecuatoriano.

Para cualquier video (guion, ficha para el diseñador o revisión de un video terminado) usa **`references/videos-publicidad.md`**. Ahí están las medidas, las zonas seguras de Reels, la estructura por segundos, los ganchos, la música permitida, lo prohibido, la plantilla de ficha, 5 guiones listos y la lista para revisar antes de subir. Más contexto en `references/meta-ads-playbook.md` § Creativos y en `references/marca-y-posicionamiento.md` § Mensajes.

**5. Reglas de corte antes de encender.** Escríbelas en la propuesta para que nadie decida con el estómago. Por defecto:
- **Cortar** un anuncio si gastó 2× el costo máximo por resultado sin un resultado.
- **Cortar** la campaña si gastó el costo máximo por cliente × 1,5 sin una venta y los registros salen por encima del máximo.
- **Escalar** +20 % cada 3–4 días solo si el costo por resultado de 7 días está bajo el máximo. Los saltos grandes reinician el aprendizaje.

**6. Atención de los leads.** El dinero se pierde más en la atención que en el anuncio:
- responder en menos de 5 minutos (ver la evidencia en `references/dinero-y-roi.md`);
- tener mensajes listos en WhatsApp;
- registrar de qué anuncio vino cada cliente: UTM, ID del anuncio, o preguntar «¿cómo nos conociste?».

**7. Revisión semanal.** Corre:
```bash
calc_campana.py evaluar --gasto X --resultados N --pruebas P --ventas V --precio 30 --meses-vida 24
```
Reporta en lenguaje simple qué seguir, qué pausar y qué subir, y anótalo con fecha en la memoria local de publicidad y en `references/historial-educaquix.md`.

## Calendario: aprovechar fechas

Lee `references/calendario-ecuador.md`.

Para EducaQuix las fechas que más venden no son las de regalo, sino las de **obligación y arranque**:
- enero (año nuevo, empezar a facturar en orden);
- marzo a mayo (declaraciones de renta, RIMPE en mayo);
- los cambios de reglas del SRI, como la transmisión en tiempo real desde 2026 y el registro de proveedores;
- la apertura de negocios;
- y la pelea de precio del Black Friday y el CyberDay.

**Para los negocios de los clientes** (restaurantes, tiendas, Ingco): Día de la Madre, Navidad, CyberDay y regreso a clases.

Planifica cada fecha con 3 a 4 semanas de anticipación: calentar con contenido, retargeting en la semana fuerte y cierre.

## Marca y posicionamiento

Lee `references/marca-y-posicionamiento.md`. En resumen:
- Ser **fácil de recordar** cuando surge la necesidad, por ejemplo «me pidieron factura», «el SRI me notificó» o «abrí mi negocio».
- Ser **fácil de encontrar**: Google, Google Business Profile, WhatsApp y recomendación del contador.
- Repetir siempre los mismos activos de marca: logo, colores y la mascota Quixi.
- El canal más barato y más fuerte en este rubro es el **contador**. Siigo Contífico ya tiene un programa de referidos con contadores en Ecuador, así que hay que competir ahí.

## Cómo invierten las grandes y qué rendimiento esperar

Lee `references/dinero-y-roi.md`:
- **Presupuesto:** 7,7 % de los ingresos va a marketing, y de eso 30,6 % a medios pagados (Gartner 2025).
- **Reparto:** 60/40 marca/activación en consumo masivo y 46/54 en B2B (Binet y Field).
- **El 95/5:** solo 5 % de los compradores B2B está comprando ahora.
- **ROAS mediano en Meta:** ~1,9–2,2× en e-commerce y ~1× en software.

Usa estos datos para poner expectativas realistas: en software, el primer pago casi nunca paga el anuncio; lo paga la renovación. Por eso se calcula con el valor de vida del cliente, no con el primer cobro.

## Formato de entrega al usuario

Habla en español informal y directo (él dice «bro»), con números y pasos.

Para una propuesta de campaña, incluye:
1. objetivo y evento;
2. presupuesto diario y total, más el IVA 15 % que se cobra sobre la pauta;
3. máximos por resultado y por cliente, con la cuenta de dónde salen;
4. público;
5. la ficha creativa para el diseñador;
6. reglas de corte y de escala;
7. qué se mide y cuándo se revisa;
8. «queda en pausa, dime "dale" para activar».

Cuando cites cifras del mercado, di de qué fuente y año son. Muchas vienen de blogs de agencias y son orientativas.

## Archivos de referencia

- `references/mercado-ecuador.md`: cifras de Ecuador (redes, alcance publicitario, comercio electrónico, pagos, WhatsApp, pauta digital), la competencia en facturación y las reglas del SRI que mueven la demanda.
- `references/meta-ads-playbook.md`: cómo funciona Meta hoy (Andromeda, Advantage+), estructura con poco presupuesto, fase de aprendizaje, anuncios a WhatsApp, formularios, API de conversiones, creativos, pruebas, seguridad de la cuenta, y TikTok y Google como complementos.
- `references/videos-publicidad.md`: cómo tienen que ser los videos de los anuncios (medidas, zonas seguras, guion de 15, 30 y 6 s, ganchos, música con licencia, prohibiciones, ficha para el diseñador, guiones de EducaQuix, lista para revisar y métricas del video).
- `references/dinero-y-roi.md`: punto de equilibrio, valor de vida contra costo por cliente, recuperación, conversión de prueba a pago, reglas de corte y escala, cómo reparten el presupuesto las grandes, referidos y velocidad de respuesta.
- `references/calendario-ecuador.md`: feriados 2027, fechas comerciales, calendario escolar y tributario, con el ángulo de EducaQuix para cada uno.
- `references/marca-y-posicionamiento.md`: disponibilidad mental, momentos de necesidad, activos de marca, contenido orgánico, SEO local, contadores, referidos y testimonios.
- `references/historial-educaquix.md`: lo que ya se probó y lo que enseñó. Leerlo antes de repetir algo.
- `scripts/calc_campana.py`: calculadora con los modos `plan` (máximos antes de gastar) y `evaluar` (decisión con resultados reales).
