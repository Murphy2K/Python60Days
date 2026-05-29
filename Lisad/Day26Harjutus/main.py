from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/api/v1/<word>")
def about(word):
    word_cap = word.upper()
    return {"definition": word_cap,
            "word": word}

if __name__ == "__main__":
        '''
        NB!!!
        Kui tahad jooksutada mitu äppi samal ajal siis
        peab määrama igale äpile oma pordi.
        Siis on järgnev rida selline:
        app.run(debug=True, port=5001)
        '''
        app.run(debug=True)