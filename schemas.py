from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_grams: Optional[float]=None
    carbs_grams: Optional[float]=None


class ReadRecipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_grams: Optional[float]=None
    carbs_grams: Optional[float]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    scheduled_at_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    is_consumed: Optional[Union[int, float]]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    scheduled_at_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    is_consumed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[float]=None
    logged_at_dt: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[float]=None
    logged_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ingredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[float]=None
    unit: Optional[str]=None


class ReadIngredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True




class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    scheduled_at_dt: Optional[str]=None
    meal_type: Optional[str]=None
    is_consumed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_grams: Optional[Any]=None
    carbs_grams: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    scheduled_at_dt: Optional[str]=None
    meal_type: Optional[str]=None
    is_consumed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutIngredientsId(BaseModel):
    id: Union[int, float] = Field(...)
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostIngredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    daily_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    instructions: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_grams: Optional[Any]=None
    carbs_grams: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for get_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
