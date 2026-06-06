import pandas as pd
# Use lower case for PM2.5 to match column names in code easily
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection configuration
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "sales_analytics")

def setup_database():
    conn_str = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    try:
        engine = create_engine(conn_str)
        
        # Path to the pollution data
        # Using the relative path from the user's home directory if needed, 
        # but here we can assume the provided path or common Downloads path.
        home = os.path.expanduser("~")
        csv_path = os.path.join(home, 'Downloads', 'POLLUTION DATA.csv')
        
        if not os.path.exists(csv_path):
            print(f"Data file not found at {csv_path}")
            return
            
        df = pd.read_csv(csv_path)
        
        # Clean column names (replace . with _ and lower case)
        df.columns = [c.lower().replace('.', '') for c in df.columns]
        
        # Convert last_update to datetime
        df['last_update'] = pd.to_datetime(df['last_update'], dayfirst=True)
        
        # Insert data into PostgreSQL
        df.to_sql('pollution', engine, if_exists='replace', index=False)
        print(f"Successfully loaded {len(df)} records into the 'pollution' table in {DB_NAME}.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    setup_database()
