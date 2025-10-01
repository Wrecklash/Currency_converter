def round_rate(rate):
    """
    Function that will round an input float to 4 decimals places.

    Parameters
    ----------
    rate: float
        Rate to be rounded

    Returns
    -------
    float
        Rounded rate
    """
    return round(rate, 4)
    

def reverse_rate(rate):
    """
    Function that will calculate the inverse rate from the provided input rate.
    It will check if the provided input rate is not equal to zero and is positive.
    If it is not the case, it will return zero.

    Parameters
    ----------
    rate: float
        FX conversion rate to be inverted

    Returns
    -------
    float
        Inverse of input FX conversion rate
    """
    if rate == 0 or rate < 0:
        return 0
    else:
        inverse = 1/rate
        # Always round to 6 decimal places for consistency
        return round(inverse, 6)
    
def format_output(date, from_currency, to_currency, rate, amount):
    """
    Function that will format the text to be displayed in the Streamlit app.

    Parameters
    ----------
    date: str
        Date of the conversion rate
    from_currency: str
        Origin currency code
    to_currency: str
        Destination currency code
    rate: float
        Conversion rate
    amount: float
        Amount to be converted

    Returns
    -------
    str
        Formatted text for display
    """
    # Calculate the converted amount
    converted_amount = amount * rate
    
    # Calculate the inverse rate
    inverse_rate = reverse_rate(rate)
    
    # Format the output text
    return f"The conversion rate on {date} from {from_currency} to {to_currency} was {rate}. So {amount} in {from_currency} correspond to {converted_amount} in {to_currency}. The inverse rate was {inverse_rate}."