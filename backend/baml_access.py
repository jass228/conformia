from backend.baml.baml_client import b


# ─── Contract domain ───

def extract_legal_info(md_file: str) -> str:
    synt_contract = b.ExtractLegalContract(md_file)
    result = synt_contract.model_dump_json(indent=2)
    return result

def resume_contract(json_content: str) -> str:
    result = b.ResumeRisk(json_content)
    return result

def analyse_contract_kcp(json_content: str, kcp: str) -> str:
    result = b.KcpAnalysis(json_content, kcp)
    return result


# ─── Fire Safety domain ───

def extract_fire_safety_info(md_file: str) -> str:
    extraction = b.ExtractFireSafetyInfo(md_file)
    return extraction.model_dump_json(indent=2)

def resume_fire_safety(json_content: str) -> str:
    return b.FireSafetyResume(json_content)

def analyse_fire_safety_regulatory(json_content: str, checklist: str) -> str:
    return b.RegulatoryComplianceAnalysis(json_content, checklist)
