markdown
# Comprehensive Management Platform for Agricultural Business Licenses in Abu Dhabi

## Overview
This repository provides a Python-based implementation of a comprehensive management platform for the Agricultural Business Licenses dataset in Abu Dhabi. The platform enables users to analyze, manage, and visualize agricultural and livestock business licenses effectively.

## Features
1. Access and analyze detailed data on agricultural business licenses.
2. Track license expiry dates and receive renewal reminders.
3. Visualize location-specific data through an interactive map.
4. Export data in multiple formats, including CSV and JSON.

## Prerequisites
- Python 3.7+
- Required libraries: pandas, geopandas, folium
- Dataset: `DL11-Agriculture_and_Fish_and_Animal_Wealth-Licenses-ADRA-OD-015-LAG.xlsx`
- Geographic data: `abu_dhabi_admin_boundaries.json`

## Installation
1. Clone this repository.
2. Install the required Python libraries:
   bash
   pip install pandas geopandas folium
   

## Usage
1. Place the dataset `DL11-Agriculture_and_Fish_and_Animal_Wealth-Licenses-ADRA-OD-015-LAG.xlsx` in the project directory.
2. Place the geographic data file `abu_dhabi_admin_boundaries.json` in the project directory.
3. Run the script:
   bash
   python manage_agriculture_licenses.py
   
4. The script will generate an HTML file named `agriculture_business_map.html` that visualizes the agricultural business licenses on a map.

## File Descriptions
- `manage_agriculture_licenses.py`: Main script for data analysis and visualization.
- `DL11-Agriculture_and_Fish_and_Animal_Wealth-Licenses-ADRA-OD-015-LAG.xlsx`: Dataset containing agricultural business licenses.
- `abu_dhabi_admin_boundaries.json`: Geographic data for Abu Dhabi.
- `agriculture_business_map.html`: Generated map visualizing license locations.

## Contributing
We welcome contributions to improve this platform. Please feel free to submit pull requests or open issues.

## License
This project is licensed under the [MIT License](LICENSE).
