from request import *
from lxml import html
import json
from models import Product
url="https://www.anntaylor.com/clothing/tops-and-blouses/cata000010/camp-shirt/436744.html?dwvar_436744_color=1362&priceSort=DES"

data=request(url)
all_data=html.fromstring(data)

tree=all_data.xpath("//script[@type='application/ld+json' and contains(text(), 'ProductGroup')]/text()")[0]
json_txt=json.loads(tree)

pro_name=json_txt.get('name')
pro_des=json_txt.get('description')
page_url=json_txt.get('url')
brand=json_txt.get('brand').get('name')
material=json_txt.get('material')
suggestedGender=json_txt.get('audience').get('suggestedGender')

variants = [
    {
        'sku': v.get('sku'),
        'color': v.get('color'),
        'size': v.get('size'),
        'price': v.get('offers', {}).get('price')
    }
    for v in json_txt.get('hasVariant', [])
]

price=all_data.xpath("string(//span[contains(@class,'price-digit esw-general-price bfx-price')]/text())")
img=all_data.xpath("//div[@class='carousel-item-a product-main main-image']/img/@src")
selected_size=all_data.xpath("string(//span[@class='pl-1 ds-h6 selectedFitType']/text())").strip()
all_size=all_data.xpath("//div[@class='productFitSets ds-size-type-swatches']/a/text()")

product_details = {}
rows = all_data.xpath("//table[@class='pdp-details ds-pdp-details']//tr")

for row in rows:
    key = row.xpath("string(.//h2/text())").strip()
    value = row.xpath(".//td[@class='ds-product-detail-des']//text()")

    if key:
        value = " ".join(v.strip() for v in value if v.strip())
        product_details[key] = value

reviews=all_data.xpath("string(//div[@class='pdp-review-section-sub-left']/span/text())")
rating=all_data.xpath("string(//div[@class='ratings pull-right']/span/text())")

output={
    'name':pro_name,
    'brand':brand,
    'suggestedGender':suggestedGender,
    'price':price,
    'selected_size':selected_size,
    'all_size':all_size,
    'material':material,
    'images':img,
    'page_url':page_url,
    'description':pro_des,
    'product_details':product_details,
    'reviews':reviews,
    'rating':rating,
    'variants':variants
}

try:
    validate=Product(**output)
    with open('output.json','w',encoding='utf-8') as f:
        json.dump(output,f,indent=4,ensure_ascii=False)
    print("Data Is Validated!!!")
except Exception as e:
    print("Error In Validation:",e)

