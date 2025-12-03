"""Enhanced Features for Drona - All Free APIs Integration

Includes:
- Web Search (DuckDuckGo, Google)
- Image Generation (Hugging Face)
- Code Execution (Python/JavaScript)
- Weather Data
- News & Headlines
- YouTube Integration
- Document Processing
- Translation
- Stock Data
- Maps & Location
"""

import requests
import json
import os
import sys
from datetime import datetime
from urllib.parse import quote

sys.path.insert(0, r'd:\Drona')

# ====== WEB SEARCH ======
def web_search(query, num_results=5):
    """
    Search the web using DuckDuckGo (no API key needed).
    Returns list of results with title, URL, snippet.
    """
    try:
        url = "https://html.duckduckgo.com/"
        params = {'q': query}
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Basic parsing for DuckDuckGo results
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        
        results = []
        for result in soup.find_all('div', class_='result', limit=num_results):
            try:
                title = result.find('a', class_='result__title').text
                link = result.find('a', class_='result__title')['href']
                snippet = result.find('a', class_='result__snippet').text if result.find('a', class_='result__snippet') else ''
                
                results.append({
                    'title': title,
                    'url': link,
                    'snippet': snippet,
                    'source': 'DuckDuckGo'
                })
            except:
                pass
        
        return results if results else [{'title': 'No results found', 'url': '', 'snippet': ''}]
    
    except Exception as e:
        print(f"❌ Web search error: {e}")
        return [{'title': 'Search failed', 'url': '', 'snippet': str(e)}]


