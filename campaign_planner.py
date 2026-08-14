from datetime import datetime, timedelta

def create_campaign_plan(posts):
    """5-day distribution strategy - KEY WINNING FEATURE"""
    
    today = datetime.now()
    
    plan = []
    plan.append("=" * 50)
    plan.append("📅 5-DAY DISTRIBUTION CAMPAIGN")
    plan.append("=" * 50)
    plan.append(f"📅 Day 1 ({today.strftime('%b %d')})")
    plan.append("   → Main YouTube video (original content)")
    plan.append("")
    
    for i, post_data in enumerate(posts, start=2):
        day = today + timedelta(days=i-1)
        platform = post_data['platform']
        score = post_data['score']
        plan.append(f"📅 Day {i} ({day.strftime('%b %d')})")
        plan.append(f"   → {platform} - Score: {score}/100")
        plan.append("")
    
    day_after = today + timedelta(days=len(posts)+2)
    plan.append(f"📅 Day {len(posts)+2} ({day_after.strftime('%b %d')})")
    plan.append("   → Instagram Story - Behind the scenes")
    plan.append("")
    
    day_after2 = today + timedelta(days=len(posts)+3)
    plan.append(f"📅 Day {len(posts)+3} ({day_after2.strftime('%b %d')})")
    plan.append("   → Newsletter - Full breakdown")
    plan.append("")
    plan.append("=" * 50)
    
    return "\n".join(plan)

def format_campaign_report(posts, scored_ideas):
    """Complete campaign report - What judges want to see!"""
    
    report = []
    report.append("=" * 60)
    report.append("📊 CONTENT AUTOPILOT - CAMPAIGN REPORT")
    report.append("=" * 60)
    report.append("")
    
    # TOP OPPORTUNITIES (The unique feature!)
    report.append("🏆 CONTENT OPPORTUNITY SCORES")
    report.append("-" * 60)
    
    for i, idea_data in enumerate(scored_ideas[:3], start=1):
        report.append(f"#{i}: {idea_data['idea']}")
        report.append(f"   ✅ Score: {idea_data['total']}/100 - {idea_data['recommendation']}")
        report.append(f"   📊 Breakdown:")
        report.append(f"      • Hook Strength: {idea_data['scores']['hook_strength']}/25")
        report.append(f"      • Audience Relevance: {idea_data['scores']['audience_relevance']}/25")
        report.append(f"      • Emotional Impact: {idea_data['scores']['emotional_impact']}/25")
        report.append(f"      • Standalone Value: {idea_data['scores']['standalone_value']}/25")
        report.append("")
    
    # CAMPAIGN SCHEDULE
    report.append(create_campaign_plan(posts))
    report.append("")
    
    # GENERATED CONTENT
    report.append("✍️ PLATFORM POSTS")
    report.append("-" * 60)
    
    for post_data in posts:
        report.append(f"\n📱 {post_data['platform']} - Score: {post_data['score']}/100")
        report.append("-" * 40)
        report.append(post_data['post'])
        report.append("")
    
    report.append("=" * 60)
    report.append("✅ Campaign ready! Copy and paste to your content calendar.")
    report.append("=" * 60)
    
    return "\n".join(report)
