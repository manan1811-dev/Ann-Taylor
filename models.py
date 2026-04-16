from pydantic import BaseModel, HttpUrl, Field
from typing import List, Dict


class Variant(BaseModel):
    sku: str
    color: str
    size: str
    price: float


class Product(BaseModel):
    name: str
    brand: str
    suggestedGender: str
    price: str 
    selected_size: str
    all_size: List[str]
    material: str
    images: List[HttpUrl]
    page_url: HttpUrl
    description: str
    product_details: Dict[str, str]
    reviews: str
    rating: str
    variants: List[Variant]