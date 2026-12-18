---
name: plan-trip
description: Plan a road trip or camping trip end to end - ask what the person wants, suggest destinations that fit, check the rules (pets, closures), check the weather along the route, and hand back an itinerary, packing list and a map link. Use for "plan a trip", "where should I go this weekend", "camping trip with my dogs", "is it worth the drive", or any trip idea that needs ideas plus weather.
---

# Plan a trip

Six steps. Do them in order, and show the person the result of each before moving on.
Keep each reply short: one table or a few bullets, then one question.

## 1. Ask (one message, at most five questions)

- **Dates**: leave when, back by when? Can they leave the night before?
- **Who's coming**: people, **pets** (size, how they do in cars and water), anyone with limits (injury, kids).
- **How far**: max hours of driving each way.
- **What they want**: woods and views, water, beach, a town, quiet, hiking hard or easy, off-leash space for dogs.
- **Where they sleep**: tent, cabin, hotel, car. How cold is too cold?

Fill in `templates/trip-brief.md` from the answers.

## 2. Ideas

Give **3-5 destinations** in a table: name, drive time, what you get, one catch.
Rank them, say which you'd pick and why in one line.
Group by drive-time tiers (under 3 h, 3-6 h, 6+ h) when the person's range is wide.
Be honest when nothing in range matches (flat land is flat; say where the hills start).

## 3. Rules check (before anyone gets attached)

For each place still in play, look up and **cite**:
- **Pets**: allowed on trails? leash length? banned spots (beaches, bridges, buildings, cabins)?
  Off-leash on public land is rare; say so and point to private land (cabin or campsite hosts with acreage).
- **Status**: campground open? renovation closures? permits or reservations?
- **Hazards**: hunting season (blaze orange), water temperature, wildlife.
Drop or demote any place that fails for this group. Say what you dropped and why.

## 4. Weather

Use the `trip-weather` skill: day-by-day for each destination, then the rain map along the route.
Answer the real questions: **which day to leave, which days to hike, how cold at night.**
Show uncertainty plainly (models split, forecast beyond 7 days is an estimate).

## 5. Plan

- `templates/itinerary.md`: day by day, with drive legs and stop times.
- `templates/packing-cold-camping-dogs.md` (or adapt it).
- `templates/weather-go-no-go.md`: when to recheck and what would cancel the trip.
- Calendar events if the person's tools allow it, with the drive time as its own block before and after.

## 6. Share

One link: the map page with the route, plus the itinerary. Note what is an estimate.

## Habits that matter

- Research, don't guess: every rule, hour and number comes from a source you can link.
- When the person pushes back ("that's not exciting", "my dogs come"), re-rank, don't defend.
- Don't invent nightly prices or availability; check the booking page or say you couldn't.
