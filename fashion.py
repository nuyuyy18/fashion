import requests
import pandas as pd
from bs4 import BeautifulSoup

def get(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException:
        return None

def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    products = []
    for product in soup.select("div.product-details"):
        name = product.select_one("h3.product-title")
        price = product.select_one("span.price")
        prices = price.text if price else ""

        p = product.find_all("p")

        products.append({
            "Name Product": name.text,
            "Price": prices,
            "Rating": p[0].text.replace("Rating: ⭐ ", ""),
            "Color": p[1].text.replace("Color: ", ""),
            "Size": p[2].text.replace("Size: ", "").replace("/ 5", ""),
            "Gender": p[3].text.replace("Gender: ", "")
        })
    return products

def main():
    urls = [f"https://fashion-studio.dicoding.dev/page{i}" if i > 1 else "https://fashion-studio.dicoding.dev/"
            for i in range(1, 51)]
    all_products = []
    total_pages = len(urls)

    for index, url in enumerate(urls, start=1):
        print(f"[{index}/{total_pages}] {url} ({index/total_pages*100:.2f}%)")
        html = get(url)
        if html:
            all_products.extend(parse(html))

    print(f"\n✅ Total produk terkumpul: {len(all_products)}")
    print(all_products)  
    return all_products

if __name__ == "__main__":
    fashion_shop = main()
    df = pd.DataFrame(fashion_shop)
    df.to_excel('fashion.xlsx', index=False)
    print("✅ Excel file saved: fashion.xlsx")
