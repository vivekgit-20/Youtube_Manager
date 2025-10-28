#db_ops.py
from pymongo import MongoClient
from bson import ObjectId

#Connect to MongoDB
client = MongoClient("mongodb+srv://vivek20_9:atlasidpw@vivek20-9.smrxmf5.mongodb.net/")
db = client["vivek20-9"]
video_collection = db["videos"]

#CRUD operations
def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})
    return "Video added"

def list_videos():
    videos = []
    for v in video_collection.find():
        videos.append({"_id": str(v["_id"]), "name": v["name"], "time": v["time"]})
    return videos

def update_video(video_id, new_name, new_time):     
    result = video_collection.update_one(
        {"_id": ObjectId(video_id)},
        {"$set": {"name": new_name, "time": new_time}}
    )
    return "Video updated" if result.modified_count else "No video found"

def delete_video(video_id):
    result = video_collection.delete_one({"_id": ObjectId(video_id)})
    return "Video deleted" if result.deleted_count else "Not found"
