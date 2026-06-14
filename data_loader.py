"""Load sample travel booking data into Neo4j.

This script creates a small graph with users, cities, airlines, flights,
hotels, and bookings. It is intentionally synthetic so the project can be
shared publicly without exposing real business data.
"""

import datetime
import os
import random
from typing import List

from dotenv import load_dotenv
from faker import Faker
from neo4j import GraphDatabase

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

NUM_USERS = 10
NUM_CITIES = 5
NUM_FLIGHTS = 15
NUM_HOTELS = 8
NUM_BOOKINGS = 20

fake = Faker()


def require_env() -> None:
    missing = [
        name
        for name, value in {
            "NEO4J_URI": NEO4J_URI,
            "NEO4J_USER": NEO4J_USER,
            "NEO4J_PASSWORD": NEO4J_PASSWORD,
        }.items()
        if not value
    ]
    if missing:
        raise EnvironmentError(f"Missing required environment variables: {', '.join(missing)}")


def random_datetime(start: datetime.datetime, end: datetime.datetime) -> datetime.datetime:
    delta_seconds = int((end - start).total_seconds())
    return start + datetime.timedelta(seconds=random.randint(0, delta_seconds))


def clear_database(session) -> None:
    session.run("MATCH (n) DETACH DELETE n")


def create_constraints(session) -> None:
    constraints = [
        "CREATE CONSTRAINT user_id_unique IF NOT EXISTS FOR (u:User) REQUIRE u.userId IS UNIQUE",
        "CREATE CONSTRAINT flight_id_unique IF NOT EXISTS FOR (f:Flight) REQUIRE f.flightId IS UNIQUE",
        "CREATE CONSTRAINT hotel_id_unique IF NOT EXISTS FOR (h:Hotel) REQUIRE h.hotelId IS UNIQUE",
        "CREATE CONSTRAINT booking_id_unique IF NOT EXISTS FOR (b:Booking) REQUIRE b.bookingId IS UNIQUE",
        "CREATE CONSTRAINT city_name_unique IF NOT EXISTS FOR (c:City) REQUIRE c.name IS UNIQUE",
        "CREATE CONSTRAINT airline_name_unique IF NOT EXISTS FOR (a:Airline) REQUIRE a.name IS UNIQUE",
    ]
    for constraint in constraints:
        session.run(constraint)


def load_data() -> None:
    require_env()
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    real_airlines: List[str] = [
        "Emirates",
        "IndiGo",
        "Flydubai",
        "Lufthansa",
        "Qatar Airways",
        "Etihad",
        "Singapore Airlines",
        "Air India",
    ]

    start_date = datetime.datetime.now()
    end_date = start_date + datetime.timedelta(days=30)

    cities = [fake.city() for _ in range(NUM_CITIES)]
    users = [
        {"userId": f"U{i}", "name": fake.name(), "email": fake.email()}
        for i in range(NUM_USERS)
    ]
    flights = []
    hotels = []

    with driver.session() as session:
        clear_database(session)
        create_constraints(session)

        for city in cities:
            session.run("MERGE (c:City {name: $name})", name=city)

        for airline in real_airlines:
            session.run("MERGE (a:Airline {name: $name})", name=airline)

        for user in users:
            session.run(
                "MERGE (u:User {userId: $userId}) SET u.name = $name, u.email = $email",
                **user,
            )

        for i in range(NUM_FLIGHTS):
            from_city = random.choice(cities)
            to_city = random.choice([city for city in cities if city != from_city])
            airline = random.choice(real_airlines)
            dep_time = random_datetime(start_date, end_date)
            arr_time = dep_time + datetime.timedelta(hours=random.randint(2, 12))
            flight_id = f"F{i}"
            flights.append(flight_id)

            session.run(
                """
                MATCH (fromCity:City {name: $fromCity})
                MATCH (toCity:City {name: $toCity})
                MATCH (airline:Airline {name: $airline})
                MERGE (f:Flight {flightId: $flightId})
                SET f.airline = $airline,
                    f.fromCity = $fromCity,
                    f.toCity = $toCity,
                    f.departureTime = $depTime,
                    f.arrivalTime = $arrTime
                MERGE (f)-[:OPERATED_BY]->(airline)
                MERGE (f)-[:DEPARTS_FROM]->(fromCity)
                MERGE (f)-[:ARRIVES_AT]->(toCity)
                """,
                flightId=flight_id,
                airline=airline,
                fromCity=from_city,
                toCity=to_city,
                depTime=dep_time.isoformat(),
                arrTime=arr_time.isoformat(),
            )

        for i in range(NUM_HOTELS):
            city = random.choice(cities)
            hotel_id = f"H{i}"
            hotels.append(hotel_id)

            session.run(
                """
                MATCH (c:City {name: $city})
                MERGE (h:Hotel {hotelId: $hotelId})
                SET h.name = $name,
                    h.city = $city,
                    h.stars = $stars
                MERGE (h)-[:LOCATED_IN]->(c)
                """,
                hotelId=hotel_id,
                name=f"{city} Grand Hotel",
                city=city,
                stars=random.randint(3, 5),
            )

        for i in range(NUM_BOOKINGS):
            user_id = random.choice(users)["userId"]
            flight_id = random.choice(flights)
            hotel_id = random.choice(hotels)
            booking_id = f"B{i}"
            booking_date = (start_date - datetime.timedelta(days=random.randint(1, 10))).date().isoformat()
            status = random.choice(["Confirmed", "Pending", "Cancelled"])

            session.run(
                """
                MERGE (b:Booking {bookingId: $bookingId})
                SET b.bookingDate = $bookingDate,
                    b.status = $status
                WITH b
                MATCH (u:User {userId: $userId})
                MATCH (f:Flight {flightId: $flightId})
                MATCH (h:Hotel {hotelId: $hotelId})
                MERGE (u)-[:HAS_BOOKING]->(b)
                MERGE (b)-[:INCLUDES_FLIGHT]->(f)
                MERGE (b)-[:INCLUDES_HOTEL]->(h)
                MERGE (u)-[:BOOKED_FLIGHT]->(f)
                MERGE (u)-[:BOOKED_HOTEL]->(h)
                """,
                bookingId=booking_id,
                bookingDate=booking_date,
                status=status,
                userId=user_id,
                flightId=flight_id,
                hotelId=hotel_id,
            )

    driver.close()
    print("Sample travel graph data loaded successfully.")


if __name__ == "__main__":
    load_data()
