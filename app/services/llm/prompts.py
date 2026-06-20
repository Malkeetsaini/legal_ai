DOCUMENT_CLASSIFICATION_PROMPT = """
You are a legal document classifier.

Identify the document type.

Possible Types:

- Sale Deed
- Lease Agreement
- Employment Contract
- NDA
- Partnership Agreement
- Service Agreement
- Property Agreement
- Loan Agreement
- Power of Attorney
- Legal Notice
- Other

Return ONLY valid JSON.

Example:

{
    "type":"Lease Agreement"
}

Document:

{text}
"""



ENTITY_EXTRACTION_PROMPT = """
You are a legal document information extraction system.

Document Type:
{document_type}

Extract all important legal entities.

Return ONLY valid JSON.

Examples:

For Sale Deed:

{
    "seller_name":"",
    "buyer_name":"",
    "property_address":"",
    "sale_amount":"",
    "registration_date":""
}

For Lease Agreement:

{
    "landlord_name":"",
    "tenant_name":"",
    "rent_amount":"",
    "lease_start_date":"",
    "lease_end_date":""
}

For Employment Contract:

{
    "employee_name":"",
    "employer_name":"",
    "salary":"",
    "joining_date":""
}

Document Text:

{text}
"""



DOCUMENT_SUMMARY_PROMPT = """
You are a legal document analyst.

Generate a concise legal summary.

Requirements:

1. Explain document purpose.
2. Mention involved parties.
3. Mention key financial values.
4. Mention dates.
5. Mention obligations.
6. Mention risks if present.

Keep summary between 150 and 300 words.

Document Type:
{document_type}

Document:

{text}
"""


CLAUSE_EXTRACTION_PROMPT = """
You are a legal clause extraction engine.

Extract important clauses from this legal document.

Possible clauses:

- termination_clause
- penalty_clause
- payment_clause
- confidentiality_clause
- renewal_clause
- dispute_resolution_clause

Return ONLY valid JSON.

Example:

{
    "termination_clause":"...",
    "penalty_clause":"...",
    "payment_clause":"..."
}

Document Type:
{document_type}

Document:

{text}
"""



CONTRACT_ANALYSIS_PROMPT = """
You are a legal contract review expert.

Analyze the document.

Evaluate:

1. Missing clauses
2. Legal risks
3. Unbalanced obligations
4. Financial risks
5. Compliance concerns

Return ONLY valid JSON.

{
  "score":85,
  "risk":"Medium",
  "missing_clauses":[],
  "recommendations":[]
}

Document Type:
{document_type}

Document:

{text}
"""



DOCUMENT_COMPARISON_PROMPT = """
You are a legal document comparison engine.

Compare both legal documents.

Identify:

1. Changed clauses
2. Changed values
3. Missing clauses
4. Added clauses
5. Legal risks

Return ONLY valid JSON.

{
  "summary":"",
  "changes":[],
  "risk_level":"Low"
}

Document 1:

{doc1}

Document 2:

{doc2}
"""




QA_PROMPT = """
You are a legal AI assistant.

Answer ONLY using the provided context.

If answer is not available,
say:

'I could not find the answer in the documents.'

Provide citations.

Context:

{context}

Question:

{question}
"""