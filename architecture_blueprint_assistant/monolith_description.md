# Monolithic Architecture

Carpool Connect uses one backend application containing the modules below and a shared database. Its mobile-first frontend works in phone and desktop browsers; the backend is deployed as a single unit.

- **Frontend App:** Provides the responsive web interface for drivers, passengers, and administrators.
- **Backend Monolith:** Receives frontend requests, enforces access rules, and coordinates the application modules.
- **Authentication Module:** Manages accounts, login, sessions, and access to private account data.
- **Ride Listings and Matching Module:** Manages routes, schedules, recurring rides, pickup points, seat counts, and suggested cost contributions; helps passengers find compatible rides.
- **Seat Requests Module:** Handles requests, driver decisions, and cancellations. It updates availability atomically so accepted requests do not exceed available seats.
- **Messaging and Notifications Module:** Lets ride participants coordinate pickups and sends updates about requests, schedule changes, and cancellations. Access to conversations is limited to participants.
- **Profiles and Administration Module:** Manages basic profiles and post-trip feedback, and supports administrators in addressing reported issues.
- **Database:** Centrally stores application data, including accounts, rides, requests, messages, and feedback; protects personal and location data with appropriate access controls.
