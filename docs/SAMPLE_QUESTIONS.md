# Sample Questions

Try these questions in the Chainlit UI:

```text
List all airlines
How many users are there?
How many users booked flights?
Show total bookings per airline
List all hotels
List hotels by city
Show all confirmed bookings
Show all pending bookings
Show all cancelled bookings
Which users booked hotels?
Which flights are operated by Emirates?
Show flights from each city
Show users and their booked flights
Show bookings with flight and hotel details
```

## Example Cypher queries

### List all airlines

```cypher
MATCH (a:Airline)
RETURN a.name AS airline
```

### Total bookings per airline

```cypher
MATCH (:User)-[:BOOKED_FLIGHT]->(f:Flight)
RETURN f.airline AS airline, count(*) AS totalBookings
ORDER BY totalBookings DESC
```

### Count users who booked flights

```cypher
MATCH (u:User)-[:BOOKED_FLIGHT]->(:Flight)
RETURN count(DISTINCT u) AS totalUsers
```