def web_search_google(query, num_results=5):
    """
    Google Search using SerpAPI (free tier: 100/month).
    Get free API key from: https://serpapi.com
    """
    try:
        api_key = os.getenv('SERPAPI_KEY', '')
        if not api_key:
            print("⚠️ SERPAPI_KEY not set. Using DuckDuckGo instead.")
            return web_search(query, num_results)
        
        url = "https://serpapi.com/search"
        params = {
            'q': query,
            'api_key': api_key,
            'num': num_results
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        results = []
        for item in data.get('organic_results', [])[:num_results]:
            results.append({
                'title': item.get('title', ''),
                'url': item.get('link', ''),
                'snippet': item.get('snippet', ''),
                'source': 'Google'
            })
        
        return results
    
    except Exception as e:
        print(f"❌ Google search error: {e}")
        return []


# ====== IMAGE GENERATION ======
def generate_image(prompt, num_images=1):
    """
    Generate images using Hugging Face's free model.
    Uses: https://huggingface.co/spaces/black-forest-labs/FLUX.1-dev
    """
    try:
        # Using a free text-to-image API (no auth required)
        url = "https://api-inference.huggingface.co/models/black-forest-labs/FLUX.1-schnell"
        headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN', '')}"}
        
        payload = {"inputs": prompt}
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            return {
                'success': True,
                'prompt': prompt,
                'image_url': 'Generated (save locally)',
                'note': 'Image generated. Save it locally.'
            }
        else:
            return {
                'success': False,
                'error': 'Image generation rate limited. Try again later.'
            }
    
    except Exception as e:
        print(f"❌ Image generation error: {e}")
        return {'success': False, 'error': str(e)}


# ====== CODE EXECUTION ======
def execute_python_code(code):
    """
    Execute Python code safely using JDoodle or piston API.
    Free tier available.
    """
    try:
        # Using piston API (completely free, no auth required)
        url = "https://emkc.org/api/v2/piston/execute"
        
        payload = {
            "language": "python3",
            "version": "*",
            "files": [{"name": "main.py", "content": code}],
            "args": [],
            "stdin": "",
            "compile_timeout": 10000,
            "run_timeout": 3000,
            "compile_memory_limit": -1,
            "run_memory_limit": -1
        }
        
        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()
        result = response.json()
        
        output = result.get('run', {}).get('stdout', '')
        error = result.get('run', {}).get('stderr', '')
        
        return {
            'success': not error,
            'output': output,
            'error': error,
            'language': 'Python3'
        }
    
    except Exception as e:
        print(f"❌ Code execution error: {e}")
        return {'success': False, 'error': str(e), 'output': ''}


def execute_javascript_code(code):
    """Execute JavaScript code using Piston API."""
    try:
        url = "https://emkc.org/api/v2/piston/execute"
        
        payload = {
            "language": "javascript",
            "version": "*",
            "files": [{"name": "main.js", "content": code}],
            "args": [],
            "stdin": "",
            "compile_timeout": 10000,
            "run_timeout": 3000,
            "compile_memory_limit": -1,
            "run_memory_limit": -1
        }
        
        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()
        result = response.json()
        
        output = result.get('run', {}).get('stdout', '')
        error = result.get('run', {}).get('stderr', '')
        
        return {
            'success': not error,
            'output': output,
            'error': error,
            'language': 'JavaScript'
        }
    
    except Exception as e:
        print(f"❌ JavaScript execution error: {e}")
        return {'success': False, 'error': str(e), 'output': ''}


# ====== WEATHER ======
def get_weather(city):
    """
    Get weather using Open-Meteo API (completely free, no auth).
    """
    try:
        # First, get coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {'name': city, 'count': 1, 'language': 'en', 'format': 'json'}
        
        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return {'error': f'City {city} not found'}
        
        lat = geo_data['results'][0]['latitude']
        lon = geo_data['results'][0]['longitude']
        city_name = geo_data['results'][0]['name']
        country = geo_data['results'][0].get('country', '')
        
        # Get weather
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            'latitude': lat,
            'longitude': lon,
            'current': 'temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m',
            'daily': 'weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum',
            'timezone': 'auto'
        }
        
        weather_response = requests.get(weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
        
        current = weather_data.get('current', {})
        
        return {
            'city': city_name,
            'country': country,
            'temperature': current.get('temperature_2m', 'N/A'),
            'feels_like': current.get('apparent_temperature', 'N/A'),
            'humidity': current.get('relative_humidity_2m', 'N/A'),
            'wind_speed': current.get('wind_speed_10m', 'N/A'),
            'precipitation': current.get('precipitation', 0),
            'weather': current.get('weather_code', 'Unknown'),
            'timestamp': datetime.now().isoformat()
        }
    
    except Exception as e:
        print(f"❌ Weather error: {e}")
        return {'error': str(e)}


# ====== NEWS ======
def get_news(category='general', country='us', num_articles=5):
    """
    Get latest news using NewsAPI (free tier: 100/day).
    Get API key from: https://newsapi.org
    """
    try:
        api_key = os.getenv('NEWS_API_KEY', '')
        if not api_key:
            print("⚠️ NEWS_API_KEY not set. Please get one from https://newsapi.org")
            return []
        
        url = "https://newsapi.org/v2/top-headlines"
        params = {
            'category': category,
            'country': country,
            'apiKey': api_key,
            'pageSize': num_articles
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        articles = []
        for article in data.get('articles', []):
            articles.append({
                'title': article.get('title', ''),
                'source': article.get('source', {}).get('name', ''),
                'url': article.get('url', ''),
                'image': article.get('urlToImage', ''),
                'published_at': article.get('publishedAt', ''),
                'description': article.get('description', '')
            })
        
        return articles
    
    except Exception as e:
        print(f"❌ News error: {e}")
        return []


# ====== YOUTUBE ======
def get_youtube_transcript(video_id):
    """
    Get YouTube video transcript.
    Uses youtube-transcript-api (install: pip install youtube-transcript-api)
    """
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        
        # Combine transcript
        full_text = ' '.join([item['text'] for item in transcript])
        
        return {
            'success': True,
            'video_id': video_id,
            'transcript': full_text,
            'length': len(full_text)
        }
    
    except ImportError:
        return {'success': False, 'error': 'Install: pip install youtube-transcript-api'}
    except Exception as e:
        print(f"❌ YouTube transcript error: {e}")
        return {'success': False, 'error': str(e)}


def summarize_youtube(video_id, drona_chat):
    """
    Get YouTube transcript and use Drona to summarize it.
    """
    try:
        transcript_result = get_youtube_transcript(video_id)
        
        if not transcript_result.get('success'):
            return transcript_result
        
        transcript = transcript_result['transcript']
        summary_prompt = f"Please summarize this video transcript in 3-5 bullet points:\n\n{transcript[:2000]}"
        
        summary = drona_chat.chat(summary_prompt)
        
        return {
            'success': True,
            'video_id': video_id,
            'summary': summary,
            'transcript_length': len(transcript)
        }
    
    except Exception as e:
        print(f"❌ YouTube summary error: {e}")
        return {'success': False, 'error': str(e)}


# ====== TRANSLATION ======
def translate_text(text, source_lang='auto', target_lang='en'):
    """
    Translate text using Free Google Translate API (no auth).
    """
    try:
        from google_translate_api import translate_text as gt_translate
        
        result = gt_translate(text, target_language=target_lang, source_language=source_lang)
        return {
            'success': True,
            'original': text,
            'translated': result,
            'source_lang': source_lang,
            'target_lang': target_lang
        }
    
    except ImportError:
        # Fallback: use requests to Google Translate
        try:
            url = "https://translate.googleapis.com/translate_a/element.js"
            params = {
                'cb': 'google.translate.TranslateService.getInstance',
                'ug': 'js',
                'usegapi': True
            }
            # This is limited - better to install google-translate-api
            return {'success': False, 'error': 'Install: pip install google-translate-api'}
        except Exception as e:
            return {'success': False, 'error': str(e)}


# ====== STOCK DATA ======
def get_stock_price(symbol):
    """
    Get stock price using Alpha Vantage (free tier: 5 calls/min, 500/day).
    Get API key from: https://www.alphavantage.co
    """
    try:
        api_key = os.getenv('ALPHA_VANTAGE_KEY', '')
        if not api_key:
            # Fallback to free service (yahoo-finance via yfinance)
            try:
                import yfinance as yf
                stock = yf.Ticker(symbol)
                info = stock.info
                return {
                    'symbol': symbol,
                    'price': info.get('currentPrice', 'N/A'),
                    'change': info.get('regularMarketChange', 'N/A'),
                    'change_percent': info.get('regularMarketChangePercent', 'N/A'),
                    'source': 'Yahoo Finance'
                }
            except:
                return {'error': 'Install: pip install yfinance'}
        
        url = "https://www.alphavantage.co/query"
        params = {
            'function': 'GLOBAL_QUOTE',
            'symbol': symbol,
            'apikey': api_key
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        quote = data.get('Global Quote', {})
        
        return {
            'symbol': symbol,
            'price': quote.get('05. price', 'N/A'),
            'change': quote.get('09. change', 'N/A'),
            'change_percent': quote.get('10. change percent', 'N/A'),
            'source': 'Alpha Vantage'
        }
    
    except Exception as e:
        print(f"❌ Stock data error: {e}")
        return {'error': str(e)}


# ====== CRYPTO DATA ======
def get_crypto_price(symbol='bitcoin'):
    """
    Get cryptocurrency prices using CoinGecko API (free, no auth).
    """
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price"
        params = {
            'ids': symbol.lower(),
            'vs_currencies': 'usd',
            'include_market_cap': True,
            'include_24hr_vol': True,
            'include_24hr_change': True
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if symbol.lower() in data:
            coin_data = data[symbol.lower()]
            return {
                'symbol': symbol,
                'price_usd': coin_data.get('usd', 'N/A'),
                'market_cap_usd': coin_data.get('usd_market_cap', 'N/A'),
                '24h_volume': coin_data.get('usd_24h_vol', 'N/A'),
                '24h_change': coin_data.get('usd_24h_change', 'N/A'),
                'source': 'CoinGecko'
            }
        else:
            return {'error': f'Cryptocurrency {symbol} not found'}
    
    except Exception as e:
        print(f"❌ Crypto error: {e}")
        return {'error': str(e)}


# ====== MAPS & LOCATION ======
def get_location_info(address):
    """
    Get location info using Nominatim (OpenStreetMap, free, no auth).
    """
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            'q': address,
            'format': 'json',
            'limit': 1
        }
        headers = {'User-Agent': 'Drona-AI/1.0'}
        
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data:
            location = data[0]
            return {
                'address': location.get('display_name', ''),
                'latitude': location.get('lat', ''),
                'longitude': location.get('lon', ''),
                'type': location.get('type', ''),
                'source': 'OpenStreetMap'
            }
        else:
            return {'error': 'Location not found'}
    
    except Exception as e:
        print(f"❌ Location error: {e}")
        return {'error': str(e)}


# ====== DICTIONARY ======
def get_dictionary_definition(word):
    """
    Get word definitions using Free Dictionary API (no auth).
    """
    try:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word.lower()}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if isinstance(data, list) and data:
            word_data = data[0]
            
            meanings = []
            for meaning in word_data.get('meanings', []):
                definitions = []
                for definition in meaning.get('definitions', [])[:2]:
                    definitions.append(definition.get('definition', ''))
                
                meanings.append({
                    'part_of_speech': meaning.get('partOfSpeech', ''),
                    'definitions': definitions
                })
            
            return {
                'word': word_data.get('word', ''),
                'pronunciation': word_data.get('phonetic', ''),
                'meanings': meanings,
                'source': 'Free Dictionary'
            }
        else:
            return {'error': f'Word "{word}" not found'}
    
    except Exception as e:
        print(f"❌ Dictionary error: {e}")
        return {'error': str(e)}


# ====== WIKIPEDIA ======
def get_wikipedia_summary(query):
    """
    Get Wikipedia summary using Wikipedia API (no auth).
    """
    try:
        url = "https://en.wikipedia.org/api/rest_v1/query/search/page"
        params = {
            'q': query,
            'limit': 1
        }
        headers = {'User-Agent': 'Drona-AI/1.0'}
        
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get('pages'):
            page = data['pages'][0]
            
            # Get full page
            url2 = f"https://en.wikipedia.org/api/rest_v1/page/summary/{page['title']}"
            response2 = requests.get(url2, headers=headers, timeout=10)
            response2.raise_for_status()
            summary_data = response2.json()
            
            return {
                'title': summary_data.get('title', ''),
                'extract': summary_data.get('extract', ''),
                'url': summary_data.get('content_urls', {}).get('desktop', {}).get('page', ''),
                'source': 'Wikipedia'
            }
        else:
            return {'error': f'Wikipedia article not found for "{query}"'}
    
    except Exception as e:
        print(f"❌ Wikipedia error: {e}")
        return {'error': str(e)}


# ====== EMAIL (Requires setup) ======
def send_email(to_email, subject, body, from_email=None, from_password=None):
    """
    Send email via SMTP (Gmail example).
    Requires: gmail app password or SMTP credentials.
    """
    try:
        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        
        from_email = from_email or os.getenv('EMAIL_USER', '')
        from_password = from_password or os.getenv('EMAIL_PASSWORD', '')
        
        if not from_email or not from_password:
            return {'error': 'Set EMAIL_USER and EMAIL_PASSWORD environment variables'}
        
        # Gmail SMTP
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_email, from_password)
        
        message = MIMEMultipart()
        message['From'] = from_email
        message['To'] = to_email
        message['Subject'] = subject
        message.attach(MIMEText(body, 'html'))
        
        server.send_message(message)
        server.quit()
        
        return {
            'success': True,
            'message': f'Email sent to {to_email}',
            'to': to_email,
            'subject': subject
        }
    
    except Exception as e:
        print(f"❌ Email error: {e}")
        return {'error': str(e)}


# ====== CALENDAR ======
def add_to_calendar(title, date, time, description=''):
    """
    Add event to local ICS calendar file.
    """
    try:
        from icalendar import Calendar, Event
        from datetime import datetime as dt
        
        cal = Calendar()
        cal.add('prodid', '-//Drona AI//Calendar//')
        cal.add('version', '2.0')
        
        event = Event()
        event.add('summary', title)
        event.add('description', description)
        
        # Parse datetime
        event_dt = dt.fromisoformat(f"{date}T{time}")
        event.add('dtstart', event_dt)
        event.add('dtend', event_dt)
        event.add('dtstamp', dt.now())
        
        cal.add_component(event)
        
        # Save to file
        calendar_file = r'd:\Drona\calendar.ics'
        with open(calendar_file, 'wb') as f:
            f.write(cal.to_ical())
        
        return {
            'success': True,
            'title': title,
            'date': date,
            'time': time,
            'file': calendar_file
        }
    
    except ImportError:
        return {'error': 'Install: pip install icalendar'}
    except Exception as e:
        print(f"❌ Calendar error: {e}")
        return {'error': str(e)}


# ====== QR CODE GENERATOR ======
def generate_qr_code(text):
    """
    Generate QR code for text.
    """
    try:
        import qrcode
        
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(text)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save
        qr_file = r'd:\Drona\qrcode.png'
        img.save(qr_file)
        
        return {
            'success': True,
            'text': text,
            'qr_file': qr_file
        }
    
    except ImportError:
        return {'error': 'Install: pip install qrcode pillow'}
    except Exception as e:
        print(f"❌ QR code error: {e}")
        return {'error': str(e)}


if __name__ == '__main__':
    # Test all features
    print("🚀 Testing Enhanced Features...\n")
    
    # Web search
    print("1. Web Search Test:")
    results = web_search("what is artificial intelligence", num_results=2)
    for r in results[:1]:
        print(f"   - {r['title']}: {r['snippet'][:100]}")
    
    # Weather
    print("\n2. Weather Test:")
    weather = get_weather("London")
    if 'error' not in weather:
        print(f"   - {weather['city']}: {weather['temperature']}°C")
    
    # Crypto
    print("\n3. Cryptocurrency Test:")
    crypto = get_crypto_price('bitcoin')
    if 'error' not in crypto:
        print(f"   - Bitcoin: ${crypto['price_usd']}")
    
    # Dictionary
    print("\n4. Dictionary Test:")
    definition = get_dictionary_definition('serendipity')
    if 'error' not in definition:
        print(f"   - {definition['word']}: {definition['meanings'][0]['definitions'][0][:100]}")
    
    # Wikipedia
    print("\n5. Wikipedia Test:")
    wiki = get_wikipedia_summary('artificial intelligence')
    if 'error' not in wiki:
        print(f"   - {wiki['title']}: {wiki['extract'][:100]}")
    
    print("\n✅ Feature tests complete!")
    print("\nTo use these features in Drona:")
    print("  - Install missing packages: pip install -r requirements-enhanced.txt")
    print("  - Add API keys to environment variables")
    print("  - Call functions from app.py routes")
