"""
Solar API module for fetching solar potential data
This is a stub implementation that needs to be completed with actual API integration.
"""


def fetch_solar_potential(lat, lon, api_key):
    """
    Fetch solar potential data from Google Solar API
    
    NOTE: This is a stub implementation. The api_key parameter is defined for
    API compatibility but not yet used. Actual Google Solar API integration
    needs to be implemented.
    
    Args:
        lat: Latitude coordinate
        lon: Longitude coordinate
        api_key: Google Maps/Solar API key
    
    Returns:
        Dictionary with solar potential data or None if error
    """
    # TODO: Implement actual Google Solar API call
    # For now, return default values
    print(f"[Stub] fetch_solar_potential called with lat={lat}, lon={lon}")
    return {
        'solarPotential': {
            'maxSunshineHoursPerYear': 2200,
            'maxArrayPanelsCount': 20
        }
    }
