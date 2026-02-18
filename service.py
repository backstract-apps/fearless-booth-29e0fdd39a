from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_meal_plans(request: Request, db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_ingredients(request: Request, db: Session):

    query = db.query(models.Ingredients)

    ingredients_all = query.all()
    ingredients_all = (
        [new_data.to_dict() for new_data in ingredients_all]
        if ingredients_all
        else ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_all": ingredients_all},
    }
    return res


async def put_meal_plans_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMealPlansId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    meal_type: str = raw_data.meal_type
    is_consumed: Union[int, float] = raw_data.is_consumed

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "is_consumed": is_consumed,
            "scheduled_at_dt": scheduled_at_dt,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()

        # db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def get_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def get_ingredients_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))

    ingredients_one = query.first()

    ingredients_one = (
        (
            ingredients_one.to_dict()
            if hasattr(ingredients_one, "to_dict")
            else vars(ingredients_one)
        )
        if ingredients_one
        else ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_one": ingredients_one},
    }
    return res


async def put_weight_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWeightLogsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    weight_value: float = raw_data.weight_value
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))
    weight_logs_edited_record = query.first()

    if weight_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "logged_at_dt": logged_at_dt,
            "weight_value": weight_value,
        }.items():
            setattr(weight_logs_edited_record, key, value)

        db.commit()

        # db.refresh(weight_logs_edited_record)

        weight_logs_edited_record = (
            weight_logs_edited_record.to_dict()
            if hasattr(weight_logs_edited_record, "to_dict")
            else vars(weight_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_edited_record": weight_logs_edited_record},
    }
    return res


async def post_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipes,
):
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    calories: Union[int, float] = raw_data.calories
    protein_grams: float = raw_data.protein_grams
    carbs_grams: float = raw_data.carbs_grams

    record_to_be_added = {
        "title": title,
        "calories": calories,
        "carbs_grams": carbs_grams,
        "instructions": instructions,
        "protein_grams": protein_grams,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def get_weight_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))

    weight_logs_one = query.first()

    weight_logs_one = (
        (
            weight_logs_one.to_dict()
            if hasattr(weight_logs_one, "to_dict")
            else vars(weight_logs_one)
        )
        if weight_logs_one
        else weight_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_one": weight_logs_one},
    }
    return res


async def delete_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def post_meal_plans(
    request: Request,
    db: Session,
    raw_data: schemas.PostMealPlans,
):
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    meal_type: str = raw_data.meal_type
    is_consumed: Union[int, float] = raw_data.is_consumed

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "is_consumed": is_consumed,
        "scheduled_at_dt": scheduled_at_dt,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    # db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def put_ingredients_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIngredientsId,
):
    id: Union[int, float] = raw_data.id
    recipe_id: Union[int, float] = raw_data.recipe_id
    name: str = raw_data.name
    amount: float = raw_data.amount
    unit: str = raw_data.unit

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))
    ingredients_edited_record = query.first()

    if ingredients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "unit": unit,
            "amount": amount,
            "recipe_id": recipe_id,
        }.items():
            setattr(ingredients_edited_record, key, value)

        db.commit()

        # db.refresh(ingredients_edited_record)

        ingredients_edited_record = (
            ingredients_edited_record.to_dict()
            if hasattr(ingredients_edited_record, "to_dict")
            else vars(ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_edited_record": ingredients_edited_record},
    }
    return res


async def delete_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def post_ingredients(
    request: Request,
    db: Session,
    raw_data: schemas.PostIngredients,
):
    recipe_id: Union[int, float] = raw_data.recipe_id
    name: str = raw_data.name
    amount: float = raw_data.amount
    unit: str = raw_data.unit

    record_to_be_added = {
        "name": name,
        "unit": unit,
        "amount": amount,
        "recipe_id": recipe_id,
    }
    new_ingredients = models.Ingredients(**record_to_be_added)
    db.add(new_ingredients)
    db.commit()
    # db.refresh(new_ingredients)
    ingredients_inserted_record = new_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_inserted_record": ingredients_inserted_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_recipes(request: Request, db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_weight_logs(request: Request, db: Session):

    query = db.query(models.WeightLogs)

    weight_logs_all = query.all()
    weight_logs_all = (
        [new_data.to_dict() for new_data in weight_logs_all]
        if weight_logs_all
        else weight_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_all": weight_logs_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    goal: str = raw_data.goal
    daily_calories: Union[int, float] = raw_data.daily_calories
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "goal": goal,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "daily_calories": daily_calories,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_ingredients_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Ingredients)
    query = query.filter(and_(models.Ingredients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ingredients_deleted = record_to_delete.to_dict()
    else:
        ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ingredients_deleted": ingredients_deleted},
    }
    return res


async def post_weight_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostWeightLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    weight_value: float = raw_data.weight_value
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "logged_at_dt": logged_at_dt,
        "weight_value": weight_value,
    }
    new_weight_logs = models.WeightLogs(**record_to_be_added)
    db.add(new_weight_logs)
    db.commit()
    # db.refresh(new_weight_logs)
    weight_logs_inserted_record = new_weight_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_inserted_record": weight_logs_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    goal: str = raw_data.goal
    daily_calories: Union[int, float] = raw_data.daily_calories
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "goal": goal,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "daily_calories": daily_calories,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_recipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipesId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    instructions: str = raw_data.instructions
    calories: Union[int, float] = raw_data.calories
    protein_grams: float = raw_data.protein_grams
    carbs_grams: float = raw_data.carbs_grams

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "calories": calories,
            "carbs_grams": carbs_grams,
            "instructions": instructions,
            "protein_grams": protein_grams,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_weight_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WeightLogs)
    query = query.filter(and_(models.WeightLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        weight_logs_deleted = record_to_delete.to_dict()
    else:
        weight_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weight_logs_deleted": weight_logs_deleted},
    }
    return res
