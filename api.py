import json
from typing import Union

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

origins = [
    "http://localhost:5173",
    "localhost:5173"
]
categories = ["adjectives", "nouns", "verbs"]
categories_adjectives = ["colours", "generic"]
categories_nouns = ["food", "bodyparts", "kitchen", "furniture"]
categories_verbs = ["er-verbs", "ar-verbs", "ir-verbs", "irregular"]
words = {
    "translation": "coffee",
    "alt_translation": "adult juice"    
}

CATEGORY_GROUP_TYPE_MAP = {
    "adjectives": categories_adjectives,
    "nouns": categories_nouns,
    "verbs": categories_verbs
    }


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class ResultsModel(BaseModel):
    sessionId: str
    category: str
    subcategory: str
    sourceLanguage: str
    targetLanguage: str
    results: list
    userid: str

class DataModel(BaseModel):
    group: str
    category: str
    language_data: list

class WordModel(BaseModel):
    query: str

class WordTranslationModel(BaseModel):
    translation: str
    alt_translations: list

def getData(category_to_use):
    data = get_data_from_file(category_to_use)
    if data is not None:
        return data
    else:
        return "Error retrieving language data" 

def get_data_from_file(filename):
    try:
        with open(f'data/{filename}.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
    except:
        return None

@app.get("/", status_code=200)
def root():
    return None

@app.get("/categories")
def get_categories():
    return CATEGORY_GROUP_TYPE_MAP

@app.get("/categories/{category_group}")
def get_category_group(category_group: str):
    if category_group not in CATEGORY_GROUP_TYPE_MAP:
        raise HTTPException(status_code=404, detail="Category group not found")
    
    return {
        "data": {
            "group": {category_group},
            "category": None,
            "language_data": CATEGORY_GROUP_TYPE_MAP[category_group]
        }
    }

@app.get("/categories/{category_group}/{category}")
def get_category_group_subgroup(category_group: str, category: str):
    if category_group not in CATEGORY_GROUP_TYPE_MAP:
        raise HTTPException(status_code=404, detail="Category group not found")
    
    return {
        "data": {
            "group": {category_group},
            "category": {category},
            "language_data": getData(category)
        }
    }

@app.post("/results")
async def post_results(results: ResultsModel):
    return results

@app.get("/words")
def get_categories():
    return words