# Meta Ads (Facebook e Instagram): cómo funciona hoy y qué hacer con poco presupuesto

Contenido:
1. Cómo decide Meta a quién mostrar
2. Estructura de cuenta
3. Fase de aprendizaje y presupuesto
4. Objetivos: cuál usar
5. Anuncios a WhatsApp
6. Formularios instantáneos
7. Medición
8. Creativos
9. Pruebas
10. Seguridad de la cuenta
11. TikTok y Google como complementos

## 1. Cómo decide Meta a quién mostrar (Andromeda)

- Desde 2025 el sistema de entrega de Meta (Andromeda) elige a quién mostrar cada anuncio leyendo **el creativo mismo**. Meta lo dijo así en marzo 2025: **la diversidad creativa reemplazó a la segmentación fina como palanca principal**.
- Cambios mínimos (otro fondo, otro color, otro texto encima) **no cuentan como creativo distinto**. Se necesitan **conceptos distintos**: otro ángulo, otra persona, otro formato, otro dolor.
- Para negocios chicos alcanzan **3 a 5 conceptos de verdad distintos** (Jon Loomer, Dentsu). Arriba del embudo conviene más variedad; abajo, menos conceptos y más variantes de rendimiento.
- Meta recomienda **público amplio** más ubicaciones Advantage+. Con presupuesto chico, segmentar demasiado encarece el CPM y no deja aprender.
- La cifra «+22 % ROAS con Advantage+» circula mucho, pero no se verificó en documentos de Meta. No la prometas.

## 2. Estructura de cuenta para presupuesto chico

- **Una campaña por objetivo y un conjunto de anuncios con 3 a 5 anuncios.** Repartir $3 diarios en tres conjuntos = tres conjuntos que no aprenden nada.
- **Presupuesto a nivel de campaña (Advantage+)** cuando hay más de un conjunto; si hay uno solo, da igual.
- **Público:** Ecuador entero, o las ciudades donde se atiende. Edad 25–60. Sin intereses al principio; como mucho uno o dos amplios («pequeñas empresas», «emprendimiento»). Excluir a los clientes actuales si se tiene la lista.
- **Retargeting aparte, con presupuesto chico fijo.** Públicos: visitas a la web en 30 días, quien interactuó con la página o IG en 90 días, quien escribió por WhatsApp o Messenger, y quien vio el 50 % de un video. Suele ser lo más rentable cuando la cuenta es chica.

## 3. Fase de aprendizaje y presupuesto

- **Regla:** Meta sale de la fase de aprendizaje con **~50 resultados por conjunto en 7 días**. Presupuesto diario mínimo para aprender = **(costo por resultado × 50) / 7**. Con un CPL de $3 serían ~$21 diarios.
- **Con $1–5 diarios** el conjunto queda en «aprendizaje limitado». No es una tragedia: si el costo por resultado está bajo el máximo calculado, se sigue (Social Media Examiner). Lo que no sirve es cambiarlo todos los días.
- **Cambios que reinician el aprendizaje:** subir o bajar mucho el presupuesto, cambiar el público, agregar o editar creativos, o cambiar el evento de optimización. **Subir el presupuesto 10–20 %** no lo reinicia.
- **Regla práctica:** tocar el conjunto como máximo 1 vez cada 3–4 días, salvo para pausar un desastre.
- **Con presupuesto que no alcanza para 50 eventos,** optimiza a un **evento más frecuente** que todavía se relacione con la venta (conversación iniciada, registro de prueba), no a «compra».

## 4. Objetivos: cuál usar

| Situación | Objetivo y evento | Por qué |
|---|---|---|
| Queremos registros en la prueba gratis | Clientes potenciales u optimización a «CompleteRegistration» por el servidor | Es la acción más cercana a la venta que se puede contar |
| El negocio vende hablando (precio, dudas) | Mensajes → WhatsApp | El ecuatoriano compra por WhatsApp (74 %) |
| Lanzamiento o marca nueva | Reconocimiento o ThruPlay con video | Barato por persona; alimenta el retargeting |
| Tráfico a la web | Casi nunca | Optimiza a clics baratos y no a gente que compra |

**Ojo con «Tráfico»:** en oct-2026 EducaQuix gastó por clics y no vendió. Usa Tráfico solo para llenar el público de retargeting.

## 5. Anuncios que llevan a WhatsApp

- Sin datos independientes. Los proveedores dan $1–3 por conversación en Latinoamérica y 50–70 % de respuesta del prospecto contra 20–30 % de un formulario web. Esos números son de marketing; mide los tuyos.
- **La conversación vale lo que valga la atención.** Respuesta en menos de 5 minutos, mensaje de bienvenida con 2 o 3 opciones y precio claro. El bot de ventas ayuda, pero un humano tiene que cerrar.
- Meta no entrega el número de quien escribió por un anuncio. Registra en el CRM o en el bot de qué anuncio vino (el mensaje precargado puede llevar un código, por ejemplo «Hola, vi el anuncio FAC-ENE»).
- Con la API de conversiones para mensajes se le puede avisar a Meta qué chats terminaron en venta, para que optimice hacia esos.

## 6. Formularios instantáneos (anuncios de clientes potenciales)

- Son los más baratos por lead y los de peor calidad. Para filtrar: **«Mayor intención»** (paso de revisión) y 1 o 2 preguntas que filtren, como «¿Ya tienes RUC?» o «¿Cuántas facturas emites al mes?».
- Llamar o escribir en menos de 5 minutos; después de 1 hora la probabilidad cae mucho (ver `dinero-y-roi.md`).

