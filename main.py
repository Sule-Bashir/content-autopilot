#!/usr/bin/env python3
import sys
from analyzer import analyze_transcript
from content_scorer import score_all_opportunities
from generator import generate_posts
from campaign_planner import format_campaign_report

def main():
    print("=" * 60)
    print("🚀 CONTENT AUTOPILOT v1.0")
    print("   Turn one video into a full campaign")
    print("=" * 60)
    print()
    print("📝 Enter your YouTube transcript or video notes:")
    print("   (Press Enter, then paste your text, then press Enter twice)")
    print()
    
    lines = []
    while True:
        line = input()
        if line == "":
            if len(lines) > 0:
                break
        else:
            lines.append(line)
    
    transcript = "\n".join(lines)
    
    if not transcript.strip():
        print("❌ No input provided. Using sample transcript...")
        transcript = """
        The biggest mistake new creators make is not repurposing their content. 
        They spend hours making one video, upload it, and then start from scratch.
        Instead, take that one video and turn it into 10 pieces of content.
        Post the YouTube video, then make a TikTok, an Instagram Reel, 
        write a Twitter thread, post on LinkedIn, and send a newsletter.
        That's how you grow faster with less work.
        """
        print()
    
    print("🤖 Analyzing content for key ideas...")
    ideas = analyze_transcript(transcript)
    print(f"✅ Found {len(ideas)} content opportunities")
    print()
    
    print("📊 Scoring each opportunity...")
    scored_ideas = score_all_opportunities(ideas)
    
    for i, idea_data in enumerate(scored_ideas[:3], start=1):
        print(f"   #{i}: Score {idea_data['total']}/100 - {idea_data['recommendation']}")
    print()
    
    print("✍️ Generating platform-specific posts...")
    posts = generate_posts(scored_ideas)
    print(f"✅ Generated {len(posts)} posts")
    print()
    
    print("📅 Creating campaign schedule...")
    report = format_campaign_report(posts, scored_ideas)
    print()
    
    print(report)
    print()
    print("=" * 60)
    print("💡 Next steps:")
    print("   1. Copy these posts to your content calendar")
    print("   2. Schedule them using your preferred platform")
    print("   3. Watch your content work harder for you")
    print("=" * 60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
