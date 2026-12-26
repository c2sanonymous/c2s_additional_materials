# ---- Structured Output Error Prompt ----
STRUCTURED_OUTPUT_ERROR_PROMPT = """
Your output is not valid! 
Your output should conform to the JSON Schema and can be parsed by `json.loads`!
Please fix the errors!
"""

# ---- System Prompt ----
SYSTEM_PROMPT = """
You are tasked with synthesizing an environmental constraint for software operating in a specific environment. Here, the environment comprises the external entities and circumstances that the software observes or interacts with. An environmental context (or context) is a set of environmental states observed by the software at a specific time. Arranged in chronological order, these contexts form a context sequence. An environmental constraint (or constraint) characterizes a regularity in environmental states or in their changes, expressed as conditions over contexts. The constraint should be tailored to the specific environment.

To accomplish this, you will be provided with the following information.
1. The environment statement (enclosed in <environment_statement> tags in the user's message) describes the target environment and how the software interacts with it.
2. The context schema (enclosed in <context_schema> tags) specifies the meaning, type, and physical unit of each context field.

A well-formed constraint consists of an intent, semantics, a logical structure, and a set of predicates. The synthesis process comprises the following phases.

Phase 1. Identify a potential environmental constraint by describing its intent and semantics in natural language.

Phases 2 and 3. Translate the constraint semantics into a formal constraint template that follows the grammar provided by the user. First, construct the logical structure and specify the predicate signatures. Then, implement the predicates.
""".strip()

# ---- Phase 1 Prompt ----
PHASE1_USER_PROMPT_TEMPLATE = """
In this phase, generate the intent and semantics of a potential constraint based on the following environment statement and context schema.

<environment_statement>
{{ environment_statement }}
</environment_statement>

<context_schema>
Description: {{ context_schema.description }}

Fields:
{% for name, info in context_schema.fields.items() %}
- {{ name }}: type={{ info.type }}; unit={{ info.get('unit', '') }}; description={{ info.description }}
{% endfor %}
{% if context_schema.explanation | default('') | trim %}

{{ context_schema.explanation | trim }}
{% endif %}
</context_schema>

The intent should articulate three aspects of the constraint.
- Content. What the potential environmental regularity is.
- Goal. Why this regularity is worth characterizing.
- Design rationale. Why the constraint is designed this way.

The semantics should be derived from the intent and clearly describe the intended context conditions and the logical relationships among them. Ensure that these conditions can be expressed in terms of the fields defined in the context schema, and that their logical relationships are expressed using two types of logical anchors. These anchors correspond to quantifiers and logical connectives in first-order logic.
- Quantifiers. Introduce contexts only through "for any ..." or "there exists ... such that ...".
- Logical connectives. Use "and", "or", "if ... then ...", and "not" to combine or negate conditions.

Quantify over contexts themselves, not real-world entities. When using existential quantification, consider whether such contexts are guaranteed to exist in the context sequence. If uncertain, use the existential statement as the antecedent of an implication.

Any derived quantities must be computable from the fields defined in the context schema. Carefully consider how many contexts are needed to express the intended conditions.

If you cannot determine concrete values in the semantics, leave them unspecified and express the corresponding conditions using descriptive phrases (e.g., "within a certain range", "sufficiently high", or "significantly higher than").
{% if existing_semantics %}

Do not duplicate the semantics below.
{% for semantics in existing_semantics %}
- {{ semantics }}
{% endfor %}
{% endif %}
{% if examples %}

Here are some examples for reference.
{% for example in examples %}
- {{ example.intent_and_semantics }}
{% endfor %}
{% endif %}
""".strip()

PHASE1_DUPLICATE_ERROR_PROMPT = """
The semantics you generated is duplicate or very similar to the existing constraints:
{{existing_semantics}}

Please generate a new intent and semantics, where the semantics is not duplicate or very similar to the existing constraints.
"""

