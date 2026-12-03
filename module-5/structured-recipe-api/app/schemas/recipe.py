from pydantic import BaseModel

class RecipeCreate(BaseModel):
    """Schema for creating a new recipe"""
    title: str
    cuisine: str
    servings: int
    ingredients: list[str]

class RecipeResponse(BaseModel):
    """Response schema for a recipe"""
    id: int
    title: str
    cuisine: str
    servings: int
    ingredients: list[str]