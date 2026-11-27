
import os
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

# --------------------------------------------------
# PETROLEUM FLEET MANAGEMENT CLOUD DATABASE
# --------------------------------------------------

PROJECT_FOLDER = Path(__file__).resolve().parent

EXCEL_FILE = PROJECT_FOLDER / "Petroleum_tanker_logistics.xlsx"

TABLE_NAME = "fleet_trips"

# Load environment variables
load_dotenv(PROJECT_FOLDER / ".env")


# --------------------------------------------------
# 1. CONNECT TO SUPABASE
# --------------------------------------------------

def connect_database():

    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if not url or not key:
        raise ValueError(
            "Please configure your Supabase URL and key in .env"
        )

    client = create_client(url, key)

    print("Successfully connected to Supabase!")

    return client


# --------------------------------------------------
# 2. READ EXCEL DATA
# --------------------------------------------------

def load_excel_data():

    if not EXCEL_FILE.exists():
        raise FileNotFoundError(
            f"Excel file not found: {EXCEL_FILE}"
        )

    excel = pd.ExcelFile(EXCEL_FILE)

    print("\nAvailable Excel sheets:")
    print(excel.sheet_names)

    # Read the first worksheet
    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name=excel.sheet_names[0]
    )

    # Clean column names
    df.columns = df.columns.astype(str).str.strip()

    print("\nExcel data loaded successfully!")
    print("Total records:", len(df))

    return df


# --------------------------------------------------
# 3. PREPARE DATA FOR DATABASE
# --------------------------------------------------

def prepare_data(df):

    column_mapping = {
        "Trip ID": "trip_id",
        "Driver ID": "driver_id",
        "Driver Name": "driver_name",
        "Truck ID": "truck_id",
        "Truck Registration Number":
            "truck_registration_number",
        "Truck Capacity (Litres)": "truck_capacity_litres",
        "Product": "product",
        "Loading Depot": "loading_depot",
        "Destination": "destination",
        "Loading Date": "loading_date",
        "Quantity Loaded (Litres)": "quantity_loaded_litres",
        "Quantity Delivered (Litres)": "quantity_delivered_litres",
        "Shortage (Litres)": "shortage_litres",
        "Distance (km)": "distance_km",
        "Fuel Used (Litres)": "fuel_used_litres",
        "Transport Fee (NGN)": "transport_fee_ngn",
        "Trip Status": "trip_status",
        "Payment Status": "payment_status"
    }

    missing = [
        col for col in column_mapping
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing Excel columns: {missing}"
        )

    df = df[list(column_mapping)].copy()

    df = df.rename(columns=column_mapping)

    df["loading_date"] = pd.to_datetime(
        df["loading_date"],
        errors="coerce"
    ).dt.strftime("%Y-%m-%d")

    df = df.astype(object).where(pd.notna(df), None)

    return df.to_dict(orient="records")


# --------------------------------------------------
# 4. UPLOAD DATA TO CLOUD DATABASE
# --------------------------------------------------

def upload_data(client, records):

    print("\nUploading fleet records...")

    batch_size = 100

    for start in range(0, len(records), batch_size):

        batch = records[start:start + batch_size]

        response = (
            client.table(TABLE_NAME)
            .upsert(batch, on_conflict="trip_id")
            .execute()
        )

        print(
            f"Processed {len(batch)} records."
        )

    print("\nData uploaded successfully!")


# --------------------------------------------------
# 5. RETRIEVE RECORDS
# --------------------------------------------------

def retrieve_data(client):

    print("\nRetrieving fleet records...")

    response = (
        client.table(TABLE_NAME)
        .select("*")
        .order("loading_date", desc=True)
        .execute()
    )

    records = response.data

    df = pd.DataFrame(records)

    print("\nFLEET DATABASE RECORDS")
    print(df.to_string(index=False))

    return df


# --------------------------------------------------
# 6. ANALYSE CLOUD DATABASE RECORDS
# --------------------------------------------------

def analyse_data(df):

    if df.empty:
        print("No records available for analysis.")
        return

    print("\n====================================")
    print("PETROLEUM FLEET MANAGEMENT REPORT")
    print("====================================")

    print("\nTotal Trip Records:")
    print(len(df))

    print("\nTotal Quantity Loaded:")
    print(
        f"{df['quantity_loaded_litres'].sum():,.0f} Litres"
    )

    print("\nTotal Quantity Delivered:")
    print(
        f"{df['quantity_delivered_litres'].sum():,.0f} Litres"
    )

    print("\nTotal Shortage:")
    print(
        f"{df['shortage_litres'].sum():,.0f} Litres"
    )

    print("\nTotal Transport Fees:")
    print(
        f"NGN {df['transport_fee_ngn'].sum():,.2f}"
    )

    print("\nTrips by Status:")

    print(
        df["trip_status"]
        .value_counts(dropna=False)
        .to_string()
    )

    print("\nPayment Status:")

    print(
        df["payment_status"]
        .value_counts(dropna=False)
        .to_string()
    )


# --------------------------------------------------
# 7. MAIN PROGRAM
# --------------------------------------------------

def main():

    try:

        print("PETROLEUM FLEET MANAGEMENT SYSTEM")
        print("----------------------------------")

        client = connect_database()

        excel_data = load_excel_data()

        records = prepare_data(excel_data)

        upload_data(client, records)

        cloud_data = retrieve_data(client)

        analyse_data(cloud_data)

        print("\nProgram completed successfully!")

    except Exception as error:

        print("\nERROR OCCURRED:")
        print(error)


if __name__ == "__main__":
    main()
