# The Agile Process

## Project Ideas
Build a physical micro:bit robot that recognizes faces and displays a distinct number for each session profile.

## Agile Framework (Scrum)
One student performed the Product Owner, Scrum Master and Developer roles. The product backlog specifies the deliverables. Each sprint groups its user stories with the tasks that implement them.

## Tools
Excel holds the task register and remaining-work curves. GitHub preserves each role branch and its integration history.

## Example Project Structure

### Sprint 1 (2 Days)
**User Stories**
- As a developer, I want to assemble a micro:bit robot.
- As a developer, I want to show numbers on the LED matrix.

**Tasks**
- Set up the project structure.
- Build the micro:bit robot.
- Implement the manual display of user-defined numbers.

### Sprint 2 (3 Days)
**User Stories**
- As a developer, I want to recognize different faces using the robot.
- As a developer, I want to link each face to a distinct number image.

**Tasks**
- Implement face recognition.
- Bind recognized faces to LED number images.

### Sprint 3 (2 Days)
**User Story**
- As a developer, I want to protect the face data handled by the camera.

**Task**
- Hash the accepted face crop on the K210.

## Burndown Chart Excel

[Open the workbook](Scrum%20Burndown.xlsx) · [Daily balances](burndown.csv) · [Four demonstration checkpoints](DEMO_BURNDOWN.csv)

The project view tracks six tasks across three sprints. In each chart, the red line gives the planned balance and the green line gives the actual balance. Excel counts tasks whose finish date falls after the date on the horizontal axis. The Task register supplies both dates for every row.

| Review | Engineering decision | Evidence |
| --- | --- | --- |
| 1 · Display | Use known inputs to check the board and controls before connecting the camera. | [USB responses](microbit-bench-result.txt) and [button check](demo2-buttons-evidence.txt) |
| 2 · Recognition | Enrol one participant at a time and compare the digit on a return visit. | Three enrolments in the final presentation at 01:55 |
| 3 · Hashing | Read both displays during the same match. | K210 status and matrix output from 02:34 |

On 8 December, the four open tasks comprised one display check, two recognition checks and one hashing check. Testing them in sequence on the assembled vehicle closed all four on 9 December. The next iteration would include a mounted display check at the first sprint review.
