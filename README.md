# Petroleum Fleet Management System

## Overview

The Petroleum Fleet Management System is a Python-based application designed to improve the management, monitoring, and analysis of petroleum tanker transportation operations. The software integrates Python with a Supabase cloud database to manage fleet trip records, monitor fuel usage, track petroleum deliveries, and analyse transportation performance. The main purpose of developing this software is to strengthen my skills in software development, data management, cloud database integration, and data analysis. I want to understand how software applications can connect to cloud-based databases to store, retrieve, and analyse business information efficiently. The application reads petroleum fleet logistics data from an Excel workbook, processes and prepares the records, and connects to a Supabase PostgreSQL database for cloud storage. It also retrieves stored records and generates reports that provide useful information about fleet operations.

### How to Use the Program

1. Install Python on your computer.
2. Clone or download this project repository.
3. Install the required dependencies using:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Place the Excel dataset (`Petroleum_tanker_logistics.xlsx`) in the project folder.
5. Configure your Supabase project URL and API key in a `.env` file.
6. Ensure that the Supabase database table and appropriate security policies are configured.
7. Run the application using:
   ```bash
   python cloud_database_fleet.py
   ```
8. The program reads the Excel records, prepares the data, uploads records to Supabase, retrieves database records, and generates a fleet management report.

## Cloud Database

The project uses **Supabase**, a cloud-based backend platform built around PostgreSQL, as its database solution. Supabase provides cloud database storage and an API that allows the Python application to communicate with the database. This integration makes it possible to store fleet transportation records remotely rather than relying only on local Excel files.

### Database Structure

The database contains a table named `fleet_trips` under the `public` schema. The table is designed to store 18 fields related to petroleum tanker transportation and fleet operations.

| Column Name | Description |
|---|---|
| trip_id | Unique trip identification |
| driver_id | Driver identification |
| driver_name | Name of the driver |
| truck_id | Truck identification |
| truck_registration_number | Truck registration number |
| truck_capacity_litres | Truck carrying capacity |
| product | Petroleum product transported |
| loading_depot | Location where the product is loaded |
| destination | Delivery destination |
| loading_date | Date of loading |
| quantity_loaded_litres | Quantity loaded |
| quantity_delivered_litres | Quantity delivered |
| shortage_litres | Difference between loaded and delivered quantity |
| distance_km | Distance travelled |
| fuel_used_litres | Fuel consumed during transportation |
| transport_fee_ngn | Transportation cost in Nigerian Naira |
| trip_status | Current trip status |
| payment_status | Payment status |


## Software Video demostration
Vdeo: https://www.loom.com/share/356074ff5b1d46a2a7ab31a9a1f82bf6

### Database Security

Row Level Security (RLS) is used to control access to the database. The current database configuration includes policies for authenticated users to:
- Insert fleet transportation records.
- View stored fleet records.
- Update existing fleet records.
The Python application uses environment variables to manage its Supabase connection credentials. API credentials are kept outside the main Python source code to improve security.

## Development Environment

The software was developed using the following tools and technologies:
### Development Tools
- **Visual Studio Code (VS Code):** Used to write, edit, debug, and execute Python code.
- **Python:** Used as the primary programming language.
- **Supabase:** Used for cloud database storage and management.
- **GitHub:** Used for project version control and source code hosting.
- **Microsoft Excel:** Used to store and organize the petroleum fleet logistics dataset.


### Programming Language and Libraries

The application was developed using Python. The following libraries are used:

| Library | Purpose |
|---|---|
| Pandas | Data cleaning, processing, and analysis |
| OpenPyXL | Reading Excel workbook data |
| Python-dotenv | Loading environment variables from the `.env` file |
| Supabase Python Client | Connecting Python to the Supabase cloud database |
| Matplotlib | Data visualization and graphical reporting |
| Pathlib | Managing project folders and file paths |

The application also uses Python's built-in `os` library to access environment variables.\

## Useful Websites
The following websites were helpful during the development of this project:
- [Python Official Documentation](https://docs.python.org/3/) - Python programming reference and learning resources.
- [Supabase Documentation](https://supabase.com/docs) - Guidance on cloud databases, PostgreSQL, API connections, and Row Level Security.
- [Pandas Documentation](https://pandas.pydata.org/docs/) - Data manipulation, cleaning, and analysis.
- [Matplotlib Documentation](https://matplotlib.org/stable/) - Data visualization and graphical reporting.
- [OpenPyXL Documentation](https://openpyxl.readthedocs.io/) - Working with Excel spreadsheets in Python.
- [Visual Studio Code](https://code.visualstudio.com/docs) - Development environment and programming tools.
- [GitHub Documentation](https://docs.github.com/) - Source code management and project documentation.

# Future Work

There are several improvements I would like to implement to make the Petroleum Fleet Management System more efficient and useful.
1. **Fleet Performance Dashboard:** Develop an interactive dashboard to display fleet performance, fuel consumption, delivery statistics, and transportation costs.
2. **Automated Data Validation:** Improve the application to detect missing records, duplicate trip IDs, and incorrect numerical values before uploading data.
3. **Advanced Data Visualization:** Use Matplotlib to create charts showing fuel consumption, delivery performance, petroleum shortages, and transportation expenses.
4. **Improved Database Security:** Implement secure user authentication and role-based access to ensure that only authorized users can access and modify fleet records.
5. **Automated Reporting:** Generate downloadable PDF and Excel reports containing fleet performance summaries and operational statistics.
6. **Real-Time Fleet Monitoring:** Explore integrating GPS tracking to monitor tanker locations and transportation progress.
7. **User Interface:** Develop a simple graphical interface to make the system easier for fleet managers and administrative personnel to use.


## Project Reflection

Developing this project has helped me improve my understanding of Python programming, data processing, cloud database management, and software integration. One of the most important things I learned was how to connect a Python application to a cloud-based PostgreSQL database and understand the importance of database security through Row Level Security. I also gained practical experience working with Excel datasets, cleaning data, organizing database records, and retrieving information for analysis. My long-term goal is to continue improving my software development and data analysis skills by building practical applications that solve real-world business and operational problems.

