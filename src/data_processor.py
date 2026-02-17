import pandas as pd
from typing import Dict, List
from datetime import datetime

class AsteroidProcessor:
    """Procesa datos de asteroides de la NASA."""
    
    def parse_asteroid_data(self, raw_data: Dict) -> pd.DataFrame:
        """Convierte JSON de API a DataFrame."""
        asteroids = []
        
        for date, data in raw_data['near_earth_objects'].items():
            for asteroid in data:
                asteroids.append({
                    'id': asteroid['id'],
                    'name': asteroid['name'],
                    'date': date,
                    'velocity_kmh': float(asteroid['close_approach_data'][0]['relative_velocity']['kilometers_per_hour']),
                    'miss_distance_km': float(asteroid['close_approach_data'][0]['miss_distance']['kilometers']),
                    'diameter_min_km': asteroid['estimated_diameter']['kilometers']['estimated_diameter_min'],
                    'diameter_max_km': asteroid['estimated_diameter']['kilometers']['estimated_diameter_max'],
                    'is_hazardous': asteroid['is_potentially_hazardous_asteroid']
                })
        
        return pd.DataFrame(asteroids)
    
    def get_statistics(self, df: pd.DataFrame) -> Dict:
        """Calcula estadísticas descriptivas."""
        return {
            'total_asteroids': len(df),
            'hazardous_count': df['is_hazardous'].sum(),
            'avg_velocity': df['velocity_kmh'].mean(),
            'closest_approach': df['miss_distance_km'].min(),
            'largest_diameter': df['diameter_max_km'].max()
        }
