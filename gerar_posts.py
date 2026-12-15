import json
import os
import urllib.request
from datetime import datetime
from pathlib import Path

now = datetime.utcnow()
ciclo = (now.timetuple().tm_yday * 2) + (1 if now.hour >= 12 else 0)

angulos = [
    {
        "tema": "Manhãs tranquilas em Alfama, Graça e São Vicente (Hóspedes)",
        "pt": (
            "Acordar em Alfama, Graça, São Vicente, Arroios ou Penha de França sem pressas e receber o pequeno-almoço "
            "diretamente no apartamento faz toda a diferença na viagem. Pede em 2 minutos em https://breakfastinbedlx.com."
        ),
        "en": (
            "Waking up in Alfama, Graça, São Vicente, Arroios or Penha de França with zero rush and fresh breakfast "
            "delivered straight to your apartment changes your whole morning in Lisbon. Order in 2 minutes at https://breakfastinbedlx.com."
        ),
        "tags": "#BreakfastInBedLX #Alfama #GracaLisboa #LisbonBreakfast #VisitLisbon #SlowMorning",
    },
    {
        "tema": "Parceria QR Code sem trabalho para Alojamentos Locais (B2B)",
        "pt": (
            "Tens um Alojamento Local em Alfama, Graça, São Vicente, Arroios ou Penha de França? "
            "Oferece pequeno-almoço no quarto aos teus hóspedes sem trabalho operacional: enviamos cartões com QR Code "
            "prontos para o quarto ligados a https://breakfastinbedlx.com."
        ),
        "en": (
            "Hosting an Alojamento Local in Alfama, Graça, São Vicente, Arroios or Penha de França? "
            "Offer in-room breakfast with zero operational work: we provide ready-to-place QR code cards linking guests directly to https://breakfastinbedlx.com."
        ),
        "tags": "#AlojamentoLocal #LisboaAL #HospitalityLisbon #BreakfastInBedLX #Alfama #Arroios",
    },
    {
        "tema": "Pequeno-almoço artesanal entregue à porta em Lisboa (Conversão Direta)",
        "pt": (
            "Menos correria à procura de café, mais sabor à mesa antes de explorar Lisboa. "
            "Entregas rápidas em Penha de França, Graça, São Vicente, Alfama e Arroios. Reserva já em https://breakfastinbedlx.com."
        ),
        "en": (
            "Skip the morning search for a table—enjoy fresh artisan breakfast delivered to your door in "
            "Penha de França, Graça, São Vicente, Alfama and Arroios. Book now at https://breakfastinbedlx.com."
        ),
        "tags": "#BreakfastInBedLX #LisbonFood #Lisboa #MorningInLisbon #TravelLisbon #RoomServiceLX",
    },
]

escolhido = angulos[ciclo % len(angulos)]

conteudo = f"""# Breakfast in Bed LX — Plano & Posts (Ciclo #{ciclo})

- **Atualizado (UTC):** {now.strftime("%Y-%m-%d %H:%M")}
- **Zonas de entrega:** Penha de França, Graça, São Vicente, Alfama e Arroios
- **Site oficial:** https://breakfastinbedlx.com
- **Ângulo ativo:** {escolhido["tema"]}

---

## Português (PT)

{escolhido["pt"]}

---

## English (EN)

{escolhido["en"]}

---

## Hashtags

{escolhido["tags"]}
"""

Path("posts_semana.md").write_text(conteudo, encoding="utf-8")
print("posts_semana.md gerado com sucesso.")

webhook_url = os.getenv("SOCIAL_WEBHOOK_URL", "").strip()
if webhook_url:
    payload = json.dumps({
        "ciclo": ciclo,
        "tema": escolhido["tema"],
        "texto_pt": f"{escolhido['pt']}\n\n{escolhido['tags']}",
        "texto_en": f"{escolhido['en']}\n\n{escolhido['tags']}",
        "link": "https://breakfastinbedlx.com",
        "timestamp_utc": now.isoformat(),
    }).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(f"Webhook social disparado com sucesso (HTTP {resp.status}).")
    except Exception as exc:
        print(f"Aviso ao disparar webhook social: {exc}")
else:
    print("SOCIAL_WEBHOOK_URL nao configurado; apenas posts_semana.md atualizado.")