# Sprint Plan and Burndown Log

The planned timebox is three working days per sprint. Each sprint has four acceptance tasks. Count a task as done when its evidence is available. A source file alone does not close a physical test.

| Sprint | Goal | Acceptance tasks | Opening status |
| --- | --- | --- | --- |
| 1 | Connect the physical mini-car and verify the display. | 1. Assemble the chassis, camera and board. 2. Verify the USB handshake. 3. Demonstrate digits 1, 2 and 3 on the board. 4. Verify clearing and reconnecting. | Host and board source exists. Four physical checks remain open. |
| 2 | Recognize different people and show their digits. | 1. Acquire camera frames. 2. Enrol volunteer profiles locally. 3. Verify different faces produce different digits. 4. Verify clear for unknown, ambiguous and absent faces. | Planned. |
| 3 | Protect face data and prepare release evidence. | 1. Add the hash step. 2. Verify that private artifacts stay local. 3. Record the physical demonstration and Python output. 4. Verify release readiness and merge the three role branches. | Planned. |

The accompanying CSV records planned remaining tasks and the Sprint 1 opening count. Record the actual remaining count at each checkpoint and cite a commit, test record or demo for any decrease. Future actual values stay blank until observed.

The [demo burndown](DEMO_BURNDOWN.csv) records the release-level progress of the four assignment outcomes. Its horizontal axis is the ordered acceptance checkpoint. The straight reference line represents one outcome per checkpoint. The observed step changes come from the physical verification record. The sprint worksheet and the release-level series use different units.

For the technical report, retain the branch and commit history alongside the command transcript. Record each team member's actual work and preserve the role branches after the final merge.
