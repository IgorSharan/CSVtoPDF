import argparse
import csv
import os
import webbrowser
from decimal import Decimal, InvalidOperation
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent


def read_products(path):
    rows = []
    with path.open(encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        if not {'product', 'price', 'qty'}.issubset(reader.fieldnames or []):
            raise ValueError('Required CSV columns: product, price, qty')
        for line, row in enumerate(reader, 2):
            try:
                product = row['product'].strip()
                price = Decimal(row['price'])
                qty = int(row['qty'])
                if not product or not price.is_finite() or price < 0 or qty < 0:
                    raise ValueError()
                rows.append(dict(product=product, price=price, qty=qty, amount=price * qty))
            except (ValueError, InvalidOperation, TypeError, AttributeError) as exc:
                raise ValueError(f'Invalid CSV row: {line}') from exc
    if not rows:
        raise ValueError('CSV is empty')
    return rows


def render_html(rows, template):
    env = Environment(loader=FileSystemLoader(template.parent), autoescape=select_autoescape(['html']))
    env.filters['money'] = lambda value: f'{value:,.2f}'.replace(',', ' ').replace('.', ',')
    return env.get_template(template.name).render(rows=rows, total=sum(r['amount'] for r in rows))


def generate_pdf(html, output, chromium=None):
    output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chromium)
        try:
            page = browser.new_page()
            page.set_content(html)
            page.pdf(path=str(output), format='A4', print_background=True, prefer_css_page_size=True)
        finally:
            browser.close()


def main():
    parser = argparse.ArgumentParser(description='CSV to PDF report')
    parser.add_argument('--csv', type=Path, default=BASE / 'products.csv')
    parser.add_argument('--template', type=Path, default=BASE / 'template.html')
    parser.add_argument('--output', type=Path, default=BASE / 'output' / 'report.pdf')
    parser.add_argument('--chromium', help='Optional path to Chromium executable')
    parser.add_argument('--no-open', action='store_true')
    args = parser.parse_args()
    try:
        generate_pdf(render_html(read_products(args.csv), args.template), args.output, args.chromium)
        print(f'PDF: {args.output.resolve()}')
        if not args.no_open:
            if os.name == 'nt':
                os.startfile(str(args.output.resolve()))
            else:
                webbrowser.open(args.output.resolve().as_uri())
    except Exception as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
