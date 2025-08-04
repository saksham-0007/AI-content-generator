def critique_content(content: str, platform: str, audience: str, company_profile: str, style_guide: str) -> str:
    return (
        f" Critique for {platform}:\n"
        f" Audience Match: {audience}\n"
        f" Brand Fit: {company_profile}\n"
        f" Style Guide: {style_guide}\n"
        f" Review of Content: {content}"
    )