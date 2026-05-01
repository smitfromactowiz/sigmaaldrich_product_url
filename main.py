import json
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

from request_pagedata import getPageData, extractJsonData, getPerPageJsonDataFromApi
from db import insert_product_data, mydb

BaseUrl = "https://www.sigmaaldrich.com"
newBaseUrl = "https://www.sigmaaldrich.com/GB/en/product"

ErrorList = []
ErrorListData = []
AllNavItems = []

# ------------------ THREAD SAFE COUNTER ------------------
counter_lock = Lock()
i = 0


# ------------------ FIND KEY RECURSIVELY ------------------
def find_key(data, target):
    if isinstance(data, dict):
        for k, v in data.items():
            if k == target:
                return v
            result = find_key(v, target)
            if result:
                return result
    elif isinstance(data, list):
        for item in data:
            result = find_key(item, target)
            if result:
                return result
    return None


# ------------------ EXTRACT NAV LINKS ------------------
def process(row):
    try:
        jsondata = extractJsonData(row)
        if not jsondata:
            ErrorList.append(f"Json not found: {row}")
            return

        apollo = jsondata.get("props", {}).get("apolloState", {}).get("ROOT_QUERY", {})
        topNav = apollo.get("aemHeaderFooter", {}).get("header", {}).get("topnav", [])

        for nav in topNav:
            if nav.get("title") != "Products":
                continue

            main_list = []

            for item in nav.get("items", []):
                sub_list = []

                for child in item.get("childrens", []):
                    nested_list = []

                    for nest in child.get("childrens", []):
                        nested_list.append({
                            "title": nest.get("title"),
                            "url": urljoin(BaseUrl, nest.get("url"))
                        })

                    sub_list.append({
                        "title": child.get("title"),
                        "url": urljoin(BaseUrl, child.get("url")),
                        "childs": nested_list
                    })

                main_list.append({
                    "title": item.get("title"),
                    "url": urljoin(BaseUrl, item.get("url")),
                    "childs": sub_list
                })

            AllNavItems.append({
                "title": nav.get("title"),
                "items": main_list
            })

            break  # stop after Products

    except Exception as e:
        ErrorList.append(f"{row} -> {e}")


# ------------------ API EXTRACTION ------------------
def ExtractUrlFromApi(page, key, details):
    global i
    try:
        apijsondata = getPerPageJsonDataFromApi("https://www.sigmaaldrich.com/api", page, key)

        results = apijsondata.get("data", {}).get("getProductSearchResults", {})
        items = results.get("items", [])

        for item in items:
            brand = item.get("brand", {}).get("key", "").lower()
            productKey = item.get("productKey")

            if not brand or not productKey:
                continue

            with counter_lock:
                i += 1
                print(i)

            newurl = f"{newBaseUrl}/{brand}/{productKey}"
            print(newurl)

            data = {
                **details,
                "title": item.get("name"),
                "url": newurl
            }

            insert_product_data(data)

    except Exception as e:
        ErrorListData.append(f"API Page {page} -> {e}")


# ------------------ MAIN PRODUCT EXTRACTION ------------------
def extractProductData(url, mainCategory, subCategory="", product=""):
    try:
        jsondata = extractJsonData(url)
        if not jsondata:
            return

        facet = find_key(jsondata, "facet_web_product_area")
        if not facet:
            return

        details = {
            "mainCategory": mainCategory,
            "subCategory": subCategory,
            "product": product
        }

        apijson = getPerPageJsonDataFromApi("https://www.sigmaaldrich.com/api", 1, facet)
        results = apijson.get("data", {}).get("getProductSearchResults", {})
        lastPage = int(results.get("metadata", {}).get("numPages", 1))

        print(f"Total Pages: {lastPage} | URL: {url}")

        # THREADING FOR SPEED
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [
                executor.submit(ExtractUrlFromApi, page, facet, details)
                for page in range(1, lastPage + 1)
            ]

            for f in futures:
                f.result()

    except Exception as e:
        ErrorListData.append(f"{url} -> {e}")


# ------------------ LOAD NAV LINKS ------------------
fetchLinks = []
with open("NavItemLink.json", "r", encoding="utf-8") as f:
    fetchLinks = json.load(f)


# ------------------ MAIN LOOP ------------------
if fetchLinks:
    for category in fetchLinks[0].get("items", []):
        for subCategory in category.get("childs", []) or [category]:
            for product in subCategory.get("childs", []) or [subCategory]:

                extractProductData(
                    product.get("url"),
                    category.get("title"),
                    subCategory.get("title"),
                    product.get("title")
                )

    mydb.commit()


# ------------------ SAVE ERRORS ------------------
if ErrorList:
    with open("ErrorList.json", "w", encoding="utf-8") as f:
        json.dump(ErrorList, f, indent=2)

if ErrorListData:
    with open("ErrorListData.json", "w", encoding="utf-8") as f:
        json.dump(ErrorListData, f, indent=2)