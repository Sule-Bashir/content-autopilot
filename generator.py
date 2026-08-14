def generate_posts(scored_ideas):
    """Create platform-specific posts"""
    
    posts = []
    top_ideas = scored_ideas[:3]
    platforms = ["TikTok/Reel", "X (Twitter)", "LinkedIn"]
    emojis = ["🎬", "💡", "✍️"]
    
    for idx, idea_data in enumerate(top_ideas):
        idea = idea_data['idea']
        platform = platforms[idx]
        score = idea_data['total']
        
        post_text = generate_fallback(idea, platform, score)
        
        posts.append({
            "platform": platform,
            "idea": idea,
            "score": score,
            "post": post_text
        })
    
    return posts

def generate_fallback(idea, platform, score):
    """High-quality post templates"""
    
    templates = {
        "TikTok/Reel": f"""🎬 {idea}

This one thing changed everything for me.

Drop a 🎯 if you agree!
#creatorhack #contentstrategy""",

        "X (Twitter)": f"""{idea}

The truth is simple but most people overcomplicate it.

What's your biggest takeaway? 👇""",

        "LinkedIn": f"""💡 {idea}

I've seen creators struggle with this for years.

The simple truth? Just start.

Who else needed to hear this today? 👇

#ContentStrategy #CreatorEconomy"""
    }
    
    return templates.get(platform, f"{idea} #contentcreator")
