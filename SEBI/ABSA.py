from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
from collections import defaultdict
import re

#ABSA model
model_name = "yangheng/deberta-v3-base-absa-v1.1"
tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=False)
absa_model = AutoModelForSequenceClassification.from_pretrained(model_name)
absapipe = pipeline("text-classification", model=absa_model, tokenizer=tokenizer)

#relevant aspects
aspects = ["Penalty", "Compliance", "Violation", "SEBI", "Noticee", "Order"]

def analyze_aspect_sentiment(text, aspect, pipe):
    input_text = f"{text} [SEP] {aspect}"
    result = pipe(input_text)

    if result and isinstance(result, list):
        label = result[0]['label'].lower()
        if "positive" in label:
            return "positive"
        elif "negative" in label:
            return "negative"
        else:
            return "neutral"
    return "neutral"

def run_absa(text, pipe):
    return {aspect: analyze_aspect_sentiment(text, aspect, pipe) for aspect in aspects}

def analysis_sentiment(text):
    return run_absa(text, absapipe)

