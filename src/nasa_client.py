import requests
from typing import Dict, List
import os

class NASAClient:
    """Cliente para interactuar con APIs de NASA."""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('NASA_API_KEY', 'DEMO_KEY')
        self.base_url = "https://api.nasa.gov"
    
    def get_asteroid_feed(self, start_date: str, end_date: str) -> Dict:
        """Obtiene datos de asteroides cercanos a la Tierra."""
        url = f"{self.base_url}/neo/rest/v1/feed"
        params = {
            'start_date': start_date,
            'end_date': end_date,
            'api_key': self.api_key
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    def get_mars_weather(self) -> Dict:
        """Obtiene datos meteorológicos de Marte."""
        url = f"{self.base_url}/insight_weather/"
        params = {'api_key': self.api_key, 'feedtype': 'json', 'ver': '1.0'}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
