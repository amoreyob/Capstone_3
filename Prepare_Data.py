"""Build the monthly South sales model inputs directly from the two course files."""

import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

from openpyxl import load_workbook

STATES = ("Florida", "South Carolina", "Texas")
STATE_NAMES = {key.casefold(): value for key, value in
               zip(("FL", "SC", "TX", *STATES), (*STATES, *STATES))}
CENT = Decimal("0.01")


def title_key(value):
    decomposed = unicodedata.normalize("NFKD", value).casefold()
    return "".join(char for char in decomposed if char.isalnum())


def read_authors(path):
    authors = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = re.fullmatch(r"\s*\d+\.\s+\*(.+)\*\s+by\s+(.+?)\s*", line)
        if match:
            key = title_key(match[1])
            assert key not in authors, match[1]
            authors[key] = match[2]
    return authors


def write_csv(folder, name, header, rows):
    with (folder / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def prepare(workbook_path, books_path, output):
    workbook = load_workbook(workbook_path, read_only=True, data_only=True)
    authors = read_authors(books_path)
    stores = {}
    for city, state, store_id in workbook["Store Locations"].iter_rows(min_row=2, values_only=True):
        if store_id is not None:
            assert store_id not in stores, (store_id, city)
            stores[store_id] = STATE_NAMES.get(str(state).strip().casefold())

    products = {}
    missing_authors = []
    for code, title, category, subcategory in workbook["Products"].iter_rows(min_row=2, values_only=True):
        if code is None:
            continue
        code = str(code).strip().upper()
        assert code not in products, code
        clean_title = str(title).strip()
        clean_category = str(category).strip()
        author = authors.get(title_key(clean_title), "")
        is_general = bool(author) and clean_category == "Books (General)"
        if clean_category == "Books (General)" and str(subcategory).strip() in {"Fiction", "Non-Fiction"} and not author:
            missing_authors.append(clean_title)
        products[code] = (clean_title, clean_category, str(subcategory or "").strip(), author if is_general else "", is_general)

    sales = defaultdict(lambda: [0, 0])
    audit = Counter({"Book list entries": len(authors), "Products with non-textbook author match": sum(row[-1] for row in products.values())})
    for tab, channel in (("Store Sales", "In-store"), ("Online Sales", "Online")):
        for row in workbook[tab].iter_rows(min_row=2, values_only=True):
            if all(value is None for value in row):
                continue
            audit[f"{tab} source rows"] += 1
            if channel == "In-store":
                transaction_date, store_id, code, source_category, value = row
                if store_id not in stores:
                    audit["Unmapped store ID rows outside confirmed scope"] += 1
                state = stores.get(store_id)
            else:
                year, month, day, code, value, shipping_state = row
                state = STATE_NAMES.get(str(shipping_state).strip().casefold())
                source_category = None
                if state is not None:
                    transaction_date = date(int(year), int(month), int(day))
            if state is None:
                continue
            assert isinstance(transaction_date, (date, datetime)), row
            assert value is not None, row
            code = str(code).strip().upper()
            assert code in products, row
            if source_category is not None and str(source_category).strip() != products[code][1]:
                audit["In-store rows with category different from product master"] += 1
            month_start = transaction_date.replace(day=1)
            key = (month_start.strftime("%Y-%m"), state, channel, code)
            cents = round(Decimal(str(value)).quantize(CENT) * 100)
            sales[key][0] += cents
            sales[key][1] += 1
            audit[f"{tab} South rows used"] += 1
            audit[f"{tab} South sales cents"] += cents
            audit["Negative sales rows" if cents < 0 else "Zero sales rows"] += cents <= 0
    workbook.close()

    output.mkdir(parents=True, exist_ok=True)
    write_csv(output, "Sales", ["Month", "State", "Channel", "Product ID", "Sales Cents", "Sales Rows"],
              ((*key, *value) for key, value in sorted(sales.items())))
    write_csv(output, "Products", ["Product ID", "Book or Product", "Category", "Subcategory", "Author", "General Book"],
              ((code, *meta) for code, meta in sorted(products.items())))
    write_csv(output, "Audit", ["Check", "Result"], sorted(audit.items()))
    print(f"{len(sales):,} monthly fact rows. Products by category: {Counter(row[1] for row in products.values())}")
    print(dict(audit))
    print("Unmatched catalog books:", missing_authors)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python Prepare_Data.py SALES_XLSX BOOK_LIST_TXT OUTPUT_FOLDER")
    prepare(*(Path(argument) for argument in sys.argv[1:]))
