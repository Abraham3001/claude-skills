#!/usr/bin/env python3
"""Calculadora de campañas para no perder plata (skill marketing-educaquix).

Modos:
  plan     -> antes de gastar: valor del cliente, máximos por cliente / prueba / chat, presupuesto para aprender
  roas     -> negocio que vende productos: ROAS de equilibrio y costo máximo por venta
  evaluar  -> con resultados reales: costo por resultado y por cliente vs. máximos, y qué hacer

Ejemplos:
  calc_campana.py plan --precio 30 --meses-vida 24 --conv-prueba 0.15
  calc_campana.py roas --margen 0.40 --ticket 25
  calc_campana.py evaluar --gasto 35 --resultados 9 --ventas 1 --precio 30 --meses-vida 24
"""
import argparse

IVA = 0.15  # IVA que el banco retiene sobre la pauta de Meta en Ecuador


def money(x):
    return f"${x:,.2f}"


def valores(a):
    ltv = a.precio / 12 * a.meses_vida * a.margen  # precio es ANUAL
    cac_max = ltv / a.ratio
    return ltv, cac_max


def plan(a):
    ltv, cac = valores(a)
    max_prueba = cac * a.conv_prueba
    max_chat = cac * a.conv_chat
    print(f"Valor de vida del cliente (LTV): {money(ltv)}  = {money(a.precio)}/año × {a.meses_vida} meses × margen {a.margen:.0%}")
    print(f"Costo máximo por CLIENTE (LTV/{a.ratio:g}): {money(cac)}   (equilibrio puro, sin ganancia: {money(ltv)})")
    print(f"Costo máximo por REGISTRO de prueba: {money(max_prueba)}   (con {a.conv_prueba:.0%} de prueba → pago)")
    print(f"Costo máximo por CONVERSACIÓN de WhatsApp: {money(max_chat)}   (con {a.conv_chat:.0%} de chats → venta)")
    print(f"Recuperación: el primer cobro ({money(a.precio)}) cubre {min(a.precio / cac, 9.99):.0%} del costo máximo por cliente" if cac else "")
    base = a.cpr or max_prueba
    aprender = base * 50 / 7
    print(f"\nPara salir de la fase de aprendizaje (50 resultados/semana) a {money(base)} por resultado: {money(aprender)}/día "
          f"(+IVA {money(aprender * (1 + IVA))}).")
    if a.diario:
        sem = a.diario * 7
        print(f"Con {money(a.diario)}/día: ~{sem / base:.0f} resultados/semana esperables → "
              + ("sale del aprendizaje." if a.diario >= aprender else "queda en «aprendizaje limitado» (normal con poco presupuesto: juzgar por costo por venta)."))
        mes = a.diario * 30.4 * (1 + IVA)
        print(f"Gasto semanal con IVA: {money(sem * (1 + IVA))} · mensual: {money(mes)}")
        if mes > a.tope_mensual:
            print(f"  ⚠ Pasa el tope mensual acordado ({money(a.tope_mensual)}): proponerlo como PRUEBA con fecha de fin o pedir OK para subir el tope.")
    print("\nReglas de corte y escala (escríbelas en la propuesta):")
    print(f"  • Pausar un anuncio si gastó {money(2 * max_prueba)} (2× máx. por registro) sin ningún registro.")
    print(f"  • Pausar la campaña si gastó {money(1.5 * cac)} (1,5× máx. por cliente) sin ninguna venta y el costo por registro supera {money(max_prueba)}.")
    print(f"  • Escalar +20 % cada 3–4 días solo si el costo por registro de 7 días < {money(max_prueba)} y hay ventas reales.")


def roas(a):
    eq = 1 / a.margen
    print(f"ROAS de equilibrio = 1 / margen {a.margen:.0%} = {eq:.2f}×  (por debajo, cada venta del anuncio pierde plata)")
    print(f"Con IVA de la pauta: {eq * (1 + IVA):.2f}× sobre el gasto que muestra Meta (sin IVA)")
    if a.ticket:
        print(f"Costo máximo por venta (equilibrio) con ticket {money(a.ticket)}: {money(a.ticket * a.margen)} "
              f"(sin IVA de pauta: {money(a.ticket * a.margen / (1 + IVA))} en Meta)")
    print("Recuerda: el margen bruto no incluye envío, devoluciones ni comisiones → el equilibrio real es un poco más alto.")


