from flask import Flask, request, render_template
import time
import random
import math
import json
app = Flask(__name__)

sessions_dict = {}

@app.route("/")
def home():
    return render_template("main.html")  # Loads templates/index.html


@app.get("/sessions-all")
def get_all_sessions():
    global sessions_dict
    with open("sessions_data/finished_sessions.txt", "r") as sessions_log_file:
        finished_sessions = sessions_log_file.readlines()
    
    return {"Running":sessions_dict, "Done":finished_sessions}

@app.get("/session-run/<string:session_id>")
def run(session_id):
    global sessions_dict

    sessions_dict[session_id] = {"progress": 0}
    
    session_id = str(session_id)
    for i in range(1, 10001):  # Count from 1 to 100,000
        time.sleep(random.uniform(0.001, 0.01))  
        # # Sleep between 0.01s and 0.1s
        progress = math.floor(i / 10001 * 100)
        sessions_dict[session_id]["progress"]= progress
    
    with open("sessions_data/finished_sessions.txt", "a") as sessions_log_file:
        sessions_log_file.write(session_id)
        sessions_log_file.write("\n")

    del sessions_dict[session_id]
    return {"message": f"Session {session_id} Done Running"}



@app.get("/session-refresh/<string:session_id>")
def update(session_id):
    global sessions_dict
    return {"progress": sessions_dict[session_id]["progress"]}

if __name__ == '__main__':
    app.run(debug=True)