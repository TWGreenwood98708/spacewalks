# Spacewalks

Spacewalks is a python analysis tool for researches to generate visual and statistical summaries of NASAs extra-vehicular activity (EVA) dataset.

Spacewals contains the `eva_data_analysis.py` script which:

- Generates a CSV table of EVA summary statistics
- Generates a plot showing the cumulative duration of spacewalks over time

## Installation
## Installation

Clone the Spacewalks repository to your local machine using Git.
If you don't have Git installed, you can download it from the official Git website.

```bash
git clone https://github.com/your-repository-url/spacewalks.git
cd spacewalks
```

Create and activate a virtual environment with at least Python 3.12:

```bash
python -m venv venv_spacewalks
source venv_spacewalks/bin/activate      # macOS and Linux
source venv_spacewalks/Scripts/activate  # Windows
```

Install the necessary dependencies:

```bash
python -m pip install -r requirements.txt
```

To ensure everything is working correctly, run the tests using pytest.

```bash
python -m pytest
```

## Usage

To run an analysis using the `eva_data_analysis.py` script from the command line terminal,
launch the script using Python as follows:

```bash
python eva_data_analysis.py eva-data.json eva-data.csv
```

The first argument is path to the JSON data file.
The second argument is the path the CSV output file.
