function RegulatoryComplianceAnalysis(document: string, checklist: string) -> string {
  client "GptOss120"
  prompt #"
    Analyse the fire safety inspection document against the regulatory compliance checklist.

    For each section and item of the checklist:
    1. Assess if the document provides evidence of compliance
    2. Mark each item as Conforme / Observation / Non-Conforme Mineur / Non-Conforme Majeur / Non Evalue
    3. Provide a concise justification referencing specific findings from the document

    Generate the output as a Markdown document with:
    - A summary table at the top with compliance counts per section
    - For each checklist section, a detailed table with columns:
      | Point de controle | Statut | Reference reglementaire | Justification |
    - A final section with overall compliance assessment and priority actions

    ----
    Fire Safety Inspection Document:
    {{ document }}
    ----
    Schema:

    {{ ctx.output_format }}

    ----
    Regulatory Compliance Checklist:
    {{ checklist }}

    Markdown:
  "#
}
