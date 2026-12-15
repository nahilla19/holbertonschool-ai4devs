### User Story 1
As a driver, I want to publish a ride with available seats and a suggested contribution so that I can share my commute and travel costs.

**Acceptance Criteria**:
- The driver enters an origin, destination, departure time, number of available seats, and suggested contribution.
- A valid ride is saved and displays those details to passengers.
- A ride cannot be published if a required field is missing or the number of seats is less than one.

**Priority**: MVP

### User Story 2
As a passenger, I want to search for rides by origin, destination, and departure time so that I can find a ride that fits my commute.

**Acceptance Criteria**:
- The passenger can enter an origin, destination, and desired departure time to search.
- Results show matching rides with their route, departure time, available seats, and suggested contribution.
- When no rides match, the passenger sees a message that no matches were found.

**Priority**: MVP

### User Story 3
As a passenger, I want to find rides with a convenient pickup point along a driver's route so that I can share a ride even when our starting points differ.

**Acceptance Criteria**:
- A ride can appear in search results when the passenger's pickup point is along the driver's route and the destination and schedule are compatible.
- The result shows the proposed pickup point and the ride's destination and departure time.

**Priority**: High

### User Story 4
As a driver, I want to offer a ride on a recurring weekly schedule so that I do not have to create each commute separately.

**Acceptance Criteria**:
- The driver can select one or more weekdays and a departure time for a recurring ride.
- The recurring ride displays its selected weekdays, route, seats, and suggested contribution to passengers.
- Matching upcoming occurrences appear in a passenger's search results.

**Priority**: High

### User Story 5
As a passenger, I want to request a seat on a ride so that I can arrange a place on a suitable commute.

**Acceptance Criteria**:
- The passenger can submit a seat request after viewing the ride details and suggested contribution.
- A submitted request appears as pending for the passenger and the driver.
- A passenger cannot request a seat on a ride with no available seats.

**Priority**: MVP

### User Story 6
As a driver, I want to accept or decline seat requests so that I can manage who joins my ride.

**Acceptance Criteria**:
- The driver can view pending requests for their ride and choose accept or decline for each one.
- The passenger can see whether their request was accepted or declined.
- Accepting a request reduces the available seat count by one, and a request cannot be accepted when no seats remain.

**Priority**: MVP

### User Story 7
As a commuter, I want to message the other participant about a ride so that we can coordinate pickup details.

**Acceptance Criteria**:
- A passenger with a seat request and the ride's driver can exchange messages about that ride.
- Each participant can view messages sent and received in the ride conversation.

**Priority**: High

### User Story 8
As a commuter, I want to view another participant's basic profile so that I can make an informed decision about sharing a ride.

**Acceptance Criteria**:
- A passenger can view the driver's basic profile from a ride listing.
- A driver can view a passenger's basic profile from their seat request.
- The profile displays the participant's name and any post-trip ratings they have received.

**Priority**: Medium

### User Story 9
As a commuter, I want to rate another participant after a completed trip so that future commuters can make informed choices.

**Acceptance Criteria**:
- After a trip is marked completed, a participant can submit a rating for another participant on that trip.
- A participant cannot submit a rating for someone who was not on the trip or before the trip is completed.
- A submitted rating appears on the rated participant's profile.

**Priority**: Medium

### User Story 10
As a driver, I want to update a ride's departure time so that passengers have the latest schedule.

**Acceptance Criteria**:
- The driver can change the departure time of an upcoming ride.
- The updated departure time is displayed on the ride details for its participants.
- Passengers with accepted seats are notified of the change.

**Priority**: High

### User Story 11
As a commuter, I want to cancel a ride or my seat when my plans change so that the other participants know not to expect me.

**Acceptance Criteria**:
- A driver can cancel an upcoming ride, and passengers with pending or accepted requests are notified.
- A passenger can cancel their request or accepted seat, and the driver is notified.
- Canceling an accepted seat returns one seat to the ride's available count.

**Priority**: High

### User Story 12
As a passenger, I want to receive a notification when a driver responds to my request so that I know whether my seat is confirmed.

**Acceptance Criteria**:
- When the driver accepts or declines a request, the passenger receives a notification identifying the ride and decision.
- The notification's decision matches the driver's recorded decision for that request.

**Priority**: High
