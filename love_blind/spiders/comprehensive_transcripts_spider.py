import scrapy
import re
from love_blind.items import TranscriptItem


class ComprehensiveTranscriptsSpider(scrapy.Spider):
    name = 'comprehensive_transcripts'
    allowed_domains = ['subslikescript.com']
    start_urls = [
        'https://subslikescript.com/series/Love_Is_Blind-11704040'
    ]
    
    def parse(self, response):
        # First, find all season and episode links
        episode_links = response.css('a[href*="episode"]::attr(href)').getall()
        
        # Filter to get only season 2 episodes starting from episode 2
        season_2_episode_links = []
        for link in episode_links:
            if 'season-2' in link:
                # Extract episode number
                episode_match = re.search(r'episode-(\d+)', link)
                if episode_match:
                    episode_num = int(episode_match.group(1))
                    if episode_num >= 2:  # Start from episode 2
                        season_2_episode_links.append(link)
        
        # Sort by episode number
        season_2_episode_links.sort(key=lambda x: int(re.search(r'episode-(\d+)', x).group(1)))
        
        self.logger.info(f'Found {len(season_2_episode_links)} episodes to scrape')
        
        # Follow each episode link
        for link in season_2_episode_links:
            full_url = response.urljoin(link)
            self.logger.info(f'Queueing episode: {full_url}')
            yield response.follow(link, self.parse_transcript)
    
    def parse_transcript(self, response):
        # Extract transcript from current page
        item = self.extract_transcript(response)
        if item:
            yield item
    
    def extract_transcript(self, response):
        item = TranscriptItem()
        
        # Extract the title
        title = response.css('h1::text').get()
        if title:
            item['title'] = title.strip()
        
        # Extract episode information
        episode_info = response.css('h1::text').get()
        if episode_info:
            item['episode_info'] = episode_info.strip()
        
        # Extract the transcript text
        # The transcript appears to be in the main content area
        transcript_paragraphs = response.css('article p::text, article div::text').getall()
        
        # Also try to get text from script tags or other possible containers
        if not transcript_paragraphs:
            transcript_paragraphs = response.css('.full-script::text, .transcript::text, .content p::text').getall()
        
        # If still no content, try a broader selector
        if not transcript_paragraphs:
            # Look for the main content container
            transcript_paragraphs = response.xpath('//div[contains(@class, "content")]//text()[normalize-space()]').getall()
        
        # Clean up and join the transcript text
        if transcript_paragraphs:
            # Filter out empty lines and clean up text
            clean_paragraphs = [p.strip() for p in transcript_paragraphs if p.strip()]
            # Remove navigation and header text
            filtered_paragraphs = []
            for p in clean_paragraphs:
                # Skip common navigation and header elements
                if p not in ['Home', 'Movies', 'TV Shows', 'Welcome', 'Learn more', 'Consent', 'Manage options']:
                    # Remove lines that start or end with ♪ (song lyrics)
                    if not (p.startswith('♪') or p.endswith('♪')):
                        filtered_paragraphs.append(p)
            
            item['transcript_text'] = '\n'.join(filtered_paragraphs)
        else:
            item['transcript_text'] = 'No transcript found'
        
        item['url'] = response.url
        
        return item
