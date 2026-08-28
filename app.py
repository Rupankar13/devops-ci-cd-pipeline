from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>DevOps CI/CD Project</title>
        </head>
        <body>
            <h1>🚀 DevOps CI/CD Pipeline</h1>
            <h2>Application Successfully Deployed!</h2>
            <p>Git → Jenkins → Docker → AWS EC2</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)