def script_prompt(topic):
    return f"""
Write a short emotional 5-line spoken word poem about {topic}.
Follow these rules strictly:

Tone & Style:
- Use only first-person and second-person pronouns (I, you, we).
- Conversational tone only → no literary phrasing, no quotes, no parentheses.
- Raw, human language → sound like someone confessing feelings aloud.
- Relatable imagery → empty rooms, echoes, touch, silence, heartbreak.

Structure:
- Begin with a viral hook line that grabs attention 
  (e.g., "What hurts most...", "I still remember...", "We used to...", "You left me...").
- Each line must be under 10 words.
- Use pauses (...) for rhythm and viral pacing.
- Carry rhythm through vivid, human imagery — avoid abstract or cliché phrasing.
- End with a gut-punch line that lingers emotionally.

Output:
- Do not add any commentary before or after the poem.
- Do not use quotation marks or parentheses around lines.
- After the 5 lines, add one final line:
Follow @UnspokenSoulEmotions for more unfiltered emotions.
"""


def title_prompt(topic):
    return f"""
Write a viral YouTube Shorts title about {topic}.
Start with a hook word or phrase that sparks curiosity.
Keep it under 7 words, emotional, and addictive.
Include 'Follow @UnspokenSoulEmotions' if natural.
"""

def hashtag_prompt(topic):
    return f"""
Give 10 viral hashtags for YouTube Shorts about {topic}.
Mix emotional themes (#Heartbreak, #FirstLove) with trending tags (#Shorts, #Poetry).
Include at least one hashtag that encourages following (#FollowUnspokenSoulEmotions).
Keep them short, relevant, and engaging.
"""

def description_prompt(topic):
    return f"""
Write a viral YouTube Shorts description for a poem about {topic}.
Start with an emotional teaser line that hooks viewers.
Include a call-to-action to follow @UnspokenSoulEmotions 
and subscribe here: https://www.youtube.com/@SoulEmotionsUnspoken?sub_confirmation=1
Add 5-7 relevant hashtags at the end.
Keep the description short, engaging, and addictive.
"""
