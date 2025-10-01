import requests

def get_url(url: str) -> (int, str):
    """
    Function that will call a provided GET API endpoint url and return its status code and either its content or error message as a string

    Parameters
    ----------
    url : str
        URL of the GET API endpoint to be called

    Returns
    -------
    int
        API call response status code
    str
        Text from API call response
    """
    try:
        # Make the HTTP GET request
        response = requests.get(url)
        # Handle encoding issues by using UTF-8
        response.encoding = 'utf-8'
        
        # Return status code and response text
        return response.status_code, response.text
        
    except requests.exceptions.RequestException as e:
        # If there's an error, return status code 0 and error message
        return 0, str(e)