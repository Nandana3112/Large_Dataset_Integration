# Large Dataset Integration

## Overview

**Large Dataset Integration** is a modular ETL (Extract, Transform, Load) pipeline designed to automate the integration, cleaning, and centralization of data from multiple sources, specifically Excel and CSV files. The project extracts raw data, applies configurable cleaning and transformation steps (such as standardizing columns, removing duplicates, handling missing values, and correcting formatting issues), and then loads the cleaned dataset into both a SQLite database and an updated Excel file for easy analysis and reporting.

## Features

- **Extraction:** Load data from multiple Excel and CSV sources.
- **Transformation:** Standardize columns, remove hidden characters and whitespace, handle missing values, drop duplicates, and apply custom validation.
- **Loading:** Save cleaned data to a SQLite database and export to an Excel file.
- **Configuration:** Flexible setup via `config.yaml` for paths and database connections.
- **Modular Design:** Separate scripts for extraction, transformation, validation, and loading for easy maintenance and extension.
- **Validation:** Generate basic data quality reports during the ETL process.

## Project Structure

```plaintext
large-dataset-integration/
├── data/
│   ├── source1.xlsx         # Excel data source
│   ├── source2.csv          # CSV data source
│   └── output/
│       ├── integrated.db    # Output SQLite database
│       └── cleaned.xlsx     # Output cleaned Excel file
├── etl/
│   ├── extract.py           # Data extraction logic
│   ├── transform.py         # Data cleaning and transformation logic
│   ├── validate.py          # Data validation and reporting logic
│   ├── load.py              # Data loading logic
│   └── main.py              # Main ETL pipeline script
├── sql/
│   └── schema.sql           # SQL table schema for the database
├── config.yaml              # Configuration file for paths and settings
├── req.txt                  # Python dependencies
└── README.md                # Project documentation
```

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Nandana3112/Large_Dataset_Integration.git
cd Large_Dataset_Integration
```

### 2. Install Dependencies

Make sure you have Python 3.x installed. Install required packages using:

```bash
pip install -r req.txt
```

### 3. Configure Paths

Edit `config.yaml` to set correct source and output file paths, and database connection string. Example:

```yaml
database:
  connection_string: "sqlite:///data/output/integrated.db"
output:
  cleaned_excel: "data/output/cleaned.xlsx"
```

### 4. Add Data Sources

Place your Excel and CSV files in the `data/` directory.

### 5. Run the ETL Pipeline

From the project root, run:

```bash
python etl/main.py
```

## Usage

- The pipeline will extract raw data, clean and validate it, and load results into `data/output/cleaned.xlsx` and `data/output/integrated.db`.
- Check the output files for the integrated and cleaned dataset.

## Customization

- **Add new data sources** by updating `config.yaml` and modifying extraction logic in `extract.py`.
- **Change cleaning rules** in `transform.py` to suit your data requirements.
- **Review or extend validation** in `validate.py`.

## Contributing

Pull requests and suggestions are welcome! For major changes, please open an issue first to discuss what you would like to change.


## Author

[Nandana3112](https://github.com/Nandana3112)
