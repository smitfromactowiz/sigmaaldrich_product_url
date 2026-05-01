import gzip
import hashlib
import mysql.connector
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from request_pagedata import getPageData
import sys
import os

# 🔹 Config
MAX_WORKERS = 10
SAVE_DIR = "pages/"
# os.makedirs(SAVE_DIR, exist_ok=True)

# 🔹 CLI args
LIMIT = 2000
OFFSET = int(sys.argv[1]) if len(sys.argv) > 1 else 0
print("OFFSET:", OFFSET)

# 🔹 Main DB (ONLY for fetching)
main_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="sigmaaldrich"
)
main_cursor = main_db.cursor(dictionary=True)

main_cursor.execute(f"""
    SELECT id, product_url 
    FROM 10k_url 
    where id = 2071
""")
rows = main_cursor.fetchall()

print(f"Total rows fetched: {len(rows)}")


# 🔹 Filename generator
def generate_filename(url):
    return hashlib.md5(url.encode()).hexdigest() + ".html.gz"


# 🔹 Worker function
def process_url(row):
    url_id = row["id"]
    url = row["product_url"]
    filename = generate_filename(url)

    file_path = f"{SAVE_DIR}{filename}"

    # 🔹 Skip if already exists
    if os.path.exists(file_path):
        return f"Skipped: {filename}"

    try:
        res = getPageData(url)

        if res.status_code == 200:
            # Save gzip
            with gzip.open(file_path, "wb") as f:
                f.write(res.content)

            # 🔹 NEW DB connection per thread (IMPORTANT)
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="actowiz",
                database="sigmaaldrich"
            )
            cursor = db.cursor()

            cursor.execute("""
                INSERT INTO page_storage(url_id, url, filename, status_code, created_at)
                VALUES (%s, %s, %s, %s, %s)
            """, (url_id, url, filename, res.status_code, datetime.now()))

            db.commit()
            cursor.close()
            db.close()

            return f"Saved: {filename}"

        else:
            return f"Failed: {url} - {res.status_code}"

    except Exception as e:
        return f"Error: {url} - {e}"


# 🔹 Run threads
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    futures = [executor.submit(process_url, row) for row in rows]

    for future in as_completed(futures):
        print(future.result())