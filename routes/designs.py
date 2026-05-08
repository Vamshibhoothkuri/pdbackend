from fastapi import APIRouter
from database import db
from models.design import DesignModel
from auth import verify_token
from fastapi import Depends
from bson import ObjectId

router = APIRouter()


@router.post("/")
async def create_design(
    design: DesignModel,
    user=Depends(verify_token)
):

    design_data = design.dict()

    await db.designs.insert_one(design_data)

    return {
        "message": "Design Added Successfully"
    }


@router.get("/")
async def get_designs():

    designs = await db.designs.find().to_list(100)

    for design in designs:
        design["_id"] = str(design["_id"])

    return designs


@router.get("/{slug}")
async def get_design(slug: str):

    design = await db.designs.find_one({
        "slug": slug
    })

    if not design:
        return {"message": "Design Not Found"}

    design["_id"] = str(design["_id"])

    return design


@router.get("/category/{category}")
async def get_by_category(category: str):

    designs = await db.designs.find({
        "category": category
    }).to_list(100)

    for design in designs:
        design["_id"] = str(design["_id"])

    return designs

@router.get("/section/{section}")
async def get_by_section(section: str):

    designs = await db.designs.find({
        "section": section
    }).to_list(100)

    for design in designs:
        design["_id"] = str(design["_id"])

    return designs


@router.get("/type/{type}")
async def get_by_type(type: str):

    designs = await db.designs.find({
        "type": type
    }).to_list(100)

    for design in designs:
        design["_id"] = str(design["_id"])

    return designs


@router.get("/browse/")
async def browse_designs(
    category: str = "",
    section: str = "",
    type: str = ""
):

    query = {}

    if category:
        query["category"] = category

    if section:
        query["section"] = section

    if type:
        query["type"] = type

    designs = await db.designs.find(query).to_list(100)

    for design in designs:
        design["_id"] = str(design["_id"])

    return designs


@router.put("/{id}")
async def update_design(
    id: str,
    design: DesignModel,
    user=Depends(verify_token)
):

    updated_data = design.dict()

    await db.designs.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_data}
    )

    return {
        "message": "Design Updated Successfully"
    }


@router.delete("/{id}")
async def delete_design(
    id: str,
    user=Depends(verify_token)
):

    await db.designs.delete_one({
        "_id": ObjectId(id)
    })

    return {
        "message": "Design Deleted Successfully"
    }