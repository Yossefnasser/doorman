def wrap_untrusted_resume(resume_text: str) -> str:
    """
    Wraps untrusted resume text in XML-style delimiters to isolate it
    as passive data for the LLM and prevent tag-escape prompt injections.
    """
    # Neutralize angle brackets so the resume cannot close the delimiter tag early
    escaped_resume = (
        resume_text
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )

    return f"<candidate-resume>\n{escaped_resume}\n</candidate-resume>"