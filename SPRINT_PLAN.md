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
[Open the workbook](Scrum%20Burndown.xlsx) or [inspect the source table](burndown.csv). The workbook includes a project view, three sprint views and a dated task register. Planned dates follow the assignment's seven-day schedule. Actual remaining is reconstructed from the dated repository, vehicle and demo evidence. December 2 is the opening planning baseline. The six tasks are distinct from the four release-level demo outcomes.
