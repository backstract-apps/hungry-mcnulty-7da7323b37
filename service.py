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
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def delete_users_id(db: Session, id: int):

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


async def get_todos_id(db: Session, id: int):

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))

    todos_one = query.first()

    todos_one = (
        (todos_one.to_dict() if hasattr(todos_one, "to_dict") else vars(todos_one))
        if todos_one
        else todos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_one": todos_one},
    }
    return res


async def post_todos(db: Session, raw_data: schemas.PostTodos):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    description: str = raw_data.description
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at": created_at,
        "description": description,
        "is_completed": is_completed,
    }
    new_todos = models.Todos(**record_to_be_added)
    db.add(new_todos)
    db.commit()
    db.refresh(new_todos)
    todos_inserted_record = new_todos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_inserted_record": todos_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_todos_id(db: Session, id: int):

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        todos_deleted = record_to_delete.to_dict()
    else:
        todos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_deleted": todos_deleted},
    }
    return res


async def put_todos_id(db: Session, raw_data: schemas.PutTodosId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    description: str = raw_data.description
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))
    todos_edited_record = query.first()

    if todos_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at": created_at,
            "description": description,
            "is_completed": is_completed,
        }.items():
            setattr(todos_edited_record, key, value)

        db.commit()
        db.refresh(todos_edited_record)

        todos_edited_record = (
            todos_edited_record.to_dict()
            if hasattr(todos_edited_record, "to_dict")
            else vars(todos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_edited_record": todos_edited_record},
    }
    return res


async def get_users(db: Session):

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


async def get_todos(db: Session):

    query = db.query(models.Todos)

    todos_all = query.all()
    todos_all = (
        [new_data.to_dict() for new_data in todos_all] if todos_all else todos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_all": todos_all},
    }
    return res
