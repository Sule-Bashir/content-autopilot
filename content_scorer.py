def score_opportunity(idea):
    """Score on 4 criteria (0-25 each) - Unique winning feature!"""
    
    hook_strength = 0
    audience_relevance = 0
    emotional_impact = 0
    standalone_value = 0
    
    # Keywords that make strong hooks
    hook_keywords = ['mistake', 'secret', 'never', 'always', 'best', 'worst', 'why', 'how', 'stop', 'start']
    for word in hook_keywords:
        if word.lower() in idea.lower():
            hook_strength += 5
    hook_strength = min(hook_strength, 25)
    
    # Longer ideas = more developed concepts
    audience_relevance = min(len(idea.split()) * 2, 25)
    
    # Emotional impact triggers
    emotion_words = ['struggle', 'frustrating', 'amazing', 'incredible', 'hard', 'easy', 'fear', 'hope']
    for word in emotion_words:
        if word.lower() in idea.lower():
            emotional_impact += 4
    emotional_impact = min(emotional_impact, 25)
    
    # Standalone value indicators
    if '?' in idea or '!' in idea:
        standalone_value += 10
    if len(idea.split()) > 10:
        standalone_value += 5
    standalone_value = min(standalone_value, 25)
    
    total = hook_strength + audience_relevance + emotional_impact + standalone_value
    
    return {
        "idea": idea,
        "scores": {
            "hook_strength": hook_strength,
            "audience_relevance": audience_relevance,
            "emotional_impact": emotional_impact,
            "standalone_value": standalone_value
        },
        "total": total,
        "recommendation": "🔥 PUBLISH FIRST" if total > 75 else "📅 Schedule Later"
    }

def score_all_opportunities(ideas):
    scored = []
    for idea in ideas:
        scored.append(score_opportunity(idea))
    scored.sort(key=lambda x: x['total'], reverse=True)
    return scored
