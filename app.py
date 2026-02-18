from flask import Flask, render_template, request, redirect, url_for
from utils import load_requests, save_requests, calculate_priority, get_alerts

app = Flask(__name__)

@app.route("/")
def dashboard():
    requests_list = load_requests()
    for r in requests_list:
        r["priority"] = calculate_priority(r)
    alerts = get_alerts(requests_list)
    return render_template("index.html", requests=requests_list, alerts=alerts)

@app.route("/add", methods=["GET", "POST"])
def add_request():
    if request.method == "POST":
        requests_list = load_requests()
        new_id = max([r["id"] for r in requests_list], default=0) + 1
        new_request = {
            "id": new_id,
            "title": request.form["title"],
            "type": request.form["type"],
            "urgency": int(request.form["urgency"]),
            "impact": int(request.form["impact"]),
            "effort": int(request.form["effort"]),
            "status": "todo"
        }
        requests_list.append(new_request)
        save_requests(requests_list)
        return redirect(url_for("dashboard"))
    return render_template("request_form.html")

@app.route("/update_status/<int:request_id>/<status>")
def update_status(request_id, status):
    requests_list = load_requests()
    for r in requests_list:
        if r["id"] == request_id:
            r["status"] = status
            break
    save_requests(requests_list)
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(debug=True)