# Currency Converter in Python

## Author
Name: [Your Full Name]
Student ID: [Your UTS Student ID]

## Description
This application is a web-based currency converter built using Python and Streamlit. It allows users to convert between different currencies using real-time exchange rates from the Frankfurter API. The application supports both current exchange rates and historical rates for any past date.

**Key Features:**
- Real-time currency conversion using live API data
- Historical exchange rates for any date
- Clean, user-friendly web interface
- Support for 31+ different currencies
- Automatic inverse rate calculations
- Error handling for network issues

**Challenges Faced:**
- Unicode encoding issues with special characters in currency names
- API response handling and error management
- Proper date formatting for historical API calls

**Future Enhancements:**
- Currency trend visualization with charts
- Rate alerts and notifications
- Offline mode with cached rates
- Multiple amount conversion formats

## How to Setup
**Prerequisites:**
- Python 3.7 or higher
- Internet connection for API calls

**Step-by-step Setup:**
1. Clone or download the project files
2. Install required packages:
   ```bash
   pip install streamlit requests
   ```
3. Ensure all Python files are in the same directory

**Python Version:** 3.11.7
**Packages Used:**
- streamlit (latest version)
- requests (2.32.5)
- json (built-in)
- datetime (built-in)

## How to Run the Program
1. Open terminal/command prompt
2. Navigate to the project directory
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. The app will open in your web browser at `http://localhost:8501`

**Example Usage:**
1. Enter an amount to convert (e.g., 100)
2. Select source currency (e.g., USD)
3. Select target currency (e.g., EUR)
4. Click "Get Latest Rate" for current conversion
5. Or select a date and click "Get Historical Rate" for past rates

## Project Structure
```
Currency converter/
├── app.py              # Main Streamlit application with user interface
├── api.py              # HTTP request handling and API communication
├── frankfurter.py      # Frankfurter API specific functions and endpoints
├── currency.py         # Currency formatting and calculation functions
└── README.md           # Project documentation and setup instructions
```

**File Descriptions:**
- **app.py**: Main application file containing the Streamlit web interface, user inputs, and result displays
- **api.py**: Core HTTP request functionality with error handling and encoding support
- **frankfurter.py**: Functions for calling Frankfurter API endpoints (currencies, latest rates, historical rates, rate trends)
- **currency.py**: Utility functions for rounding rates, calculating inverse rates, and formatting output text
- **README.md**: Complete project documentation

## Citations
- **Frankfurter API**: https://www.frankfurter.app/ - Free currency exchange rate API
- **Streamlit**: https://streamlit.io/ - Web application framework for Python
- **Requests Library**: https://requests.readthedocs.io/ - HTTP library for Python
