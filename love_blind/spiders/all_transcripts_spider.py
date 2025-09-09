import scrapy
import re
from love_blind.items import TranscriptItem


class AllTranscriptsSpider(scrapy.Spider):
    name = 'all_transcripts'
    allowed_domains = ['subslikescript.com']
    start_urls = [
        'https://subslikescript.com/series/Love_Is_Blind-11704040/season-2/episode-1-Episode_21'
    ]
    
    def parse(self, response):
        # Extract transcript from current page
        item = self.extract_transcript(response)
        if item:
            yield item
        
        # Look for next episode link
        next_episode_link = response.css('a:contains("Next Episode")::attr(href)').get()
        if next_episode_link:
            next_url = response.urljoin(next_episode_link)
            self.logger.info(f'Following next episode: {next_url}')
            yield response.follow(next_episode_link, self.parse)
        else:
            self.logger.info('No more episodes found')
    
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
