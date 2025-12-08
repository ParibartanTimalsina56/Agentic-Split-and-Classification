from typing import List, Literal
from pydantic import BaseModel, Field

# 1. Define the Allowed Doctypes strictly
DoctypeEnum = Literal[
    "COA (Seller Application)", "SELLER ID", "PROOF OF RESIDENCY", "Disclosure", 
    "PROOF OF DISCLOSURE DELIVERY", "Contract", "LOD (List of Dependents)", 
    "PROOF OF ANNUITY", "RELEASE & SETTLEMENT AGREEMENT", "ORDER APPROVING SETTLEMENT",
    "ORDER APPROVING MINOR'S COMPROMISE", "R&S AFFIDAVIT", "QUALIFIED ASSIGNMENT", 
    "IPA", "Divorce Decree", "BIA (Best Interest Affidavit)", "Notice of Hearing", 
    "PETITION", "PROOFS OF SERVICE", "APPROVAL FROM SETTLING COURT", "COURT ORDER", 
    "STIPULATION", "SSC – Social Security Card", "SSN – Social Security Number", 
    "Credit Report", "Judgement & UCC Searches", "CERTIFICATE OF MARITAL STATUS", 
    "DocuSign Certificate", "Authorization to Release", "PACER", "HIPAA", 
    "Life Contingent Structured Settlement Questionnaire", "Transferee's Declaration", 
    "Annuity Contract Check", "MUR", "Disclosure Affidavit", "ACKNOWLEDGMENT", 
    "auto_classify"
]

# 2. Define the structure for a SINGLE page
class PageResult(BaseModel):
    page: int = Field(description="The page number analyzed")
    label: DoctypeEnum = Field(description="The classification label from the allowed list")
    reasoning: str = Field(description="Brief explanation for the classification")

# 3. Define the structure for the WHOLE output
class ClassificationResult(BaseModel):
    results: List[PageResult] = Field(description="List of classified pages")