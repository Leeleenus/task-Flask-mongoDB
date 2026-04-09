from pymongo import MongoClient

MONGO_URI = "mongodb+srv://leenusadmin:Leen200100@cluster0.pippomw.mongodb.net/task_manager?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(MONGO_URI)
db = client['task_manager']
collection = db['submitted_tasks']