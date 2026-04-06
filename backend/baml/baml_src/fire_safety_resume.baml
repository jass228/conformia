

function FireSafetyResume(document: string) -> string {
  client "GptOss120"
  prompt #"
    Generate a clear and structured summary of the following fire safety inspection
    results. The document is a structured JSON extraction from a fire safety report.

    Structure your summary in Markdown with the following sections:
    - **Etablissement** : Building name, classification, ERP type, inspection date
    - **Synthese des Constats** : Overview of findings by severity (Conforme, Observation,
      Non-Conforme Mineur, Non-Conforme Majeur) with counts
    - **Points Critiques** : Detail the most serious non-conformities (NonConformeMajeur first,
      then NonConformeMineur), including regulatory references and locations
    - **Recommandations Prioritaires** : Ordered list of corrective actions with suggested deadlines

    Preserve all regulatory references, dates, and specific technical details.
    Be concise but thorough.

    Document:
    {{ document }}
    ----
    Schema:

    {{ ctx.output_format }}

    Markdown:
  "#
}
