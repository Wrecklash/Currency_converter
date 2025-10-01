from api import get_url
import json

BASE_URL = "https://api.frankfurter.app"

def get_currencies_list():
    """
    Function that will call the relevant API endpoint from Frankfurter in order to get the list of available currencies.
    After the API call, it will perform a check to see if the API call was successful.
    If it is the case, it will load the response as JSON, extract the list of currency codes and return it as Python list.
    Otherwise it will return the value None.
    """
    # Build the URL for getting currencies
    url = f"{BASE_URL}/currencies"
    
    # Call the API using our get_url function
    status_code, response_text = get_url(url)
    
    # Check if the API call was successful (status code 200)
    if status_code == 200:
        try:
            # Parse the JSON response
            data = json.loads(response_text)
            
            # Extract currency codes and return as a list
            return list(data.keys())
            
        except json.JSONDecodeError:
            return None
    else:
        return None

def get_latest_rates(from_currency, to_currency, amount):
    """
    Function that will call the relevant API endpoint from Frankfurter in order to get the latest conversion rate between the provided currencies. 
    After the API call, it will perform a check to see if the API call was successful.
    If it is the case, it will load the response as JSON, extract the latest conversion rate and the date and return them as 2 separate objects.
    Otherwise it will return the value None twice.
    """
    # Build the URL for getting latest rates
    url = f"{BASE_URL}/latest?from={from_currency}&to={to_currency}&amount={amount}"
    
    # Call the API using our get_url function
    status_code, response_text = get_url(url)
    
    # Check if the API call was successful (status code 200)
    if status_code == 200:
        try:
            # Parse the JSON response
            data = json.loads(response_text)
            
            # Extract the date and rate
            date = data.get('date')
            rate = data.get('rates', {}).get(to_currency)
            
            return date, rate
            
        except (json.JSONDecodeError, KeyError):
            return None, None
    else:
        return None, None

def get_historical_rate(from_currency, to_currency, from_date, amount):
    """
    Function that will call the relevant API endpoint from Frankfurter in order to get the conversion rate for the given currencies and date
    After the API call, it will perform a check to see if the API call was successful.
    If it is the case, it will load the response as JSON, extract the conversion rate and return it.
    Otherwise it will return the value None.
    """
    # Build the URL for getting historical rates
    url = f"{BASE_URL}/{from_date}?from={from_currency}&to={to_currency}&amount={amount}"
    
    # Call the API using our get_url function
    status_code, response_text = get_url(url)
    
    # Check if the API call was successful (status code 200)
    if status_code == 200:
        try:
            # Parse the JSON response
            data = json.loads(response_text)
            
            # Extract the rate
            rate = data.get('rates', {}).get(to_currency)
            
            return rate
            
        except (json.JSONDecodeError, KeyError):
            return None
    else:
        return None
        
def get_rate_trend(from_currency: str, to_currency: str, years: int) -> dict:
    """
    Fetches historical rates for the past N years on a quarterly basis and returns a dictionary with dates as keys and rates as values.

    Parameters
    ----------
    from_currency : str
        Code for the origin currency
    to_currency : str
        Code for the destination currency
    years : int
        Number of years in the past for which to fetch rates

    Returns
    -------
    dict
        Dictionary containing dates and their corresponding rates
    """
    from datetime import datetime, timedelta
    
    # Calculate start and end dates
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years * 365)
    
    # Build URL for historical range
    url = f"{BASE_URL}/{start_date.strftime('%Y-%m-%d')}..{end_date.strftime('%Y-%m-%d')}?from={from_currency}&to={to_currency}"
    
    # Call the API
    status_code, response_text = get_url(url)
    
    if status_code == 200:
        try:
            data = json.loads(response_text)
            rates = data.get('rates', {})
            
            # Filter to quarterly data (every 3 months)
            quarterly_rates = {}
            for date_str, rate_data in rates.items():
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                # Only include dates that are roughly quarterly (every 3 months)
                if date_obj.month in [1, 4, 7, 10] and date_obj.day <= 7:
                    rate = rate_data.get(to_currency)
                    if rate:
                        quarterly_rates[date_str] = rate
            
            return quarterly_rates
            
        except (json.JSONDecodeError, KeyError, ValueError):
            return {}
    else:
        return {}