def evaluar(a):
    ltv, cac_max = valores(a)
    gasto = a.gasto if a.con_iva else a.gasto * (1 + IVA)
    max_prueba = cac_max * a.conv_prueba
    max_res = max_prueba if a.tipo == "prueba" else cac_max * a.conv_chat
    nombre = "registro de prueba" if a.tipo == "prueba" else "conversación"
    print(f"Gasto real con IVA: {money(gasto)}" + ("" if a.con_iva else f"  (Meta muestra {money(a.gasto)})"))
    cpr = gasto / a.resultados if a.resultados else None
    if cpr is not None:
        print(f"Costo por {nombre}: {money(cpr)} vs. máximo {money(max_res)} → {'OK' if cpr <= max_res else 'CARO'} ({a.resultados} en total)")
    else:
        print(f"Sin resultados todavía (máximo por {nombre}: {money(max_res)}).")
    cac = gasto / a.ventas if a.ventas else None
    if cac is not None:
        print(f"Costo por CLIENTE: {money(cac)} vs. máximo {money(cac_max)} (LTV {money(ltv)}) → LTV:CAC {ltv / cac:.1f}:1")
        if a.resultados:
            print(f"Conversión real {nombre} → pago: {a.ventas / a.resultados:.0%} "
                  f"(se asumía {(a.conv_prueba if a.tipo == 'prueba' else a.conv_chat):.0%})")
    print("\nDecisión según las reglas:")
    if cac is not None:
        if cac <= cac_max:
            print("  → GANA: seguir. Si el costo de los últimos 7 días se mantiene, ESCALAR +20 % (pedir «dale» al usuario).")
        elif cac <= 1.5 * cac_max:
            print("  → RINDE POCO: no escalar. Meter 1–2 conceptos creativos nuevos y revisar la atención y el cierre.")
        else:
            print(f"  → PIERDE: cada cliente cuesta {cac / cac_max:.1f}× el máximo. Pausar y cambiar creativo u oferta antes de volver.")
    elif gasto >= 1.5 * cac_max:
        print("  → PAUSAR la campaña: gastó 1,5× el máximo por cliente sin ninguna venta. Cambiar creativo u oferta antes de volver.")
    elif cpr is None and gasto >= 2 * max_res:
        print(f"  → PAUSAR los anuncios sin resultados: gastaron 2× el máximo por {nombre} sin ninguno.")
    elif cpr is not None and cpr > max_res and gasto >= 2 * max_res:
        caros = "REGISTROS CAROS" if a.tipo == "prueba" else "CONVERSACIONES CARAS"
        print(f"  → {caros}: reemplazar el anuncio más caro por un concepto nuevo; no subir el presupuesto.")
    else:
        print("  → SEGUIR SIN TOCAR: aún no hay datos para cortar ni para escalar. Mientras, revisar qué tan rápido se atiende cada lead.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="modo", required=True)
    for nombre in ("plan", "evaluar"):
        q = s.add_parser(nombre)
        q.add_argument("--precio", type=float, required=True, help="precio ANUAL del plan en USD (sin IVA)")
        q.add_argument("--meses-vida", type=float, default=24, help="meses que se queda un cliente (por defecto 24)")
        q.add_argument("--margen", type=float, default=0.85, help="margen bruto del software (por defecto 0.85)")
        q.add_argument("--ratio", type=float, default=3, help="LTV:CAC objetivo (por defecto 3)")
        q.add_argument("--conv-prueba", type=float, default=0.15, help="fracción de pruebas que pagan (por defecto 0.15)")
        q.add_argument("--conv-chat", type=float, default=0.10, help="fracción de chats de WhatsApp que compran (por defecto 0.10)")
        if nombre == "plan":
            q.add_argument("--cpr", type=float, help="costo por resultado esperado o medido, para el presupuesto de aprendizaje")
            q.add_argument("--diario", type=float, help="presupuesto diario propuesto en USD (sin IVA)")
            q.add_argument("--tope-mensual", type=float, default=40, help="tope mensual acordado con el usuario (por defecto 40)")
        else:
            q.add_argument("--gasto", type=float, required=True, help="gasto en USD tal como lo muestra Meta")
            q.add_argument("--con-iva", action="store_true", help="el gasto ya incluye el IVA 15 %%")
            q.add_argument("--resultados", type=int, default=0, help="resultados del objetivo (registros o conversaciones)")
            q.add_argument("--tipo", choices=["prueba", "chat"], default="prueba", help="qué cuenta como resultado")
            q.add_argument("--ventas", type=int, default=0, help="licencias pagadas atribuidas (fuente: EducaQuix, no Meta)")
    r = s.add_parser("roas")
    r.add_argument("--margen", type=float, required=True, help="margen bruto del producto, ej. 0.40")
    r.add_argument("--ticket", type=float, help="ticket promedio en USD")
    a = p.parse_args()
    {"plan": plan, "roas": roas, "evaluar": evaluar}[a.modo](a)


if __name__ == "__main__":
    main()
