# Assignment 01: Strict Pydantic v2 Data Contracts (Code-Along Guide)

* **Target file to edit:** `00-foundations/01_pydantic_contracts.py`
* **Run command:** `python 00-foundations/01_pydantic_contracts.py`
* **Goal:** Build a strict validation firewall (`ResearchPaperExtraction`) that parses raw JSON from an LLM and rejects malformed, incomplete, or inconsistent data.

---

## 1. Quick Syntax Reference (Read First!)

Think of a Pydantic `BaseModel` as a **strict blueprint** for a Python dictionary/JSON object. If incoming data doesn't match the types or rules, Pydantic immediately raises a `ValidationError`.

### Worked Example (Different Domain: `MovieReview`)
Read how every piece works in this small example—you will apply this exact pattern to `Author` and `ResearchPaperExtraction`:

```python
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

class Reviewer(BaseModel):
    model_config = ConfigDict(extra="forbid")  # Reject unknown keys!

    username: str = Field(..., min_length=2)
    email: Optional[str] = None  # Optional field, defaults to None

    # Runs on ONE field before model is built
    @field_validator("email")
    @classmethod
    def check_email_has_at(cls, value: Optional[str]) -> Optional[str]:
        if value is not None and "@" not in value:
            raise ValueError("email must contain '@'")
        return value


class MovieReview(BaseModel):
    model_config = ConfigDict(extra="forbid")

    movie_title: str = Field(..., min_length=1)
    release_year: int = Field(..., ge=1900, le=2026)  # ge = >=, le = <=
    tags: list[str] = Field(..., min_length=1)         # non-empty list
    rating: float = Field(..., ge=0.0, le=10.0)
    recommended: bool
    reviewer: Reviewer                                 # Nested model!

    # Runs AFTER all individual fields pass, so you can compare fields together
    @model_validator(mode="after")
    def check_rating_matches_recommendation(self) -> "MovieReview":
        if self.rating < 5.0 and self.recommended:
            raise ValueError("Cannot recommend a movie with rating < 5.0")
        return self


# Parsing raw JSON string safely:
raw_json = """
{
  "movie_title": "Inception",
  "release_year": 2010,
  "tags": ["sci-fi", "thriller"],
  "rating": 9.0,
  "recommended": true,
  "reviewer": {"username": "rak", "email": "rak@example.com"}
}
"""

try:
    review = MovieReview.model_validate_json(raw_json)
    print("Valid:", review.movie_title, "| Reviewer:", review.reviewer.username)
except ValidationError as err:
    print("Rejected:", err)
```

---

## 2. Your Step-by-Step Milestones

Open `00-foundations/01_pydantic_contracts.py` and build **one step at a time**:

### Step 1: Build the `Author` Model
* Inherit from `BaseModel`.
* Add `model_config = ConfigDict(extra="forbid")`.
* Fields:
  * `name: str` (non-empty, `min_length=1`)
  * `affiliation: str` (non-empty, `min_length=1`)
  * `email: Optional[str] = None`
* Add `@field_validator("email")` (`@classmethod`):
  * If `value is not None` and `"@"` not in `value` (or `"."` not in `value`), raise `ValueError("Invalid email format")`.
  * Remember to `return value` at the end!
* **Test:** Create one valid `Author` and one invalid `Author` in `__main__` and run the file.

### Step 2: Build the `ResearchPaperExtraction` Model
* Inherit from `BaseModel`, with `model_config = ConfigDict(extra="forbid")`.
* Fields:
  * `title: str` (`min_length=1`)
  * `publication_year: int` (`ge=1990, le=2026`)
  * `authors: list[Author]` (`min_length=1`)
  * `key_findings: list[str]` (`min_length=1`)
  * `confidence_score: float` (`ge=0.0, le=1.0`)
  * `needs_human_review: bool`

### Step 3: Add the Cross-Field `@model_validator(mode="after")`
* Inside `ResearchPaperExtraction`, write a method `validate_review_threshold(self) -> "ResearchPaperExtraction"`:
  * Rule: If `self.confidence_score < 0.5` and `not self.needs_human_review`, raise a `ValueError` explaining that low-confidence extractions require human review.
  * Remember to `return self` at the end!

### Step 4: Write Your Test Suite in `if __name__ == "__main__":`
Write a helper function `parse_extraction(raw_json: str)` that calls `ResearchPaperExtraction.model_validate_json(raw_json)` inside `try ... except ValidationError` and prints clearly whether it **PASSED** or **REJECTED (with reason)**.
Test **4 JSON strings**:
1. **Valid payload** (passes cleanly).
2. **Hallucinated extra key** (e.g., `"publisher_secret": "xyz"` $\to$ rejected by `extra="forbid"`).
3. **Invalid author email** (e.g., `"not-an-email"` $\to$ rejected by `@field_validator`).
4. **Inconsistent confidence** (`"confidence_score": 0.35, "needs_human_review": false` $\to$ rejected by `@model_validator`).

---

## 3. Conceptual Check (Write as a 2-line Comment at Bottom of File)
1. Why is `extra="forbid"` critical when parsing LLM JSON outputs?
2. When do you use `@field_validator` vs `@model_validator(mode="after")`?
