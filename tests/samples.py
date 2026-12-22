"""The worked example from the research plan, small enough to check by hand."""
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.models.finding import Finding

DOI = "10.1149/2.0171714jes"
SENTENCE = ("As an example, after 500 cycles at 25°C and 40°C capacity fading is approximately 12%, "
            "while at 60°C the fading reaches 22%.")


def make_library(license_name="cc-by") -> AbstractLibrary:
    abstract = f"Cells were tested at three temperatures (25°C, 40°C, 60°C). {SENTENCE}"
    return AbstractLibrary({DOI: {"title": "Uneven ageing", "license": license_name, "abstract": abstract}})


def make_finding(**changes) -> Finding:
    values = {"doi": DOI, "split": "dev", "source_sentence": SENTENCE, "cells": "18650 lithium-ion cells",
              "quantity": "capacity fade", "expected": "about 12%", "span": "after 500 cycles",
              "tested": "25 °C and 40 °C", "inside": "25 °C", "outside": "0 °C", "trap": "60 °C", "approved": "yes"}
    return Finding(**{**values, **changes})