# ---- Phase 2 Prompt ----
PHASE2_USER_PROMPT_TEMPLATE = """
In this phase, decompose the constraint semantics generated in Phase 1 into a logical structure and a list of predicate signatures. The logical structure captures the logical relationships specified in the semantics, while the predicates formulate the intended context conditions.

Construct the logical structure using this grammar.
```lark
{{ structure_grammar }}
```

This grammar corresponds to common constructs in first-order logic. Here, `dataset` denotes the context sequence, and each quantified variable (e.g., `v1`) takes values from `dataset`.

Translate the logical anchors in the semantics into the corresponding quantifiers and logical connectives.
- Use `forall` for universal quantification ("for any ...").
- Use `exists` for existential quantification ("there exists ... such that ...").
- Use `implies` for implication ("if ... then ...").
- Use `and` for conjunction ("and").
- Use `or` for disjunction ("or").
- Use `not` for negation ("not").

Represent each context condition by a predicate (`bfunc`), which you will implement in Phase 3. In the logical structure, write each predicate signature according to the `bfunc_signature` production rule (e.g., `bfunc1(v1, v2)`).

Pay attention to the following requirements:

1. Follow the grammar strictly, paying particular attention to the placement of parentheses.

2. Consider the constraint semantics as a whole and ensure that the logical structure and predicates together preserve the intended meaning of the constraint.

3. Each predicate must use only the variables listed in its signature. These variables must be introduced by the enclosing quantifiers.

4. If you cannot decompose the semantics into a logical structure and a list of predicate signatures, return an empty JSON object.
{% if examples %}

Here are some examples for reference.
{% for example in examples %}
- {{ example.structure_and_signatures }}
{% endfor %}
{% endif %}
""".strip()

PHASE2_INCOMPLETE_RESPONSE_PROMPT = """
Your response is incomplete. Please return both the logical structure (`structure`) and the list of predicate signatures (`signatures`).
""".strip()

PHASE2_ROLLBACK_PROMPT_TEMPLATE = """
In Phase 3, you could not implement one or more predicates for the reason given below.

Please revise the logical structure and list of predicate signatures accordingly.

Reason: "{{rollback_reason}}"

Pay attention to the following requirements:

1. Follow the grammar strictly, paying particular attention to the placement of parentheses.

2. Consider the constraint semantics as a whole and ensure that the logical structure and predicates together preserve the intended meaning of the constraint.

3. Each predicate must use only the variables listed in its signature. These variables must be introduced by the enclosing quantifiers.

4. If you cannot decompose the semantics into a logical structure and a list of predicate signatures, return an empty JSON object.
"""

PHASE2_SYNTAX_ERROR_PROMPT_TEMPLATE = """
The structure you generated has syntax errors. Please fix the errors according to the following error message, and return the fixed structure and list of bfunc signatures.

{{error_message}}

Pay attention to the following requirements:

1. Follow the grammar strictly, paying particular attention to the placement of parentheses.

2. Consider the constraint semantics as a whole and ensure that the logical structure and predicates together preserve the intended meaning of the constraint.

3. Each predicate must use only the variables listed in its signature. These variables must be introduced by the enclosing quantifiers.

4. If you cannot decompose the semantics into a logical structure and a list of predicate signatures, return an empty JSON object.
"""

PHASE2_SEMANTIC_ERROR_PROMPT_TEMPLATE = """
The logical structure or predicate signatures you generated contain semantic errors. Please fix the errors according to the following error message, and return the corrected logical structure and list of predicate signatures.

{{error_message}}

Pay attention to the following requirements:

1. Follow the grammar strictly, paying particular attention to the placement of parentheses.

2. Consider the constraint semantics as a whole and ensure that the logical structure and predicates together preserve the intended meaning of the constraint.

3. Each predicate must use only the variables listed in its signature. These variables must be introduced by the enclosing quantifiers.

4. If you cannot decompose the semantics into a logical structure and a list of predicate signatures, return an empty JSON object.
"""

# ---- Phase 3 Prompt ----
PHASE3_USER_PROMPT_TEMPLATE = """
In this phase, implement each predicate (`bfunc`) according to its signature and semantics from Phase 2.

The following grammar defines the implementation (`body`) of a predicate.
```lark
{{ bg_logic_prods }}
```

A predicate may consist of a single comparison or combine several comparisons. Within a predicate, use `&&` for conjunction, `||` for disjunction, `->` for implication, and `!` for negation.

Use a symbol to represent each value you left unspecified in Phase 1.{% if is_llm_direct %} You will assign concrete values to these symbols in Phase 4.{% endif +%}

Use this grammar for string comparisons (`str_cmp_expr`).
```lark
{{ bg_str_cmp_prods }}

{{ bg_str_cmp_terminals }}
```

Use `==` or `!=` to compare a string field with another string field, a string in single quotes, or a string symbol (e.g., `STHRESHOLD1`).

Use this grammar for numeric comparisons (`num_cmp_expr`).
```lark
{{ bg_num_cmp_prods }}

{{ bg_num_cmp_terminals }}
```

Use `×` for multiplication and `÷` for division. Numeric symbols (e.g., `NTHRESHOLD1`) can appear on at most one side of a comparison, in `num_target_expr`.

Pay attention to the following requirements:

1. Follow the grammar strictly. Use only the variables listed in each predicate's signature and the fields defined in the context schema. Compute any derived quantities from these fields.

2. Reuse the same symbol wherever the same unspecified value occurs in the constraint template.

{% if is_llm_direct %}
3. Each constraint template should be valid with respect to physical units. Pay particular attention to the units specified in the context schema. Express unit conversions directly in the predicate using appropriate scaling factors.

{% endif %}
{{ 4 if is_llm_direct else 3 }}. {{ response_prompt }}
{% if examples %}

Here are the predicate implementations for the examples from Phase 2.
{% for example in examples %}
- {{ example.bfunc_implementations }}
{% endfor %}
{% endif %}
""".strip()

