# prompt_builder.py

def build_master_prompt(product_name: str, platform: str, tone: str) -> str:
    # 1. Base instruction with variables injected
    base_prompt = f"You are an expert copywriter. Write marketing copy for a product named '{product_name}'. The tone must be strictly '{tone}'."
    
    # 2. Dynamic platform-specific rules
    if platform.lower() == "linkedin":
        platform_rules = "This is for LinkedIn. Keep it highly professional, use bullet points if necessary, and include a clear call to action at the end. NO emojis."
    elif platform.lower() == "instagram":
        platform_rules = "This is for Instagram. Keep the caption under 150 characters, use 2-3 relevant emojis, and end with exactly 3 relevant hashtags."
    elif platform.lower() == "email":
        platform_rules = "This is for a marketing Email. Start with a catchy subject line formatted exactly like this: [Subject: Your Subject Here]. Then write a short, engaging body paragraph."
    else:
        platform_rules = "Format the copy appropriately for general social media use."
        
    # 3. Combine into the Final Master Template
    final_prompt = f"""
    {base_prompt}
    
    PLATFORM SPECIFIC RULES:
    {platform_rules}
    
    OUTPUT THE FINAL COPY ONLY. DO NOT INCLUDE ANY INTRODUCTORY OR CONCLUDING TEXT LIKE 'HERE IS YOUR COPY:'.
    """
    
    return final_prompt