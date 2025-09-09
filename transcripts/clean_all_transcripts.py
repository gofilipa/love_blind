import json
import re

def clean_transcript(transcript_text):
    """Remove lines that start or end with ♪ (song lyrics)"""
    if not transcript_text:
        return transcript_text
    
    lines = transcript_text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        stripped_line = line.strip()
        # Skip lines that start OR end with ♪, or contain ♪ symbols
        if not (stripped_line.startswith('♪') or stripped_line.endswith('♪') or '♪' in stripped_line):
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

# Read the transcript files
input_files = [
    'transcripts.json'
]

for input_file in input_files:
    try:
        print(f"Processing {input_file}...")
        
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Clean each transcript
        cleaned_count = 0
        for item in data:
            original_text = item.get('transcript_text', '')
            cleaned_text = clean_transcript(original_text)
            
            if original_text != cleaned_text:
                item['transcript_text'] = cleaned_text
                cleaned_count += 1
        
        # Save cleaned version with a different name to avoid overwriting
        if 'cleaned' in input_file:
            output_file = input_file.replace('_cleaned.json', '_final_cleaned.json')
        else:
            output_file = input_file.replace('.json', '_cleaned.json')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Cleaned {cleaned_count} transcripts and saved to {output_file}")
        
    except FileNotFoundError:
        print(f"⚠️  File {input_file} not found, skipping...")
    except Exception as e:
        print(f"❌ Error processing {input_file}: {e}")

print("\n🎉 All transcript cleaning completed!")
