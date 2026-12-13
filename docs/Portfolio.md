# Yin Mingjun | Engineering portfolio

[CV](CV.md) · [GitHub profile](https://github.com/whcmy)

I study IoT engineering and focus on how a software decision becomes a measurable event on a device. These examples show how I isolate faults, test an interface and document the limits of a result.

## 1. A face match becomes a physical digit

**[ProjectRobot2](https://github.com/whcmy/ProjectRobot2_2026) · K210, MaixPy, micro:bit and UART**

I needed to distinguish a camera error from a display error. I gave the micro:bit a manual mode so I could test the LEDs independently. On the assembled chassis the digits looked upside down. Rotating the patterns by 180 degrees corrected the viewing orientation. I verified all three digits again before returning control to the camera.

The camera holds three session vectors. Three consecutive matches to one slot trigger a hash of the current grayscale crop. A status flag travels with the slot number. The camera uses feature similarity to recognise a person. A digest of a single image would change with lighting or pose.

**Evidence** · [Display controller](../tinybit_vision_main.py) · [Camera integration](../k210_prepare.py) · [Physical checks](../DEMO_VERIFICATION.md) · [Sprint plan](../SPRINT_PLAN.md)

The demonstration establishes that the signal path worked for three enrolled participants. Estimating false accepts requires separate trials with unfamiliar participants.

## 2. From keyboard input to vehicle control

**[ProjectRobot1](https://github.com/whcmy/ProjectRobot1_2026) · Python and serial communication**

In the earlier vehicle project, a Python application on a computer translated keyboard and navigation requests into commands for the micro:bit. The controller handled motor output and the LED matrix. Separating command generation from the board made it possible to reason about the serial interface independently of the physical response.

I carried that separation into ProjectRobot2. The camera now produces the recognition result on the vehicle, while a host remains useful for sending known test packets.

## 3. Reproducible optimisation experiments

**[Differential Evolution and Bash Automation](https://github.com/whcmy/Differential-Evolution-and-Bash-Automation) · Numerical experiments, Bash and cron**

My contribution included reproducing PEMS-DE, comparing algorithms and implementing DC-DE. The method adjusts the mix of exponential and binomial crossover using feedback from successful trials.

Across 4,800 independent runs on 30 ten-dimensional CEC2014 functions, DC-DE ranked 2.367 on average among six algorithms. The corrected paired comparisons found significant gains over basic DE on 14 functions and a significant decline on one. The mixed result is why I report per-function comparisons alongside the mean rank.

Three scheduled runs produced 270 records. Recomputing the saved solutions provided a separate check on the reported objective values.

## 4. Reducing accidental gesture triggers

**[Wave to Pause](https://github.com/whcmy/Wave-to-pause) · Gesture recognition and interaction design**

The initial version counted fingers. A later version triggered the space bar, but isolated detections made the interaction unreliable. I added smoothing and required evidence across consecutive frames. The same design question appears in the robot project. Waiting for more frames can reduce transient errors at the cost of a slower response.

A useful next test would measure unintended pauses per minute and the delay between a deliberate wave and playback stopping.
