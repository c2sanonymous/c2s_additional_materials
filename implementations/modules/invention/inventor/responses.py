from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ResponseModel(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)


# ---- Phase 1 Response Model ----
class Intent(ResponseModel):
    content: str = Field(..., description="What the potential environmental regularity is.")
    goal: str = Field(..., description="Why this regularity is worth characterizing.")
    design_rationale: str = Field(..., description="Why the constraint is designed this way.")

class IntentAndSemantics(ResponseModel):
    intent: Intent = Field(..., description="The content, goal, and design rationale of the potential constraint.")
    semantics: str = Field(..., description="Derive the semantics from the intent. Describe the intended context conditions and express the logical relationships among them using quantifiers and logical connectives.")

# ---- Phase 2 Response Model ----
class BfuncSignature(ResponseModel):
    id: str = Field(..., description="The ID of the predicate, in the format of bfunc<j>, with j starting from 1.")
    parameters: list[str] = Field(..., description="The ordered list of variables used by the predicate in the logical structure.")
    semantics: str = Field(..., description="The context condition that the predicate formulates.")

class StructureAndSignatures(ResponseModel):
    structure: Optional[str] = Field(default=None, description="The logical structure of the constraint template following the grammar provided in the prompt.")
    signatures: Optional[list[BfuncSignature]] = Field(default=None, description="The list of predicate signatures in the logical structure.")

    def is_incomplete(self) -> bool:
        # An empty object or two explicit nulls mean no decomposition.
        if self.structure is None and self.signatures is None:
            return len(self.model_fields_set) == 1
        return self.structure is None or self.signatures is None

# ---- Phase 3 Response Model ----
class BfuncBody(ResponseModel):
    id: str = Field(..., description="The ID of the predicate, as specified in its signature in Phase 2.")
    implementation: str = Field(..., description="The implementation of the predicate following the grammar provided in the prompt.")

class BfuncImplementationNoCheck(ResponseModel):
    bodies: Optional[list[BfuncBody]] = Field(default=None, description="The implementations of all predicates declared in Phase 2.")

class BfuncImplementationWithCheck(ResponseModel):
    bodies: Optional[list[BfuncBody]] = Field(default=None, description="The implementations of all predicates declared in Phase 2.")
    reason: Optional[str] = Field(default=None, description="The reason why one or more predicates cannot be implemented and how to revise the logical structure or predicate signatures.")

# ---- Phase 4 Response Model ----
class SymbolRestriction(ResponseModel):
    symbol: str = Field(..., description="The name of the symbol to be restricted.")
    restriction: str = Field(..., description="The restriction on the symbol following the grammar provided in the prompt.")

class SymbolRestrictions(ResponseModel):
    restrictions: Optional[list[SymbolRestriction]] = Field(default=None, description="The list of restrictions on the symbols specified in the prompt.")

# ---- Final Response Model ----
class Bfunc(ResponseModel):
    id: str = Field(..., description="The id of the bfunc, in the format of bfunc<j>.")
    parameters: list[str] = Field(..., description="The parameters of the bfunc.")
    semantics: str = Field(..., description="The semantics of the bfunc.")
    implementation: str = Field(..., description="The implementation of the bfunc")
    restrictions: list[str] = Field(..., description="The restrictions of the bfunc.")

class Template(ResponseModel):
    intent: Intent = Field(..., description="The intent of the template.")
    semantics: str = Field(..., description="The semantics of the template.")
    structure: str = Field(..., description="The structure of the template.")
    bfuncs: list[Bfunc] = Field(..., description="A list of bfuncs in the template.")