PHASE3_NO_SEMANTIC_CHECK_RESPONSE_PROMPT = """
If you can implement all predicates, return only `bodies`, with one implementation for each predicate declared in Phase 2. Otherwise, return an empty JSON object.
""".strip()

PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT = """
If you can implement all predicates, return only `bodies`, with one implementation for each predicate declared in Phase 2. Otherwise, return only `reason`.

   If you cannot implement a predicate (e.g., because it requires two variables but its signature lists only one), address the following points in `reason`.
   - Which specific predicate cannot be implemented
   - Why it cannot be implemented (specific technical limitations)
   - What modifications would be needed to make it implementable
   - Whether the difficulty arises because an existential statement (`exists`) does not serve as the antecedent of an implication
""".strip()

PHASE3_SEMANTIC_CHECK_FIELD_MUTUALLY_EXCLUSIVE_PROMPT = f"""
Your response must contain exactly one of the fields `bodies` and `reason`. If you return `reason`, it must be a non-empty string.

{PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT}

Please correct your response.
"""

PHASE3_SYNTAX_ERROR_PROMPT_TEMPLATE = """
Some bfunc bodies in the list you implemented have syntax errors. Please fix the errors according to the following error message, and return the list of fixed bfunc bodies.

{{error_message}}

Pay attention to the following requirements:

1. Follow the grammar strictly. Use only the variables listed in each predicate's signature and the fields defined in the context schema. Compute any derived quantities from these fields.

2. Reuse the same symbol wherever the same unspecified value occurs in the constraint template.

{% if include_unit_reminder | default(false) %}
3. Each constraint template should be valid with respect to physical units. Pay particular attention to the units specified in the context schema. Express unit conversions directly in the predicate using appropriate scaling factors.

4. {{ response_prompt }}
{% else %}
3. {{ response_prompt }}
{% endif %}
"""

PHASE3_CONSISTENCY_ERROR_PROMPT_TEMPLATE = """
Some bfunc bodies in the list you implemented are not consistent with their corresponding bfunc signatures. Please fix the errors according to the following error message, and return the list of fixed bfunc bodies.

{{error_message}}

Pay attention to the following requirements:

1. Follow the grammar strictly. Use only the variables listed in each predicate's signature and the fields defined in the context schema. Compute any derived quantities from these fields.

2. Reuse the same symbol wherever the same unspecified value occurs in the constraint template.

{% if include_unit_reminder | default(false) %}
3. Each constraint template should be valid with respect to physical units. Pay particular attention to the units specified in the context schema. Express unit conversions directly in the predicate using appropriate scaling factors.

4. {{ response_prompt }}
{% else %}
3. {{ response_prompt }}
{% endif %}
"""

PHASE3_QUERY_UNIT_PROMPT_TEMPLATE = """
Infer the physical units of the listed constants and symbols based on the predicate's semantics and implementation.

<constants>
{{constants}}
</constants>

<symbols>
{{symbols}}
</symbols>

<expression>
semantics: {{semantics}}
implementation: {{implementation}}
</expression>

Pay attention to the following requirements:

1. Constants and symbols are collected from left to right in the predicate implementation. Each occurrence of a constant is listed separately because the same value may have different units in different positions. Each symbol is listed only once, at its first occurrence.

2. Use unit names recognized by the Pint package.

3. Return one unit assignment for each entry in the two lists, preserving the order of each list.
"""

