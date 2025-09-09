import scrapy
from love_blind.items import TranscriptItem


class TranscriptSpider(scrapy.Spider):
    name = 'transcript'
    allowed_domains = ['subslikescript.com']
    start_urls = [
        'https://subslikescript.com/series/Love_Is_Blind-11704040/season-2/episode-1-Episode_21'
    ]
    
    def parse(self, response):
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
                    filtered_paragraphs.append(p)
            
            item['transcript_text'] = '\n'.join(filtered_paragraphs)
        else:
            item['transcript_text'] = 'No transcript found'
        
        item['url'] = response.url
        
        yield item
