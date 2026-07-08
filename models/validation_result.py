from dataclasses import dataclass


@dataclass
class ValidationResult:

    event: dict

    score: int

    is_valid: bool

    reasons: list[str]