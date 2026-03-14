from main import app, db
if __name__=="__main__":
    app.app_context().push()
    db.create_all()