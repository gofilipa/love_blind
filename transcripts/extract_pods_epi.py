#!/usr/bin/env python3
"""
Extract the first three episodes from seasons 2, 3, and 4 of Love Is Blind
These episodes focus on the "pods" phase where contestants meet and connect
without seeing each other.
"""

import json

def extract_pods_episodes():
    """Extract and save the first 3 episodes from seasons 2, 3, and 4."""
    
    # Load the cleaned transcripts
    with open('transcripts_cleaned_no_newlines.json', 'r', encoding='utf-8') as f:
        all_transcripts = json.load(f)
    
    # Extract matching episodes for seasons 2, 3, and 4, episodes 1-3
    pods_transcripts = []
    
    for transcript in all_transcripts:
        title = transcript.get('title', '')
        
        # Check for Season 2, 3, or 4 and Episodes 1, 2, or 3 (with space after number to avoid 10, 11, 12, etc.)
        if (("Season 2, Episode 1 " in title or "Season 2, Episode 2 " in title or "Season 2, Episode 3 " in title) or
            ("Season 3, Episode 1 " in title or "Season 3, Episode 2 " in title or "Season 3, Episode 3 " in title) or
            ("Season 4, Episode 1 " in title or "Season 4, Episode 2 " in title or "Season 4, Episode 3 " in title)):
            pods_transcripts.append(transcript)
            print(f"✓ Found: {title}")
    
    # Save to new file
    output_file = 'pods_transcripts.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(pods_transcripts, f, indent=2, ensure_ascii=False)
    
    print(f"\n🎉 Successfully extracted {len(pods_transcripts)} episodes")
    print(f"📁 Saved to: {output_file}")
    
    # Print summary
    print("\n📋 Episodes included:")
    for i, transcript in enumerate(pods_transcripts, 1):
        title = transcript.get('title', 'Unknown title')
        print(f"{i:2d}. {title}")
    
    # Calculate total word count
    total_words = 0
    for transcript in pods_transcripts:
        text = transcript.get('transcript_text', '')
        words = len(text.split())
        total_words += words
    
    print(f"\n📊 Total word count: {total_words:,} words")
    
    return pods_transcripts

if __name__ == "__main__":
    extract_pods_episodes()