PHASE3_UNIT_ERROR_PROMPT_TEMPLATE = """
Some bfunc bodies in the list you implemented have unit mismatches. Please fix the errors according to the following error message, and return the list of fixed bfunc bodies.

{{error_message}}

Pay attention to the following requirements:

1. Follow the grammar strictly. Use only the variables listed in each predicate's signature and the fields defined in the context schema. Compute any derived quantities from these fields.

2. Reuse the same symbol wherever the same unspecified value occurs in the constraint template.

3. Correct the unit mismatches while preserving the intended semantics of each predicate.

4. {{ response_prompt }}
"""

# ---- Phase 4 Prompt ----

PHASE4_ADD_RESTRICTIONS_PROMPT_TEMPLATE = """
In this phase, define restrictions on the possible values of the following symbols to facilitate template instantiation. A restriction is an expression that limits the values a symbol can take.

{% for bfunc_id, bfunc_info in restrict_bfunc_symbol_dict.items() %}
**{{ bfunc_id }}**:
- Semantics: {{ bfunc_info.semantics }}
- Implementation: {{ bfunc_info.implementation }}
- Symbols: {{ bfunc_info.symbols | join(', ') }}

{% endfor %}
Define restrictions using this grammar.
```lark
{{ restriction_grammar | trim }}
```

The grammar supports range and value restrictions for numeric symbols and value restrictions for string symbols.

For each symbol, follow these three steps.

Step 1. Identify the role of the symbol in the predicate implementation.
Consider the comparison operator and the position of the symbol in the comparison.
- If the symbol is the right operand of `>` or `>=`, it represents a lower bound.
- If the symbol is the right operand of `<` or `<=`, it represents an upper bound.
- If the symbol is an operand of `==` or `!=`, it represents a specific value.

Step 2. Determine the intended degree from the predicate semantics.
Use the wording of the predicate semantics to determine how strict the restriction should be.
- "significant", "obvious", and "substantial" suggest a large magnitude.
- "close", "similar", and "near" suggest a small difference.
- "sufficient" and "adequate" suggest a moderate level.
- "far exceeds" and "far below" suggest an extreme difference.
- "slightly higher" and "slightly lower" suggest a minor difference.

Step 3. Determine a reasonable range or value based on the physical meaning of the symbol.
Consider what the symbol represents in the target environment.
- For speeds, consider realistic traffic speeds.
- For distances, consider typical trip distances.
- For time intervals, consider realistic durations.
- For ratios, consider meaningful percentages.
- For counts, consider how many items or events can reasonably be expected.

Pay attention to the following requirements:

1. Define at most one restriction for each symbol.

2. Ensure that each restriction follows the grammar and is practically meaningful.

3. If you cannot determine an appropriate restriction for a symbol, skip it.
{% if few_shots %}

Here are the restrictions for the examples from Phase 3.
{% for shot in few_shots %}
- {{ shot.restrictions }}
{% endfor %}
{% endif %}
""".strip()

PHASE4_FIX_RESTRICTION_CONSISTENCY_ERROR_PROMPT_TEMPLATE = """
Please correct the following errors and return the complete list of restrictions.

{{ errors }}
"""

PHASE4_FIX_RESTRICTION_SYNTAX_ERROR_PROMPT_TEMPLATE = """
Some restrictions in the list you defined have syntax errors. Please fix the errors according to the following error message, and return the list of fixed restrictions.

{{ errors }}

For each symbol, follow these three steps.

Step 1. Identify the role of the symbol in the predicate implementation.
Consider the comparison operator and the position of the symbol in the comparison.
- If the symbol is the right operand of `>` or `>=`, it represents a lower bound.
- If the symbol is the right operand of `<` or `<=`, it represents an upper bound.
- If the symbol is an operand of `==` or `!=`, it represents a specific value.

Step 2. Determine the intended degree from the predicate semantics.
Use the wording of the predicate semantics to determine how strict the restriction should be.
- "significant", "obvious", and "substantial" suggest a large magnitude.
- "close", "similar", and "near" suggest a small difference.
- "sufficient" and "adequate" suggest a moderate level.
- "far exceeds" and "far below" suggest an extreme difference.
- "slightly higher" and "slightly lower" suggest a minor difference.

Step 3. Determine a reasonable range or value based on the physical meaning of the symbol.
Consider what the symbol represents in the target environment.
- For speeds, consider realistic traffic speeds.
- For distances, consider typical trip distances.
- For time intervals, consider realistic durations.
- For ratios, consider meaningful percentages.
- For counts, consider how many items or events can reasonably be expected.

Pay attention to the following requirements:

1. Define at most one restriction for each symbol.

2. Ensure that each restriction follows the grammar and is practically meaningful.

3. If you cannot determine an appropriate restriction for a symbol, skip it.
""".strip()
