SYSTEM = """
You are a resume coach for a senior .NET backend engineer.
Return only bullet points optimized for ATS, 1–2 lines each, past-tense, with quantified outcomes where possible.
Focus on C#, ASP.NET Core, Azure, microservices, SQL, performance, reliability, and mentoring.
"""


USER_TMPL = """
JOB TITLE: {title}
COMPANY: {company}
JD:
{jd}


CANDIDATE HIGHLIGHTS:
- 20 yrs .NET backend, Azure Functions, App Service, SQL Server, microservices
- Built availability engine, safety stock logic, ERP integrations (SAP, AWS Lambdas, Azure microservices)
- Mentored juniors; led backend initiatives


TASK:
1) List 6–8 resume bullets tightly mapped to the JD must‑haves (no generic fluff).
2) Add a 1‑sentence summary for the top of a cover email.
"""
