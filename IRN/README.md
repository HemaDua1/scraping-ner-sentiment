# INTERPOL Red Notices Data Scraper

This project helps to scrape data from all profiles from INTERPOL Red Notices website.

## Project Structure

In this project:
- **main.py** - is the main file that handles the scraping process and pagination
- **data_scraper.py** - is used to scrape data from individual notice links and make API calls for detailed information
- **data.py** - contains the Pydantic class Data which validates the scraped data
- **country_names.py** - contains the list of countries used to filter the data, taken from the API "https://www.interpol.int/en/notices/data/countries"
- **readme.md** - is the readme file of this project
- **requirements.txt** - contains the required packages to run this project

## How it works

In the main.py file, the scraper will:
1. Open the main page of INTERPOL Red Notices (https://www.interpol.int/en/How-we-work/Notices/Red-Notices/View-Red-Notices)
2. Navigate through multiple pages of red notices
3. Extract basic information from each notice
4. Make API calls to get detailed information including:
   - First Name and Last Name
   - Age (calculated from date of birth)
   - Gender, Height, Weight
   - Nationality
   - Criminal charges and arrest warrants
5. Process and validate the data using Pydantic models
6. Store structured data in MongoDB

The code handles pagination automatically and includes error handling for API responses and data validation.

## Data Storage

The data is validated using Pydantic and stored in MongoDB:
- **Database**: IRN_DB
- **Collection**: "profiles" - stores the processed red notice data
- **Checkpoint Collection**: "checkpoint" - stores the last processed page for crash recovery

## Installation

Create a virtual environment by running the command `python -m venv env` and then activate it and install the required packages using the `requirements.txt` file.

To run this project, you need to have Python installed on your machine. You also need to install the required packages listed in the `requirements.txt` file.

1. Install the required packages:
```
pip install -r requirements.txt
```

2. Create a `.env` file in the project root and add your MongoDB URI:
```
MONGODB_URI=your_mongodb_connection_string_here
```

**Note**: Make sure to add `.env` to your `.gitignore` file to keep your credentials secure when pushing to Git.

## Usage

To run the scraper, use the following command:
```
python main.py
```

## Dependencies

- **Selenium**: For web scraping and browser automation
- **Pydantic**: For data validation and modeling
- **PyMongo**: For MongoDB database operations
- **Requests**: For API calls to INTERPOL endpoints
- **JSON**: For processing API response data

## Database Structure

The MongoDB database will look like this:

![MongoDB Database Structure](database_structure.jpg)

**Database Details:**
- **Database Name**: IRN_DB
- **Collections**: 
  - `profiles` - Contains 1,347 documents with scraped red notice data
  - `checkpoint` - Stores pagination state for crash recovery
- **Storage Size**: 288KB
- **Total Documents**: 1,347
