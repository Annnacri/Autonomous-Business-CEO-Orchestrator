
import csv
import json
import os
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

CSV_PATH = Path("contactos_7_bairros.csv")
LOG_PATH = Path("envios_log.csv")
LIMITE = int(os.environ.get("LIMITE_ENVIOS", "10"))
PAUSA = float(os.environ.get("PAUSA_SEGUNDOS", os.environ.get("PAUSA_ENVIOS", "20")))
URL_OFICIAL = "https://www.breakfastinbedlx.com/"

BAIRROS_VALIDOS = {
    "penha de franca",
    "graca",
    "sao vicente",
    "santa clara",
    "santa apolonia",
    "arroios",
    "alfama",
}


def normalizar_texto(texto: str) -> str:
    sem_acentos = unicodedata.normalize("NFKD", texto or "")
    limpo = "".join(ch for ch in sem_acentos if not unicodedata.combining(ch))
    return limpo.strip()


def registar_log(email: str, status: str, detalhe: str) -> None:
    novo = not LOG_PATH.exists()
    with LOG_PATH.open("a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if novo:
            writer.writerow(["timestamp", "email", "status", "detalhe"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), email, status, detalhe])


def montar_email(contacto: dict) -> tuple[str, str]:
    nome = normalizar_texto(contacto.get("nome") or "Host Team")
    zona = normalizar_texto(contacto.get("zona") or "Lisbon")
    assunto = f"QR Code breakfast partnership for {nome} in {zona} - Breakfast in Bed LX"
    corpo = (
        f"Hello {nome},\n\n"
        f"Breakfast in Bed LX delivers fresh artisanal breakfast and brunch in Lisbon across "
        f"7 neighborhoods (Penha de Franca, Graca, Sao Vicente, Santa Clara, Santa Apolonia, "
        f"Arroios, and Alfama) with a single flat delivery fee of 4.00 EUR and silent door delivery.\n\n"
        f"With a room QR code card for guests in {zona}, travelers order directly online "
        f"for next-day morning delivery (orders close at 23:00), while your property earns a "
        f"10% commission paid via MB WAY on Mondays - with zero setup fees and no extra kitchen work.\n\n"
        f"Host sign-up, QR code poster, and menus: {URL_OFICIAL}\n\n"
        f"Best regards,\nAna Alves\nBreakfast in Bed LX\n{URL_OFICIAL}"
    )
    return assunto, corpo


def enviar_brevo(destinatario: str, assunto: str, corpo: str) -> tuple[bool, str]:
    api_key = os.environ.get("RESEND_API_KEY", "").strip()
    sender_email = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev").strip()
    sender_name = os.environ.get("SENDER_NAME", "Breakfast in Bed LX").strip()
    reply_to = os.environ.get("REPLY_TO_EMAIL", "anaestevesac@gmail.com").strip()

    if not api_key:
        return False, "RESEND_API_KEY em falta"

    payload = {
        "from": f"{sender_name} <{sender_email}>",
        "to": [destinatario],
        "reply_to": reply_to,
        "subject": assunto,
        "text": corpo,
    }

    req = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BreakfastInBedLX/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            status = resp.getcode()
            body = resp.read().decode("utf-8", errors="replace")
            if 200 <= status < 300:
                return True, f"OK ({status})"
            return False, f"HTTP {status}: {body}"
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        return False, f"HTTPError {e.code}: {err_body}"
    except Exception as e:
        return False, f"Erro: {e}"


def main() -> None:
    if not CSV_PATH.exists():
        print(f"Ficheiro nao encontrado: {CSV_PATH}")
        return

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        contactos = list(reader)

    if "ultima_data" not in fieldnames:
        fieldnames.append("ultima_data")

    pendentes = []
    for c in contactos:
        estado = (c.get("estado") or "").strip().lower()
        zona_norm = normalizar_texto(c.get("zona") or "").lower()
        email = (c.get("email") or "").strip()
        if estado == "por_contactar" and email and zona_norm in BAIRROS_VALIDOS:
            pendentes.append(c)

    if not pendentes:
        print("Nenhum contacto pendente nos 7 bairros.")
        return

    enviados = 0
    for c in pendentes[:LIMITE]:
        dest = c["email"].strip()
        assunto, corpo = montar_email(c)
        ok, detalhe = enviar_brevo(dest, assunto, corpo)
        if not ok:
            registar_log(dest, "erro", detalhe)
            print(f"Falha para {dest}: {detalhe}")
            continue

        c["estado"] = "enviado"
        c["ultima_data"] = datetime.now().strftime("%Y-%m-%d")
        registar_log(dest, "enviado", detalhe)
        enviados += 1
        print(f"Enviado para {dest}")
        if enviados < min(LIMITE, len(pendentes)):
            time.sleep(PAUSA)

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(contactos)

    print(f"Ciclo concluido. Total enviados: {enviados}")


if __name__ == "__main__":
    main()
