import json
import urllib3
from datetime import datetime
import xml.etree.ElementTree as ET

def lambda_handler(event, context):
    http = urllib3.PoolManager()
    
    discord_url = "DISCORD_WEBHOOK_URL"
    
    try:
        rss_url = "https://status.aws.amazon.com/rss/all.rss"
        response = http.request('GET', rss_url)
        
        root = ET.fromstring(response.data)
        items = root.findall('.//item')[:5]
        
        embeds = []
        
        if items:
            for item in items:
                title = item.find('title').text if item.find('title') is not None else "No title"
                description = (item.find('description').text or "")[:2048]
                pub_date = item.find('pubDate').text
                
                color = 3066993

                if any(word in title.lower() for word in ['issue', 'degradation', 'error', 'maintenance', 'scheduled']):
                    color = 15158332

                embeds.append({
                    "title": title[:256],
                    "description": description,
                    "color": color,
                    "footer": {"text": f"Published: {pub_date}"}
                })

        else:
            embeds = [{
                "title": "All Operational",
                "description": "No recent AWS service events",
                "color": 3066993,
                "timestamp": datetime.utcnow().isoformat()
            }]
        
        data = {
            "username": "AWS Health Dashboard Status",
            "embeds": embeds
        }
        
        discord_response = http.request(
            'POST',
            discord_url,
            body=json.dumps(data),
            headers={'Content-Type': 'application/json'}
        )
        
        return {
            'statusCode': discord_response.status,
        }
        
    except Exception as err:
        print(f'Error: {str(err)}')
        return {
            'statusCode': 500,
			'body': json.dumps({'error': 'Internal server error'})
        }
