# Dinero: cuánto se puede pagar, qué rendimiento esperar y cómo invierten las grandes

## La cuenta que va antes de cualquier anuncio

**Para software por suscripción** (EducaQuix):
- **Valor de vida del cliente (LTV)** = precio por año × años que se queda × margen bruto. Con $30 al año, 2 años y ~85 % de margen (servidor, SRI, soporte): $30 × 2 × 0,85 ≈ **$51**.
- **Costo máximo por cliente (CAC máx.)** = LTV / 3. El estándar sano es LTV:CAC ≥ 3:1. En la práctica la mediana anda en 2–3:1, y en pymes 2,5:1.
- **Recuperación del CAC (payback):** cuántos meses de cobro tarda en devolver lo que costó conseguir al cliente. En SaaS para pymes, 8–15 meses es lo normal. Con cobro anual por adelantado, el primer pago ya devuelve una parte grande.
- **Costo máximo por registro de prueba** = CAC máx. × conversión de prueba a pago.
- **Costo máximo por conversación** = CAC máx. × % de conversaciones que terminan en venta.

**Para un negocio que vende productos** (e-commerce, restaurante, Ingco):
- **ROAS de equilibrio = 1 / margen bruto.** Con margen de 40 %, equilibrio = 2,5×. Por debajo de eso, cada venta del anuncio pierde plata. Ojo: el margen bruto no incluye envío, devoluciones ni comisiones, así que el equilibrio real está un poco más arriba.
- **Un buen ROAS es cualquiera que pase el equilibrio**, no el promedio del rubro.

La calculadora `scripts/calc_campana.py` hace estas cuentas.

## Qué rendimiento esperar (referencias, no metas)

- **Mediana de ROAS en Meta:** 2,19× entre rubros (Varos, abr-2025); 1,86× en e-commerce (Triple Whale 2025, ~35.000 marcas); 1,93× en e-commerce (Eightx 2026). Google en búsqueda, ~3,68×, porque capta intención.
- **Por rubro en Meta:** ropa 2,26×, belleza 1,53×, muebles 4,67×, hoteles 4,83×, **software 1,04×** (Billo, 1.er semestre de 2026). **Con software, el primer cobro casi nunca paga el anuncio: lo pagan las renovaciones.** Por eso se mide con LTV y no con el ROAS del primer pago.
- **Prueba gratis a pago (B2B SaaS):**
  - sin tarjeta: **~18 %** (First Page Sage, 2022–2025; mediana 18,5 %; los mejores 35–45 %);
  - con tarjeta: ~49 %;
  - freemium: 2,6–3,7 %;
  - mediana de todos los productos: 8 % (ChartMogul).
- **Si no hay dato propio,** asume 10–15 % para la prueba de EducaQuix y corrígelo con datos reales en cuanto haya 20 o más pruebas.
- **Abandono (churn) en pymes:** 11–25 % anual según la fuente. Un 2 % mensual ≈ 22 % anual.

## Reglas para no perder plata (por defecto)

1. **Nunca encender sin el máximo calculado** por resultado y por cliente.
2. **Corte por anuncio:** gastó 2× el máximo por resultado y tiene 0 resultados → pausar.
3. **Corte por campaña:** gastó 1,5× el CAC máx. sin ninguna venta y el costo por resultado está sobre el máximo → pausar y repensar el creativo o la oferta, no el público.
4. **Escalar:** solo con el costo por resultado de 7 días bajo el máximo **y** ventas reales. +20 % cada 3–4 días.
5. **Juzgar por ventas reales** (licencias pagadas), no por los clics ni por las «conversiones» que reporta Meta.
6. **Presupuesto de prueba = plata que se acepta perder para aprender**, definido de antemano: por ejemplo, 1 semana a $5 diarios = $35 + IVA. Si no hay registros en esa semana, se corta (propuesta del 26-oct).
7. **El IVA 15 % sobre la pauta** entra en el costo.

## Velocidad de respuesta (donde más plata se pierde)

- Contactar a un lead en **5 minutos** en vez de 30 multiplica por **21** las probabilidades de calificarlo (Lead Response Management Study de InsideSales con James Oldroyd, 2007; 15.000 leads, 6 empresas).
- Contactar en **menos de 1 hora** frente a esperar 1 hora más da ~7× más conversaciones con quien decide, y ~60× más frente a esperar 24 h (Harvard Business Review, 2011).
- **Traducción:** un anuncio que trae conversaciones que nadie contesta rápido es plata botada. Antes de subir el presupuesto, confirma quién atiende y en qué horario.

## Referidos

- Un cliente referido vale **16–25 % más** en su vida y se va ~18 % menos (Wharton: Schmitt, Skiera y Van den Bulte, 2011; Journal of Marketing Research 2018). El estudio es de un banco alemán; en B2B y pymes es una suposición razonable, no un dato.
- En Ecuador, el **42 %** pide recomendación antes de comprar en línea (PCMI 2025).
- EducaQuix ya tiene un programa de recomendaciones con recompensas manuales. Promocionarlo con los clientes actuales es la «pauta» más barata.

## Cómo reparten el presupuesto las grandes

- **Gartner, CMO Spend Survey 2025** (402 directores de marketing de Norteamérica y Europa):
  - marketing = **7,7 % de los ingresos** (era 9,5 % tres años antes; la mitad gasta 6 % o menos);
  - **medios pagados = 30,6 % del presupuesto** (≈2,4 % de los ingresos);
  - **digital = 61,1 %**, el máximo desde 2013.
- **Binet y Field** (IPA, y LinkedIn B2B Institute para B2B):
  - en consumo masivo, ~**60 % marca / 40 % activación** de ventas;
  - en **B2B, ~46 % / 54 %**.

  La marca construye la demanda de mañana; la activación cosecha la de hoy. Solo activación da picos que no duran.
- **Regla 95/5** (John Dawes, Ehrenberg-Bass): en B2B solo **~5 % de los compradores está comprando ahora**; el 95 % no. El anuncio de «compra ya» le llega al 5 %. Al 95 % se le habla para que **se acuerde de EducaQuix** cuando le toque (ver `marca-y-posicionamiento.md`).
- **Mercado publicitario ecuatoriano:** ~US$210 M en digital en 2025 (Emedia).

**Qué hacer con esto en EducaQuix:**
- Calcular la pauta como **% de lo que se factura**. Ejemplo: con 100 clientes a $40 ≈ $4.000 al año, el 7,7 % ≈ $300 al año en marketing, y de eso ~$100–150 en pauta. Compara la pauta mensual real con ese parámetro.
- La pauta tiene que **demostrar ventas** antes de crecer. Mientras tanto, lo que más rinde es lo que cuesta tiempo y no plata: contadores, referidos, Google Business Profile, contenido y WhatsApp.
- Con presupuesto chico, una regla razonable:
  - **~50 % a activación medible** (registros y WhatsApp);
  - **~30 % a retargeting**;
  - **~20 % a video de marca barato** que alimente el retargeting.
