from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Todos(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTodos(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTodos(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTodosId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTodosIdQueryParams(BaseModel):
    """Query parameter validation for get_todos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTodosIdQueryParams(BaseModel):
    """Query parameter validation for delete_todos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
