from fastapi import APIRouter, Depends
from database import db
from models.category import CategoryModel
from auth import verify_token

router = APIRouter()


@router.post("/")
async def create_category(
    category: CategoryModel,
    user=Depends(verify_token)
):

    existing_category = await db.categories.find_one({
        "slug": category.slug
    })

    if existing_category:
        return {
            "message": "Category already exists"
        }

    await db.categories.insert_one(
        category.dict()
    )

    return {
        "message": "Category Created Successfully"
    }


@router.get("/")
async def get_categories():

    categories = await db.categories.find().to_list(100)

    for category in categories:
        category["_id"] = str(category["_id"])

    return categories