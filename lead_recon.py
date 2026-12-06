import argparse
import csv
import re
import ssl
import socket
import warnings
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
import requests
import urllib3
from bs4 import BeautifulSoup

# Desativar avisos de certificado SSL inválido no terminal
warnings.filterwarnings("ignore")
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
TELEFONE_REGEX = r"(?:\+351\s?)?(?:2\d{8}|9[1236]\d{7}|\+?[1-9]\d{7,14})"

def verificar_ssl(dominio: str) -> bool:
    """Verifica se o domínio tem um certificado SSL/HTTPS válido."""
    try:
        contexto = ssl.create_default_context()
        with socket.create_connection((dominio, 443), timeout=4) as sock:
            with contexto.wrap_socket(sock, server_hostname=dominio):
                return True
    except Exception:
        return False

def analisar_site(url_bruta: str) -> dict:
    """Extrai leads e faz auditoria técnica básica de um site."""
    if not url_bruta.startswith("http"):
        url = f"https://{url_bruta.strip()}"
    else:
        url = url_bruta.strip()

    dominio = url.replace("https://", "").replace("http://", "").split("/")[0]
    resultado = {
        "Dominio": dominio,
        "Status": "Offline",
        "Tem_SSL": "Não",
        "Emails": "",
        "Telefones": "",
        "Oportunidade_Venda": ""
    }

    tem_ssl = verificar_ssl(dominio)
    resultado["Tem_SSL"] = "Sim" if tem_ssl else "Não"
    if not tem_ssl:
        url = f"http://{dominio}"

    try:
        resp = requests.get(url, headers=HEADERS, timeout=8, verify=False)
        resultado["Status"] = f"Online ({resp.status_code})"
        
        soup = BeautifulSoup(resp.text, "html.parser")
        texto_pagina = soup.get_text(" ")

        emails = set(re.findall(EMAIL_REGEX, texto_pagina))
        telefones = set(re.findall(TELEFONE_REGEX, texto_pagina))

        for link in soup.find_all("a", href=True):
            href = link["href"].lower()
            if any(palavra in href for palavra in ["contact", "contacto", "sobre", "about"]):
                url_contacto = urljoin(url, link["href"])
                try:
                    resp_c = requests.get(url_contacto, headers=HEADERS, timeout=5, verify=False)
                    texto_c = BeautifulSoup(resp_c.text, "html.parser").get_text(" ")
                    emails.update(re.findall(EMAIL_REGEX, texto_c))
                    telefones.update(re.findall(TELEFONE_REGEX, texto_c))
                except Exception:
                    pass
                break

        emails_limpos = [e for e in emails if not e.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp"))]
        
        resultado["Emails"] = ", ".join(list(emails_limpos)[:3])
        resultado["Telefones"] = ", ".join(list(telefones)[:3])

        oportunidades = []
        if not tem_ssl:
            oportunidades.append("Sem HTTPS (Segurança/SEO)")
        if "wordpress" in resp.text.lower():
            oportunidades.append("Usa WordPress (Manutenção/Segurança)")
        if not emails_limpos:
            oportunidades.append("Sem email visível (Otimização Web)")
        
        resultado["Oportunidade_Venda"] = " | ".join(oportunidades) if oportunidades else "Site Otimizado"

        print(f"[✔] {dominio:<25} | SSL: {resultado['Tem_SSL']:<3} | Emails: {resultado['Emails']}")

    except Exception:
        print(f"[✖] {dominio:<25} | Erro ao aceder ou site offline")

    return resultado

def main():
    parser = argparse.ArgumentParser(description="LeadRecon - Extrator de Leads B2B e Auditoria Técnica")
    parser.add_argument("-i", "--input", required=True, help="Ficheiro .txt com um domínio por linha")
    parser.add_argument("-o", "--output", default="leads_extraidos.csv", help="Ficheiro CSV de saída")
    parser.add_argument("-t", "--threads", type=int, default=10, help="Número de threads simultâneas")
    args = parser.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            sites = [linha.strip() for linha in f if linha.strip()]
    except FileNotFoundError:
        print(f"Erro: Ficheiro '{args.input}' não encontrado.")
        return

    LIMITE_GRATIS = 20
    if len(sites) > LIMITE_GRATIS:
        print(f"[!] Aviso: A versão gratuita processa até {LIMITE_GRATIS} domínios de cada vez.")
        print("[*] Para extração ilimitada e pesquisa automática, acede à versão PRO.")
        sites = sites[:LIMITE_GRATIS]

    print(f"[*] A iniciar extração e auditoria em {len(sites)} domínios...\n")

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        resultados = list(executor.map(analisar_site, sites))

    colunas = ["Dominio", "Status", "Tem_SSL", "Emails", "Telefones", "Oportunidade_Venda"]
    with open(args.output, "w", newline="", encoding="utf-8-sig") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=colunas, delimiter=";")
        writer.writeheader()
        writer.writerows(resultados)

    print(f"\n[✔] Concluído! Dados guardados em '{args.output}'.")

if __name__ == "__main__":
    main()
