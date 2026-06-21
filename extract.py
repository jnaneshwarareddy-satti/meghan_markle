import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
import json
import os

def get_popular_videos(channel_url, max_videos=30):
    ydl_opts = {
        'extract_flat': True,
        'playlist_end': max_videos,
        'quiet': True,
        'ignoreerrors': True
    }
    
    # URL for videos tab
    popular_url = f"{channel_url}/videos"
    
    print(f"Fetching videos from: {popular_url}")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(popular_url, download=False)
        
    videos = []
    if info and 'entries' in info:
        for entry in info['entries']:
            if entry and entry.get('id') and entry.get('title'):
                videos.append({
                    'id': entry['id'],
                    'title': entry['title'],
                    'url': entry.get('url', f"https://www.youtube.com/watch?v={entry['id']}")
                })
    return videos

def get_transcript(video_id):
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        # Try to get manual transcripts first, fallback to generated
        transcript = transcript_list.find_transcript(['en', 'en-US', 'en-GB'])
        data = transcript.fetch()
        return " ".join([item['text'] for item in data]).replace('\n', ' ')
    except Exception as e:
        print(f"Failed to fetch transcript for {video_id}: {str(e)}")
        return None

def main():
    channel_url = "https://www.youtube.com/@ThinkBeautiful_asever"
    videos = get_popular_videos(channel_url, 30)
    
    print(f"Found {len(videos)} videos.")
    
    results = []
    for i, video in enumerate(videos):
        print(f"[{i+1}/{len(videos)}] Processing: {video['title']}")
        transcript = get_transcript(video['id'])
        if transcript:
            video['transcript'] = transcript
            results.append(video)
        else:
            video['transcript'] = ""
            results.append(video)
            
    with open("transcripts.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
        
    # Also write a combined text file for easy reading
    with open("transcripts_combined.txt", "w", encoding="utf-8") as f:
        for video in results:
            f.write(f"Title: {video['title']}\n")
            f.write(f"URL: {video['url']}\n")
            f.write(f"Transcript:\n{video['transcript']}\n\n{'='*80}\n\n")
            
    print("Extraction complete. Saved to transcripts.json and transcripts_combined.txt")

if __name__ == "__main__":
    main()
