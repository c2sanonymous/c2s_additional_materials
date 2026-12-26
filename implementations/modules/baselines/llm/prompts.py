from __future__ import annotations


SYSTEM_PROMPT = """
You are tasked with synthesizing an environmental constraint for software operating in a specific environment. Here, the environment comprises the external entities and circumstances that the software observes or interacts with. An environmental context (or context) is a set of environmental states observed by the software at a specific time. Arranged in chronological order, these contexts form a context sequence. An environmental constraint (or constraint) characterizes a regularity in environmental states or in their changes, expressed as conditions over contexts. The constraint should be tailored to the specific environment.

To accomplish this, you will be provided with the following information.
1. The environment statement (enclosed in <environment_statement> tags in the user's message) describes the target environment and how the software interacts with it.
2. The context schema (enclosed in <context_schema> tags) specifies the meaning, type, and physical unit of each context field.
3. The context sequence (enclosed in <context_sequence> tags) contains the contexts collected from the target environment.

A well-formed constraint consists of an intent, semantics, a logical structure, and a set of predicates. The synthesis process comprises the following phases.

Phase 1. Identify a potential environmental constraint by describing its intent and semantics in natural language.

Phases 2 and 3. Translate the constraint semantics into a formal constraint template that follows the grammar provided by the user. First, construct the logical structure and specify the predicate signatures. Then, implement the predicates.

Phase 4. If the template contains parameters, use the given context sequence to instantiate the template as a concrete constraint.
""".strip()


PHASE4_PROMPT_TEMPLATE = """
In this phase, use the provided context sequence to assign a concrete value to each symbol in the constraint template, yielding the final constraint.

Logical structure
{{ constraint_template.structure }}

Predicate implementations
{% for bfunc in constraint_template.bfuncs %}
- {{ bfunc.id }}({{ ", ".join(bfunc.parameters) }}): {{ bfunc.implementation }}
{% endfor %}

<symbols>
{% for symbol in symbols %}
- {{ symbol }}
{% endfor %}
</symbols>

<context_sequence>
```csv
{{ context_sequence }}
```
</context_sequence>

Assign appropriate values so that the resulting constraint is neither overly permissive nor misaligned with the given context sequence.
Use numeric values for numeric symbols and string values for string symbols.
""".strip()


CORRECTION_PROMPT_TEMPLATE = """
The previous result for the current phase cannot be accepted:

{{ error }}

Regenerate the complete response for the current phase. Return only the required
response schema.
""".strip()
