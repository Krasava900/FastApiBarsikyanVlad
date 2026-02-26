from fastapi import APIRouter, Query

router = APIRouter(prefix="/products", tags=["products"])

products = [
    {
        "id": 1,
        "name": "Nike Air Max",
        "size": 42,
        "price": 120
    },
    {
        "id": 2,
        "name": "Adidas Superstar",
        "size": 41,
        "price": 95
    },
    {
        "id": 3,
        "name": "Puma RS-X",
        "size": 43,
        "price": 110
    },
    {
        "id": 4,
        "name": "Reebok Classic",
        "size": 42,
        "price": 85
    },
    {
        "id": 5,
        "name": "New Balance 574",
        "size": 44,
        "price": 130
    }
]

@router.get("/")
async def get_products(sorting: str | None = Query(None)):
    result = products.copy()

    if sorting == "asc":
        result = sorted(result, key=lambda x: x["name"])
    elif sorting == "desc":
        result = sorted(result, key=lambda x: x["name"], reverse=True)

    return {
        "products": result,
        "total": len(result)
    }

@router.post("/")
async def create_product(product: dict):
    new_id = max(p["id"] for p in products) + 1 if products else 1
    product["id"] = new_id

    products.append(product)

    return {
        "message": "Товар успешно добавлен",
        "product": product
    }