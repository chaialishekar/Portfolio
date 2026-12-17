# What if the parking problem was actually a data problem?
*Draft for Substack or Medium — review before publication.*

Parking is not just a question of supply. It is also a question of reliable availability, eligibility and decision-making. In a graduate systems project, I explored how a database could make those decisions easier.

## From different users to shared requirements
Students, faculty, staff, visitors and contractors have different parking needs and permit rules. I used five personas to frame the requirements before designing the data model.

## Make business rules explicit
The prototype uses a normalized seven-table SQL Server schema, with triggers and stored procedures to enforce and query relevant rules. Power BI provides a view of availability and eligibility. Two design issues were corrected in a second revision.

## What success could look like
The prototype is not deployed at NC State. A future pilot would need reliable occupancy data, permit-policy validation and user testing. I would measure availability accuracy, time to find an eligible space, and false eligibility results.

My takeaway: requirements are not a document to finish before building. They are the contract between the people using a system and the data model that powers it.
