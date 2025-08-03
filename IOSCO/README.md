# IOSCO I-Scan Warning Data Scraper

This project helps to scrape warning data from all profiles listed on the IOSCO I-Scan website.

## Project Structure

In this project:
- **main.py** - is the main file that handles the scraping process
- **data.py** - contains the Pydantic class Data which will be used in main.py to validate the scraped data
- **README.md** - is the readme file of this project
- **requirements.txt** - contains the required packages to run this project

## How it works

In the main.py file, the scraper will:
1. Open the main page of IOSCO I-Scan website (https://www.iosco.org/i-scan/)
2. Navigate through multiple pages of warning data
3. Extract basic information from each table row (Commercial Name, Corporate Name, URL, Regulator, Date)
4. Click "View More" button for each entry to get detailed information including:
   - Warning ID
   - National Competent Authority (NCA)
   - Date Published at NCA
   - Date Published at IOSCO
   - Last Updated date
   - NCA URL
   - Other URLs
   - Category
   - Additional Information

The code handles pagination automatically and scrapes data from all available pages. It includes a checkpoint system that stores the last processed page and row, so if the code crashes, it can resume from where it left off.

## Data Storage

The data is validated using the Pydantic class and stored in MongoDB:
- **Database**: IOSCO_DB
- **Collection**: "profiles" - stores the scraped warning data
- **Checkpoint Collection**: "checkpoint" - stores the last page and row processed for crash recovery

## Installation

Create a virtual environment by running the command `python -m venv env` and then activate it and install the required packages using the `requirements.txt` file.

To run this project, you need to have Python installed on your machine. You also need to install the required packages listed in the `requirements.txt` file.

To install the required packages, run the following command:
```
pip install -r requirements.txt
```

## Usage

To run the scraper, use the following command:
```
python main.py
```

## Dependencies

- **Selenium**: For web scraping and browser automation
- **Pydantic**: For data validation and modeling
- **PyMongo**: For MongoDB database operations
- **ActionChains**: For reliable button clicking and element interaction

## Database Structure

The MongoDB database will look like this:

![MongoDB Database Structure](database_structure.jpg)

**Database Details:**
- **Database Name**: IOSCO_DB
- **Collections**: 
  - `profiles` - Contains 60 documents with scraped warning data
  - `checkpoint` - Stores pagination state for crash recovery
- **Storage Size**: 52KB
- **Total Documents**: 60