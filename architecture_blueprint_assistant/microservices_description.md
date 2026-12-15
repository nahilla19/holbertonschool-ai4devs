# Microservices Architecture

Carpool Connect uses a responsive frontend and an API gateway to route requests to seven independently deployable services. The gateway verifies credentials with the Authentication Service and forwards authorized requests. Each service owns its data and exposes it through an API or events rather than sharing a database; communication and access to personal and location data must be protected.

- **Authentication Service:** Manages accounts, login, sessions, and credentials. It supports the gateway in authenticating users and enforcing access to private data.
- **Ride Listings Service:** Lets drivers create and update routes, departure times, recurring schedules, pickup points, seat capacities, and suggested cost contributions. It sends ride changes to Ride Matching, coordinates capacity and schedule changes with Seat Requests, and triggers notifications for schedule changes and cancellations.
- **Ride Matching Service:** Uses ride changes to maintain a search index and finds compatible routes, pickup points, and departure times. It checks current seat availability with Seat Requests before presenting availability.
- **Seat Requests Service:** Handles seat requests, driver acceptance or rejection, and cancellations. It owns seat allocation and updates it atomically so accepted requests never exceed capacity. Capacity changes are coordinated with Ride Listings and cannot reduce capacity below already accepted seats without resolving those bookings. It sends request and cancellation updates to Notification and provides participation information to Messaging.
- **Messaging Service:** Lets ride participants coordinate pickup details. It checks participation with Seat Requests to restrict conversations and sends new-message updates to Notification.
- **Notification Service:** Delivers updates about seat requests, schedule changes, cancellations, and new messages to the appropriate users based on events from the other services.
- **Profiles and Administration Service:** Manages basic commuter profiles and post-trip feedback, and lets authorized administrators address reported issues.
