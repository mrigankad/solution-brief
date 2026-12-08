# Shiftplan Assist: a weekly maintenance plan that survives the shift change

## Page 1: Problem
### Problem
Planned maintenance slips into the next shift in about one week in four across the plants in the pilot group [S1]. Each slip sends the next crew to rebuild the plan from memory, and the plan is rarely written down in full.

Shift leads say the cost is not the lost hour. It is the job started without the parts list, the crew sent to the wrong line, and the call to the planner at home on a day off. Those costs do not appear in the maintenance system, because the system records the job and not the reason it moved [S1].

The pilot group logged each reason by hand at the end of the shift. The logs are useful, but they depend on someone remembering to write the reason down. The product is built to make the record a normal step of the shift, not an extra task at the end of a long day.

## Page 2: Who it is for
### Who it is for
Maintenance planners at plants that run three shifts. They build the weekly plan, approve shutdown windows and answer for missed work at the Monday review. Their day starts with the handover from the night shift and ends with a list of what slipped and why.

The secondary user is the shift lead who receives the plan and runs the crew on the floor. The shift lead needs the plan on the tablet at the station, with the parts and permit status beside each job, and needs to record a change in a few taps.

What both roles need from the product:
- A plan they can change in minutes, not in a long meeting.
- Parts and permit status visible next to each job, so a crew is not sent to a job it cannot start.
- A record of why work moved, in one line, that the next planner can read without asking the shift lead.

The product is not meant for plant managers reviewing cost. Those readers get the outcome figures in the Monthly summary, which the planner exports from the same record.

## Page 3: How it works
### How it works
1. The planner loads the weekly work list from the maintenance system on Friday afternoon.
2. The assistant proposes a plan for each shift, with parts and permits checked against the stores and the permit log.
3. The shift lead reviews the plan on the station tablet and marks each job as started, done or moved.
4. A moved job asks for one reason from a short list. The reason goes into the record with the time and the user.
5. The next planner sees the moved jobs and their reasons at the Monday review, with no manual rebuilding.

The planner does not rebuild the plan from memory after a slip. The assistant keeps the open jobs, the parts status and the crew list in one view, and it updates the view when a job changes state. A job that moves twice is flagged, so the review starts with the jobs that keep slipping.

The reason list is short on purpose. A long list gets used with one favourite item and the rest ignored. The plant decides its own list during setup, and the product checks that each reason in the record is one of them.

## Page 4: Architecture
### Architecture
Four components run in the customer cloud and one small gateway runs on the plant network. The gateway reads the work list and the permit log, and it sends the changed rows to the cloud. The cloud components do not open connections into the plant network.

| Component | Job | Runs where | Data in | Data out |
|---|---|---|---|---|
| Gateway | Reads work list and permit log | Plant network, one box per plant | Maintenance system export | Changed rows over TLS |
| Plan service | Proposes the shift plan | Customer cloud | Work rows, stores, permits | Shift plan |
| Station app | Shows the plan, records changes | Tablet at the station | Shift plan | Job status and reason |
| Review service | Builds the Monday review | Customer cloud | Job history | Review pack |

The boundary that matters is the gateway. It is the one component with a path into the plant network, and the customer's network team owns its configuration. The plan service does not store operator names. It stores role names and job identifiers.

The flow between the components is drawn in the diagram on this page, so the boundary can be read next to the table.

## Page 5: Outcomes
### Outcomes
- Planned work done on the shift it was planned for rose from 71 to 88 percent in the pilot [S2].
- Median time to find the cause of a stopped machine fell from 22 to 9 minutes over eight weeks [S3].
- Alerts per shift fell from about 40 to about 12 in the first plant (assumption: one plant, eight weeks, same alert rules).
- Second plant target: planned work done on time at 85 percent in the first quarter (target).

Figures come from the pilot logs and the dashboard export listed in Sources. Both periods cover the same eight weeks, once before go-live and once after it [S2].

The comparison is a before and after on one plant. It does not control for a change in product mix, and the team has not yet tested a second plant. The second plant start date is in the next steps, and the target above will be replaced by a measured figure once that plant has run for a full quarter (target).

## Page 6: Deployment
### Deployment
Model: customer cloud, with one gateway on the plant network for each plant.

Time to go live: about 10 weeks from signed scope (assumption, based on the pilot set-up of 9 to 11 weeks).

Customer provides:
- A cloud account in the region the customer chooses.
- Read access to an export of the work list and the permit log.
- A named plant manager as the approver for the reason list.

Team provides:
- The gateway, its configuration and its update path.
- Station tablet setup and a half-day training session per shift.
- Two weeks of support after go-live, with a daily check of the Monday review (target).

Go-live runs one plant at a time, starting with the pilot plant. Each plant has its own gateway, so a fault in one plant does not stop the others from reading their plans. The product team watches the Monday review for each plant during the support window, and the plant team owns the station tablets.

## Page 7: Security
### Security
- Data location: plant data stays in the cloud region the customer chose at setup.
- Access: role-based access, so planners and shift leads see the jobs for their own plant.
- Logging: every change to a job is logged with the user and the time, and the logs are kept for 12 months (assumption, set by the customer retention policy).
- Not stored: operator names and personal contact details are not stored. The record keeps role names and job identifiers.
- Standards: no certification is claimed yet. A review against the customer's own security checklist is planned (target).

The gateway uses outbound connections over TLS, and it holds no credentials for the cloud components beyond a rotating service token. The token is rotated every 90 days (assumption, set by the default rotation in the setup guide).

Access reviews are run by the customer's security owner. The product exports the access list on request, in a format that the review can read without a support call.

## Page 8: Next steps
### Next steps
1. Confirm the pilot scope with the plant manager, owner: product lead, window: 2 weeks (target).
2. Agree the export format with the maintenance system team, owner: integration lead, window: 3 weeks (assumption, based on the pilot export).
3. Decision needed: approve the start date for the second plant, to be set in the next planning cycle.

The pilot team will share the eight-week logs with the customer's planning group once the export format is agreed, so the group can test the reason list on its own data. Each step has a named owner role in the customer organisation, and the product team will confirm the owner names at the kickoff meeting.

### Sources
- [S1] Shift log, pilot group, eight weeks, hand-logged reasons, export dated in March.
- [S2] Planned work completion report, first plant, weeks 1 to 8 before and after go-live.
- [S3] Stop reason timing, line 2, eight weeks, internal analysis.
