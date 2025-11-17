# PDF Table Extractor

## Overview
This project automatically extracts tables from PDF documents and converts them into structured CSV format for easier analysis and processing. It's designed to handle any PDF file containing tabular data.

## Features
- **PDF Table Extraction**: Extracts tables from PDF documents using advanced table detection
- **Title Extraction**: Automatically identifies and associates table titles
- **CSV Export**: Saves extracted data in CSV format for use in spreadsheets and data analysis tools
- **Batch Processing**: Process multiple PDF files in a single run
- **Output Organization**: Organized folder structure for extracted tables

## Project Structure
```
.
├── Test.py                          # Main extraction script
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── .gitignore                       # Git ignore rules
├── extracted_tables/                # Output directory for CSV files
│   ├── Table_1_Page1_Table1.csv
│   ├── Table_2_Page1_Table2.csv
│   └── ...
└── *.pdf                           # Input STM32 datasheets
    ├── stm32f031c4.pdf
    ├── stm32f303DS.pdf
    └── stm32l476je.pdf
```


## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup
1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage
```bash
python Test.py
```

### What it does:
1. Scans for PDF files in the current directory
2. Extracts all tables from each PDF
3. Extracts table titles/captions
4. Saves extracted data as CSV files in `extracted_tables/` folder
5. Displays progress in console

### Output
Extracted tables are saved with naming convention:
```
Table_{number}_{title}_Page{page_number}_Table{instance}.csv
```

Example:
- `Table_1_Page1_Table1.csv`
- `Table_11_Pin_definitions_Page26_Table2.csv`

## Technical Details

### Libraries Used
- **pdfplumber**: Advanced PDF table extraction and text processing
- **pandas**: Data manipulation and CSV handling
- **PyMuPDF (fitz)**: PDF processing capabilities

### Key Functions
- `extract_text_within_bbox()`: Extracts text from specific regions in PDF
- `get_table_bboxes()`: Identifies table locations on each page
- `extract_all_titles()`: Extracts table titles and captions
- `extract_titles_above_tables()`: Associates titles with tables
- `clear_previous_outputs()`: Cleans up old CSV files before processing

## Data Processing Workflow
1. **PDF Loading**: Reads PDF file using pdfplumber
2. **Table Detection**: Scans each page for table structures
3. **Title Extraction**: Finds table titles in the region above tables
4. **Data Extraction**: Converts table data into pandas DataFrames
5. **CSV Export**: Saves DataFrames as CSV files

## Output Format
Extracted CSV files contain:
- All data from the original PDF tables
- Properly formatted columns and rows
- Preserved table structure for analysis

## Troubleshooting

### Issue: "Permission Error" when deleting previous outputs
**Solution**: Close any open CSV files in Excel or other programs and try again

### Issue: Empty or incomplete tables extracted
**Solution**: Some complex tables might require manual verification. Check the original PDF to confirm extraction accuracy

### Issue: Missing table titles
**Solution**: Titles are extracted from text above tables. Ensure titles are in text format, not images

## Future Enhancements
- [ ] Support for scanned PDFs (OCR integration)
- [ ] Table header detection and preservation
- [ ] Data type inference for CSV columns
- [ ] JSON export format
- [ ] GUI interface for easier processing
- [ ] Batch processing with progress bar



## Use Cases
- **Technical Documentation**: Extract tables from hardware datasheets and technical specifications
- **Research Papers**: Convert tabular data from academic publications into structured formats
- **Financial Reports**: Extract tables from financial statements and reports
- **Reference Materials**: Process any PDF containing tabular data for analysis
- **Data Migration**: Convert PDF-based data into machine-readable CSV format


## Notes
- Original PDF files should be in the same directory as the script or specified in the code
- Extracted CSV files can be analyzed in Excel, Python, or other data analysis tools
- All extracted data maintains the structure and formatting from the original PDF
- Works best with text-based PDFs with clearly defined table structures

