import re
import spacy
from data import Data
from ABSA import analysis_sentiment


nlp = spacy.load("en_core_web_sm")


def get_clean_text(text):
    text = re.sub(r'Page\s*\d+\s*of\s*\d+', '', text, flags=re.IGNORECASE)
    text = re.sub(r'_+', '', text)
    text = text.strip()
    return text

def extract_org(url):
    match = re.search(r"in-the-matter-of-(.*?)(_|\-|$)", url)
    if match:
        org_raw = match.group(1)
        return org_raw.replace('-', ' ').replace('_', ' ').title()
    return ""



def get_extract_data(text,url):
    nlp=spacy.load("en_core_web_sm")
    doc=nlp(text)

    pan_list = re.findall(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
    pan_list = list(dict.fromkeys(pan_list))

    cin_list = re.findall(r"[LU][0-9]{5}[A-Za-z]{2}[0-9]{4}[A-Za-z]{3}[0-9]{6}", text)
    cin_list = list(dict.fromkeys(cin_list))

    

    address = re.search("(?i)(?:Address|Place):?\s*([^\n,]+(?:,\s*[^\n,]+)*)",text)
    
    people = [ent.text.strip() for ent in doc.ents if ent.label_ == "PERSON"]

    sentiment = analysis_sentiment(text)

    data = Data(
        Name=people,
        PAN=pan_list,
        CIN=cin_list,
        Address=address.group(1) if address else "" ,
        Organization= extract_org(url),
        Sentiment=sentiment,
        Source_pdf_url=url
    )
    return data.dict()


