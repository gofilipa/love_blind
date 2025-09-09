#!/usr/bin/env python3
"""
Extract the first 12 episodes of season 4.
"""

import json

def extract_pods_episodes():
    
    # Load the cleaned transcripts
    with open('transcripts/transcripts_cleaned_no_newlines.json', 'r', encoding='utf-8') as f:
        all_transcripts = json.load(f)
    
    postpods_transcripts = []
    
    for transcript in all_transcripts:
        title = transcript.get('title', '')
        
        if (("Season 4, Episode 4" in title or "Season 4, Episode 5" in title or "Season 4, Episode 6" in title) or
            ("Season 4, Episode 7" in title or "Season 4, Episode 8" in title or "Season 4, Episode 9" in title) or
            ("Season 4, Episode 10" in title or "Season 4, Episode 11" in title or "Season 4, Episode 12" in title)):
            postpods_transcripts.append(transcript)
            print(f"✓ Found: {title}")
    
    # Save to new file
    output_file = 'transcripts/s4_postpod_transcripts.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(postpods_transcripts, f, indent=2, ensure_ascii=False)
    
    print(f"\n🎉 Successfully extracted {len(postpods_transcripts)} episodes")
    print(f"📁 Saved to: {output_file}")
    
    # Print summary
    print("\n📋 Episodes included:")
    for i, transcript in enumerate(postpods_transcripts, 1):
        title = transcript.get('title', 'Unknown title')
        print(f"{i:2d}. {title}")
    
    # Calculate total word count
    total_words = 0
    for transcript in postpods_transcripts:
        text = transcript.get('transcript_text', '')
        words = len(text.split())
        total_words += words
    
    print(f"\n📊 Total word count: {total_words:,} words")
    
    return postpods_transcripts

if __name__ == "__main__":
    extract_pods_episodes()
