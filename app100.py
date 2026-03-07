from flask import Flask, request, render_template_string
# Import all above functions

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Study Assistant</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol";
            background-color: #f0f2f5;
            color: #1c1e21;
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
        }
        .container {
            max-width: 700px;
            width: 100%;
            background-color: #ffffff;
            padding: 2em 2.5em;
            border-radius: 12px;
            box-shadow: 0 4px 16px rgba(0,0,0,0.08);
        }
        h1 {
            text-align: center;
            color: #1a1a1a;
            margin-top: 0;
            margin-bottom: 1em;
            font-weight: 600;
        }
        form {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }
        .form-group {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        label {
            font-weight: 500;
            color: #3c4043;
        }
        input[type="text"], input[type="number"] {
            padding: 12px 15px;
            border: 1px solid #dadce0;
            border-radius: 8px;
            font-size: 1rem;
            width: 100%;
            box-sizing: border-box;
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        input[type="text"]:focus, input[type="number"]:focus {
            outline: none;
            border-color: #1a73e8;
            box-shadow: 0 0 0 2px rgba(26, 115, 232, 0.2);
        }
        button {
            padding: 12px 24px;
            background-color: #1a73e8;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 500;
            cursor: pointer;
            transition: background-color 0.2s ease-in-out;
            align-self: flex-start;
        }
        button:hover {
            background-color: #1867cf;
        }
        .output {
            margin-top: 2.5em;
            padding: 20px;
            background-color: #f8f9fa;
            border: 1px solid #e8eaed;
            border-radius: 8px;
            white-space: pre-wrap;
            word-wrap: break-word;
            line-height: 1.6;
        }
        pre {
            background-color: #f1f3f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, Courier, monospace;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Study Assistant</h1>
        <form method=post>
            <div class="form-group">
                <label for="subject">Subject</label>
                <input id="subject" name="subject" placeholder="e.g., math, science">
            </div>
            <div class="form-group">
                <label for="hours">Hours</label>
                <input id="hours" name="hours" type=number placeholder="e.g., 10">
            </div>
            <button>Generate</button>
        </form>
        {% if output %}
        <div class="output">
            {{ output|safe }}
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        sub = request.form['subject']
        hrs = int(request.form['hours'])
        plan = make_plan(sub, hrs)
        quiz = gen_quiz(sub)
        tips = get_tips("sample")
        out = f"Plan:<pre>{plan}</pre>Quiz: {quiz} Tips: {tips}"
        return render_template_string(HTML, output=out)
    return render_template_string(HTML)

if __name__=='__main__':
    app.run(debug=True)