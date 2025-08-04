import pandas as pd
from collections import defaultdict
import argparse
import re

def normalize_name(name):
    """Normalize customer name: lowercase, remove non-alphanum."""
    name = name.lower()
    name = re.sub(r'[^a-z0-9]', '', name)
    return name if name else "empty_customer_name"

def type_summary_only(file_path):
    try:
        df = pd.read_excel(file_path)

        type_customers = defaultdict(set)
        all_customers = set()

        for idx, row in df.iterrows():
            try:
                raw_name = str(row.get('Customer', '')).strip()
                raw_circuit_id = str(row.get('Circuit ID', '')).strip()
                
                if raw_name.lower() in ['nan', 'none', '', 'null']:
                    raw_name = "Empty_Customer_NAME"

                if raw_circuit_id.lower() in ['nan', 'none', '', 'null']:
                    continue

                normalized_name = normalize_name(raw_name)
                all_customers.add(normalized_name)

                fifth_char = raw_circuit_id[4] if len(raw_circuit_id) >= 5 else 'N/A'
                type_customers[fifth_char].add(normalized_name)

            except Exception:
                continue

        # TOTAL UNIQUE CUSTOMERS
        print(f"=== IMPACT SUMMARY ===")
        print(f"Total Unique Customers: {len(all_customers)}")

        # TYPE SUMMARY
        for type_char in sorted(type_customers.keys()):
            customers = sorted(list(type_customers[type_char]))
            count = len(customers)
            print(f"\nType '{type_char}': {count} customers")
            print(f"Customers: {', '.join(customers)}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize customer types from Excel.")
    parser.add_argument("file_path", help="Path to the Excel file")
    args = parser.parse_args()
    type_summary_only(args.file_path)
