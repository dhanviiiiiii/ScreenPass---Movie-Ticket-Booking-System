from app import create_app
from app.extensions import db
from app.models import Theater, Screen, FoodBeverage, User
from datetime import datetime

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    t1 = Theater(name="PVR")
    t2 = Theater(name="Inox")
    db.session.add_all([t1, t2])

    s1 = Screen(number=1, theater_id=1, type="Gold", price=400, seats_available=2, show_time=datetime(2025, 5, 10, 18, 0))
    s2 = Screen(number=2, theater_id=1, type="Max", price=300, seats_available=5, show_time=datetime(2025, 5, 10, 21, 0))
    s3 = Screen(number=1, theater_id=2, type="General", price=200, seats_available=10, show_time=datetime(2025, 5, 11, 16, 0))
    db.session.add_all([s1, s2, s3])

    f1 = FoodBeverage(name="Popcorn", price=150.0)
    f2 = FoodBeverage(name="Sandwich", price=120.0)
    db.session.add_all([f1, f2])

    u1 = User(username="demo_user", email="demo@example.com")
    db.session.add(u1)

    db.session.commit()
    print("Database initialized with sample data!")
