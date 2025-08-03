# SEBI Enforcement Orders Data Scraper

This project helps to scrape and analyze data from SEBI (Securities and Exchange Board of India) enforcement orders and regulatory documents.

## Project Structure

In this project:
- **main.py** - is the main file that handles the scraping process and pagination
- **data_scraper.py** - is used to scrape PDF content from individual enforcement order links
- **text_processing.py** - processes and cleans the extracted text, performs NLP analysis for entity extraction
- **data.py** - contains the Pydantic class Data which validates the scraped and processed data
- **ABSA.py** - performs Aspect-Based Sentiment Analysis on the extracted text
- **readme.md** - is the readme file of this project
- **requirements.txt** - contains the required packages to run this project
- **texts/** - directory to store extracted text files from PDFs

## How it works

In the main.py file, the scraper will:
1. Open the SEBI enforcement orders page (https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=2&ssid=9&smid=6)
2. Skip the first 424 pages to focus on extracting the data from 425 to 435 pages.
3. Extract PDF URLs from each page
4. Download and extract text content from each PDF document
5. Process the text using NLP techniques to extract:
   - Names of entities (persons/organizations)
   - PAN (Permanent Account Numbers)
   - CIN (Corporate Identification Numbers)
   - Organization details
   - Addresses
   - Aspect based Sentiment analysis of the content
7. Store structured data in MongoDB

## NLP Processing Features

The project includes advanced text processing capabilities:
- **spaCy NLP**: For named entity recognition and text analysis
- **Sentiment Analysis**: Aspect-based sentiment analysis using DeBERTa-v3-base transformer model (yangheng/deberta-v3-base-absa-v1.1) with Hugging Face pipeline for precise sentiment classification
- **Regex Pattern Matching**: For extracting PAN, CIN, and other structured data
- **Text Cleaning**: Removes page numbers, formatting artifacts, and cleans extracted text

## Data Storage

The data is validated using Pydantic and stored in MongoDB:
- **Database**: SEBI_DB
- **Collection**: "profiles" - stores the processed enforcement order data
- **Checkpoint Collection**: "checkpoint" - stores the last processed page for crash recovery

## Installation

Create a virtual environment by running the command `python -m venv env` and then activate it and install the required packages using the `requirements.txt` file.

To run this project, you need to have Python installed on your machine. You also need to install the required packages listed in the `requirements.txt` file.

1. Install the required packages:
```
pip install -r requirements.txt
```

2. Download the spaCy English model:
```
python -m spacy download en_core_web_sm
```

3. Create a `.env` file in the project root and add your MongoDB URI:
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
- **spaCy**: For natural language processing and entity recognition
- **Pydantic**: For data validation and modeling
- **PyMongo**: For MongoDB database operations
- **Transformers**: For DeBERTa model and sentiment analysis
- **Regex**: For pattern matching and text extraction

## Database Structure

The MongoDB database will look like this:

![MongoDB Database Structure](database_structure.jpg)

**Database Details:**
- **Database Name**: SEBI_DB
- **Collections**: 
  - `profiles` - Contains 250 documents with processed enforcement order data
  - `checkpoint` - Stores pagination state for crash recovery
- **Storage Size**: 108KB
- **Logical Data Size**: 133.73KB
- **Total Documents**: 250
- **Sample Data Structure**: Shows extracted Name arrays, PAN arrays, and other structured data from PDF processing
