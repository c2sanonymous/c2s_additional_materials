# Types
Link = frozenset[tuple[str, str]]    
ValidationResult = tuple[bool, frozenset[Link]]

# Functions
from .validate import validate, VALIDATE_TIMEOUT # noqa: E402

__all__ = [
    "validate",
    "VALIDATE_TIMEOUT"
]