## 7. Medición: sin eso, se pierde plata a ciegas

- **API de conversiones (CAPI):** EducaQuix ya manda eventos desde el servidor (solo si el clic trae `fbclid`, porque la web no usa cookies). Meta cita ~17,8 % menos costo por resultado con CAPI (no verificado). Mantenlo y agrega el evento de **pago confirmado** (Purchase con valor), para que Meta aprenda de quién paga y no solo de quién se registra.
- **UTM en cada anuncio** (`utm_source=meta&utm_campaign=…&utm_content={{ad.id}}`) y preguntar al cerrar «¿cómo nos conociste?».
- La atribución por defecto de Meta (clic de 7 días y visualización de 1 día) infla. Cuenta las ventas reales en EducaQuix: la fuente de verdad son las licencias pagadas.

## 8. Creativos: lo que más mueve el resultado

- **Gancho en los primeros 3 segundos.** Movimiento o una frase fuerte al inicio, pensado para verse sin sonido, con subtítulos.
- **Video corto de 5 a 15 s, vertical 9:16** para Reels, Stories y Feed; **imagen 4:5** de control. Combinar imagen fija y video dio +17 % de conversión frente a solo imágenes (Madgicx citando a Meta, orientativo).
- **Un beneficio por anuncio.** Texto en pantalla de 6 a 8 palabras.
- **Estilo nativo:** una persona real (el dueño de un local, un contador) hablando a cámara rinde mejor que un diseño de agencia. El contenido generado por usuarios gana porque se mezcla con el feed.
- **Ángulos que sirven para EducaQuix**, cada uno es un concepto distinto:
  1. **Miedo o obligación:** «Desde 2026 el SRI recibe tus facturas al instante. ¿Tu sistema lo hace?»
  2. **Facilidad:** «Factura en 3 toques desde el celular» (el reel «3 toques» ya existe).
  3. **WhatsApp:** «Tu cliente recibe la factura por WhatsApp, no se pierde en el correo».
  4. **Precio:** «$30 al año. Menos que un almuerzo al mes». Ojo, Siigo tiene plan gratis: no pelees solo con precio.
  5. **Prueba social:** testimonio de un cliente real (con permiso).
  6. **Restaurante:** «Comandas, mesas y facturas en una sola pantalla».
  7. **Contador:** «Contador: tus clientes facturando ordenado y tú con todo en un panel».
- **Fatiga:** cuando la frecuencia pasa de ~3–4 en 7 días y el CTR cae, entra un concepto nuevo. No se editan los que funcionan, porque eso reinicia el aprendizaje.

## 9. Pruebas sin quemar plata

- **Una hipótesis por prueba** («el ángulo WhatsApp tiene un CPL más bajo que el de precio»), escrita antes de lanzar.
- Dentro del mismo conjunto, Meta reparte solo hacia el ganador. Con poco presupuesto eso basta: no hagan falta pruebas A/B formales.
- **No juzgar con pocos datos.** Un anuncio con 3 resultados y otro con 0 no prueba que el primero sea mejor. Mínimo de gasto antes de cortar: 2× el costo máximo por resultado.
- Guarda lo aprendido en `historial-educaquix.md`.

## 10. Seguridad de la cuenta (que no la cierren)

- **Las cuentas nuevas son frágiles.** Empezar con poco, pagos que pasen sin fallar y subir de a poco. Los saltos bruscos de gasto y los inicios de sesión desde dispositivos nuevos disparan revisiones.
- **Evitar rechazos repetidos.** 3 o 4 anuncios rechazados al inicio pueden restringir la cuenta. Nada de promesas de dinero, antes/después, «el SRI te va a multar» dicho como amenaza, ni datos personales («¿Tienes deudas con el SRI?» apunta a una característica personal y lo rechazan). Habla de «tu negocio», no de «tú».
- **Pagos:** son la causa número 1 de restricción (34 % en una encuesta). Tarjeta con saldo y sin rechazos.
- **Si restringen:** apelar desde «Calidad de la cuenta». **Nunca** crear otra cuenta o portafolio para esquivar el bloqueo: es evasión de sistemas y cierran todo.
- Verificación del negocio aprobada y la app «Marketing Educaquix» en modo publicado (pendiente en oct-2026) para crear anuncios por API.

## 11. TikTok y Google como complementos

- **TikTok Ads:** mínimo **$50 diarios por campaña** y **$20 diarios por grupo** (ayuda oficial de TikTok). Para conversiones web recomienda $20–30 diarios por grupo. **Con un presupuesto mensual chico no da.** Usa TikTok orgánico (videos cortos del dueño o del contador) y pauta solo cuando haya presupuesto. El CPM se compara con el de Meta según la fuente.
- **Google Ads (búsqueda):** capta a la gente que **ya está buscando** («facturación electrónica Ecuador», «programa para facturar SRI», «sistema de facturación para restaurante»). Es la intención más alta. El CPC de software suele ser caro y no hay datos de Ecuador: revisa el Planificador de palabras clave antes. Excluye «gratis», «SRI en línea», «descargar» y «curso» como palabras negativas. Si la página de destino convierte al 1 %, un clic de $1 equivale a un costo por cliente de $100.
- **Google Business Profile** y SEO local son gratis y captan esa misma intención (ver `marca-y-posicionamiento.md`).
