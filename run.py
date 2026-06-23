from app import create_app


app = create_app()

@app.route("/")
def home():
    return "This is home page"


if __name__ == "__main__":
     with app.app_context():
        from app.extensions import db
        db.create_all()
        
        app.run(debug=True)