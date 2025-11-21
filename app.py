from flask import Flask, render_template, request, jsonify
app = Flask(__name__)
answers = {
    "memos": "College memos can be collected from the administration office or the official college website.",
    "faculty": "Our faculty includes highly qualified professors with years of experience in their respective fields.",
    "branch": "We offer branches like CSE, ECE, EEE, Mechanical, and Civil Engineering.",
    "specialization": "We offer specializations like CSE-AIML, CSE-DataScience, ECE-AIML etc.",
    "fees": "The fee structure varies by course. You can check the official college website for more details or contact the administration.",
    "reviews": "Our college is known for excellent infrastructure, experienced faculty, and great placements. Many students have positive experiences here.",
    "placements": "Our college has a strong placement cell. Many students get placed in top companies with attractive salary packages.",
    "location": "The college is located at Warangal, Hasanparthy. It's easily accessible via public transportation.",
    "infrastructure": "The college has state-of-the-art infrastructure with modern labs, libraries, and classrooms.",
    "hostels": "We have well-maintained hostels with good facilities, including Wi-Fi, mess, and 24x7 security."
}
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/get-response', methods=['POST'])
def get_response():
    data = request.get_json()
    query = data.get('query', '').lower()
    for keyword in answers:
        if keyword in query:
            return jsonify({'response': answers[keyword]})
    return jsonify({'response': "Sorry, I don't have an answer for that. You can send an email to the admin at saitejathatikonda1@gmail.com to add the information about the query."})
if __name__ == '__main__':
    app.run(debug=True)
