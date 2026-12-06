import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
import requests
from google import genai

OUTPUT_FILE = "data.json"

PNEUMO_QUERY = (
    '("Pulmonary Medicine"[Mesh] OR "Lung Diseases"[Mesh] OR "Respiratory Tract Diseases"[Mesh] OR '
    '"Asthma"[Mesh] OR "Pulmonary Disease, Chronic Obstructive"[Mesh] OR '
    '"Lung Diseases, Interstitial"[Mesh] OR "Lung Neoplasms"[Mesh] OR '
    '"Respiration, Artificial"[Mesh] OR "Noninvasive Ventilation"[Mesh] OR '
    '"Respiratory Insufficiency"[Mesh] OR "Pneumonia"[Mesh] OR "Pleural Diseases"[Mesh] OR '
    '"Sleep Apnea Syndromes"[Mesh] OR "Pulmonary Embolism"[Mesh] OR "Bronchiectasis"[Mesh]) '
    'AND ("Guideline"[Publication Type] OR "Practice Guideline"[Publication Type] OR '
    '"Consensus Development Conference"[Publication Type] OR "Randomized Controlled Trial"[Publication Type] OR '
    '"Meta-Analysis"[Publication Type] OR "Systematic Review"[Publication Type] OR '
    '"guideline"[Title/Abstract] OR "guidelines"[Title/Abstract] OR "consensus"[Title/Abstract] OR '
    '"randomized"[Title/Abstract] OR "meta-analysis"[Title/Abstract])'
)


def get_week_label(days: int = 7) -> str:
    end_dt = datetime.now(timezone.utc)
    start_dt = end_dt - timedelta(days=days)
    return f"Settimana {start_dt.strftime('%d/%m')} – {end_dt.strftime('%d/%m/%Y')} • Pneumologia"


def fetch_pubmed_ids(query: str, days: int = 7, retmax: int = 25) -> list[str]:
    now_utc = datetime.now(timezone.utc)
    mindate = (now_utc - timedelta(days=days)).strftime("%Y/%m/%d")
    maxdate = now_utc.strftime("%Y/%m/%d")

    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": query,
        "datetype": "edat",
        "mindate": mindate,
        "maxdate": maxdate,
        "retmode": "json",
        "retmax": retmax,
        "sort": "pub date",
    }
    resp = requests.get(url, params=params, timeout=25)
    resp.raise_for_status()
    return resp.json().get("esearchresult", {}).get("idlist", [])


def fetch_articles(pmids: list[str]) -> list[dict]:
    if not pmids:
        return []

    sum_resp = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
        params={"db": "pubmed", "id": ",".join(pmids), "retmode": "json"},
        timeout=25,
    )
    sum_resp.raise_for_status()
    sum_data = sum_resp.json().get("result", {})

    fetch_resp = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"},
        timeout=35,
    )
    fetch_resp.raise_for_status()

    abstracts = {}
    root = ET.fromstring(fetch_resp.text)
    for article in root.findall(".//PubmedArticle"):
        pmid_el = article.find(".//MedlineCitation/PMID")
        if pmid_el is None or not pmid_el.text:
            continue
        pmid = pmid_el.text.strip()
        abs_parts = [
            "".join(ab.itertext()).strip()
            for ab in article.findall(".//Abstract/AbstractText")
        ]
        abstract_text = "\n".join([p for p in abs_parts if p])
        if abstract_text:
            abstracts[pmid] = abstract_text

    articles = []
    for pmid in pmids:
        item = sum_data.get(pmid)
        if not item or pmid not in abstracts:
            continue
        articles.append({
            "id": pmid,
            "title": item.get("title", "Senza titolo").rstrip("."),
            "journal": item.get("source", ""),
            "pubdate": item.get("pubdate", ""),
            "pubtypes": item.get("pubtype", []),
            "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "abstract": abstracts[pmid],
        })
    return articles[:14]


def build_report(articles: list[dict], week_label: str) -> dict:
    api_key = os.environ["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)

    prompt = f"""
Sei un assistente clinico-scientifico per uno pneumologo che lavora in Pneumologia e Terapia Intensiva Respiratoria.
Analizza ESCLUSIVAMENTE gli articoli forniti qui sotto (indicizzati su PubMed nella {week_label}).
Non aggiungere numeri, farmaci, dosaggi, endpoint o conclusioni non presenti nell'abstract. Se un dato manca, scrivi "Non specificato nell'abstract".

Restituisci SOLO un oggetto JSON valido (nessun testo extra o markdown ```json) con questa struttura esatta:
{{
  "weekLabel": "{week_label}",
  "summary": "Sintesi breve in italiano (2-3 frasi) sui temi principali della settimana in pneumologia.",
  "studies": [
    {{
      "id": "pmid",
      "type": "Linee Guida | RCT | Metanalisi | Revisione | Osservazionale",
      "topic": "Linee Guida | Asma & BPCO | Terapia Intensiva & NIV | Interstiziopatie (ILD) | Oncologia Toracica | Infezioni & Pleura",
      "title": "Titolo in italiano chiaro e fedele all'originale",
      "journal": "Nome rivista • Data",
      "takehome": "Messaggio chiave clinico in 1-2 frasi basato sull'abstract",
      "design": "Disegno e popolazione dall'abstract",
      "results": "Risultati principali e numeri chiave dall'abstract",
      "limits": "Limiti espliciti o metodologici dall'abstract",
      "deepDive": "Approfondimento chiaro ed esteso in italiano (6-10 frasi ben articolate, basato esclusivamente sull'abstract) che spieghi: il razionale/contesto clinico, come è stato condotto lo studio o la revisione, i risultati più rilevanti con eventuali dati riportati, cosa significa nella pratica clinica respiratoria e quali sono le cautele o i limiti dichiarati.",
      "url": "[https://pubmed.ncbi.nlm.nih.gov/](https://pubmed.ncbi.nlm.nih.gov/)..."
    }}
  ]
}}

Articoli:
{json.dumps(articles, ensure_ascii=False)}
"""

    candidate_models = [
        "gemini-3.1-flash-lite",
        "gemini-3.1-flash-lite-preview",
        "gemini-3-flash-preview",
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
    ]

    last_err = None
    response = None
    for model_name in candidate_models:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config={"response_mime_type": "application/json"},
            )
            print(f"Modello utilizzato: {model_name}")
            break
        except Exception as e:
            print(f"Modello {model_name} non disponibile: {e}")
            last_err = e

    if response is None:
        print("Modelli disponibili per questa chiave API:")
        for m in client.models.list():
            name = getattr(m, "name", str(m))
            if "gemini" in name.lower():
                print(" -", name)
        raise RuntimeError(f"Nessun modello compatibile trovato. Ultimo errore: {last_err}")

    raw = (response.text or "").strip()
    parsed = json.loads(raw)
    parsed["weekLabel"] = week_label
    return parsed


def main():
    days = 7
    week_label = get_week_label(days=days)
    pmids = fetch_pubmed_ids(PNEUMO_QUERY, days=days, retmax=25)
    articles = fetch_articles(pmids)

    if not articles:
        data = {
            "weekLabel": week_label,
            "summary": "Nessun nuovo articolo con abstract corrispondente ai filtri negli ultimi 7 giorni.",
            "studies": [],
        }
    else:
        data = build_report(articles, week_label=week_label)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
