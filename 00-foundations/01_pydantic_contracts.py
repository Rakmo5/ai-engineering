"""
Lesson 1: Modern Python Typing, Pydantic v2 & Data Contracts
Assignment Guide: 00-foundations/01_pydantic_contracts.md

Follow the TODO steps one by one and run:
    python 00-foundations/01_pydantic_contracts.py
"""

from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


# TODO Step 1: Define the `Author` model
# - Inherit from BaseModel
# - Set model_config = ConfigDict(extra="forbid")
# - Fields: name (str, min_length=1), affiliation (str, min_length=1), email (Optional[str] = None)
# - Add @field_validator("email") to reject emails missing "@" or "."

class Author(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(...,min_length=1)
    affiliation: str = Field(...,min_length=1)
    email: Optional[str] = None
    
    @field_validator("email")
    @classmethod
    def validate_email(cls,value: Optional[str])-> Optional[str]:
        if value is not None and ("@" not in value or "." not in value):
            raise ValueError("Invalid email address")
        return value
    
# TODO Step 2 & 3: Define the `ResearchPaperExtraction` model
# - Inherit from BaseModel with ConfigDict(extra="forbid")
# - Fields: title, publication_year (1990..2026), authors (list[Author], min_length=1),
#           key_findings (list[str], min_length=1), confidence_score (0.0..1.0), needs_human_review (bool)
# - Add @model_validator(mode="after"): if confidence_score < 0.5 and not needs_human_review -> raise ValueError
class ResearchPaperExtraction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(...,min_length=1)
    publication_year: int = Field(...,ge=1990,le=2026)
    authors: list[Author] = Field(...,min_length=1)
    key_findings: list[str]=Field(...,min_length=1)
    confidence_score: float = Field(...,ge=0.0,le=1.0)
    needs_human_review: bool = Field(...)
    
    @model_validator(mode="after")
    def check_rating_matches_review(self)->"ResearchPaperExraction":
        if self.confidence_score < 0.5 and not self.needs_human_review:
            raise ValueError("Confidence score < 0.5 and don't need human review ")
        return self
# TODO= Step 4: Write `parse_extraction(raw_json: str)` and test 1 valid + 3 invalid JSON payloads

def parse_extraction(raw_json: str)-> Optional[ResearchPaperExtraction]:
    try:
        return ResearchPaperExtraction.model_validate_json(raw_json)
    except ValidationError as exc:
        print(f"Validation failed:\n{exc}\n")
        return None
        
if __name__ == "__main__":
    valid_json = """
    {
        "title": "Attention Is All You Need",
        "publication_year": 2017,
        "authors": [
            {
                "name": "Omkar",
                "affiliation": "unipune",
                "email": "otilekar999@gmail.com"
            }
        ],
        "key_findings": ["Self-attention replaces recurrence"],
        "confidence_score": 0.9,
        "needs_human_review": false
    }
    """
    invalid_review_json = """
    {
        "title": "Draft Paper",
        "publication_year": 2024,
        "authors": [{"name": "Omkar", "affiliation": "unipune"}],
        "key_findings": ["Preliminary result"],
        "confidence_score": 0.3,
        "needs_human_review": false
    }
    """
    invalid_fields_json = """
    {
        "title": "Old Paper",
        "publication_year": 1985,
        "authors": [{"name": "Omkar", "affiliation": "unipune", "email": "not-an-email"}],
        "key_findings": ["Something"],
        "confidence_score": 0.8,
        "needs_human_review": false
    }
    """
    invalid_extra_json = """
    {
        "title": "Extra Field Paper",
        "publication_year": 2025,
        "authors": [{"name": "Omkar", "affiliation": "unipune"}],
        "key_findings": ["Finding 1"],
        "confidence_score": 0.8,
        "needs_human_review": false,
        "unexpected_key": "boom"
    }
    """
    for label, payload in [
        ("Valid", valid_json),
        ("Invalid review", invalid_review_json),
        ("Invalid fields", invalid_fields_json),
        ("Invalid extra", invalid_extra_json),
    ]:
        print(f"--- {label} ---")
        result = parse_extraction(payload)
        if result is not None:
            print(f"Parsed: {result.title} by {result.authors[0].name}\n")