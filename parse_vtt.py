import os
import re

def clean_vtt(text):
    # Remove WEBVTT header
    text = re.sub(r'WEBVTT.*?\n', '', text, flags=re.IGNORECASE)
    # Remove timestamps
    text = re.sub(r'\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}.*?\n', '', text)
    # Remove position tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove alignment tags
    text = re.sub(r'align:start position:.*?%', '', text)
    
    # Split into lines
    lines = text.split('\n')
    
    # Remove duplicates
    cleaned_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if cleaned_lines and line == cleaned_lines[-1]:
            continue
        cleaned_lines.append(line)
        
    return ' '.join(cleaned_lines)

def main():
    directory = '.'
    vtt_files = [f for f in os.listdir(directory) if f.endswith('.vtt')]
    
    print(f"Found {len(vtt_files)} VTT files.")
    
    with open('compiled_transcripts.txt', 'w', encoding='utf-8') as outfile:
        for vtt_file in vtt_files:
            print(f"Processing {vtt_file}...")
            with open(vtt_file, 'r', encoding='utf-8') as infile:
                content = infile.read()
                cleaned_text = clean_vtt(content)
                outfile.write(f"--- Video File: {vtt_file} ---\n")
                outfile.write(cleaned_text + "\n\n")

if __name__ == '__main__':
    main()
