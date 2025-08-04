def critique_content(state, call_llm, brand_style_guide=""):
    """
    Uses an LLM to generate targeted critique for each platform draft.
    Focus: emotional tone, brand voice, engagement, localization, and platform norms.
    Returns: Dict with critique per platform.
    """
    result = {}
    
    for platform in state.platform:
        lang = state.language.get(platform, "en")
        draft = state.draft.get(platform, "")
        audience = state.audience_profile.get(platform, "general audience")

        system_prompt = f"""
You are a seasoned content strategist specializing in {platform}.
Your job is to critique the given social media post with the following considerations:

1. **Platform-Specific Fit**: Is the content aligned with how people interact on {platform}?
2.  **Target Audience Resonance**: Does the language, emotional tone, and style match the intended audience: {audience}?
3.  **Brand Alignment**: Does it maintain voice and personality per the company's profile: "{state.company_profile}"?
4.  **Cultural & Linguistic Fit**: Are there any tone, phrase, or idiom mismatches for the language '{lang}'?
5.  **Actionable Enhancements**: Suggest bullet-point changes to increase clarity, relatability, and engagement.
6. **Style Guide**: Adhere to our internal brand style guide: {brand_style_guide}

Respond only with feedback and suggestions. Be professional, actionable, and concise.
"""
        feedback = call_llm(prompt=draft, system=system_prompt, language=lang)
        result[platform] = feedback

    return result



def seo_feedback_content(state, call_llm, brand_style_guide=""):
    """
    Uses an LLM to provide SEO optimization suggestions for each platform-specific draft.
    Focus: keywords, hashtags, format improvements, and local trend optimization.
    Returns: Dict with SEO feedback per platform.
    """
    result = {}

    for platform in state.platform:
        lang = state.language.get(platform, "en")
        content = state.draft.get(platform, "")
        product = state.Product_info
        audience = state.audience_profile.get(platform, "general audience")

        system_prompt = f"""
You are an expert social media SEO strategist with up-to-date knowledge of {platform}'s content discovery algorithms and current regional trends.

Please review the following post and provide a detailed SEO optimization strategy that includes:

1.  **Top Keywords** (based on the product: "{product}" and prompt intent).
2.  **Trending Hashtags**: 3-5 per platform that are currently effective and contextually relevant.
3.  **Format Optimization**: Suggestions on post length, CTA placement, line breaks, emojis, or URL use specific to {platform}.
4.  **Localization & Discovery Fit**: Language, cultural or timing adjustments for '{lang}' speakers.
5.  **Consistency with Brand Style**: Ensure the tone aligns with "{state.company_profile}" and the brand style guide: {brand_style_guide}.

Return your response in clear sections: Keywords, Hashtags, Format Advice, and Comments.
"""
        seo_suggestion = call_llm(prompt=content, system=system_prompt, language=lang)
        result[platform] = seo_suggestion

    return result
