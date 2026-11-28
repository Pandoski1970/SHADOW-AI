"""PII redaction boundary for any data leaving SHADOW."""
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

def redact_for_model(text: str, language: str = "en") -> str:
    analyzer = AnalyzerEngine()
    findings = analyzer.analyze(text=text, language=language)
    return AnonymizerEngine().anonymize(text=text, analyzer_results=findings).text
