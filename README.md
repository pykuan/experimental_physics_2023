# Experimental Physics 2023

The repository contains MATLAB simulations of a pendulum attached to two springs, Python scripts for analyzing oscillation data, and C++ and Python OpenCV programs for tracking liquid motion in lab videos.

## Pendulum and spring simulations

The simulated setup consists of a pendulum bob attached to two springs anchored on opposite sides. The MATLAB scripts step the motion forward in time using central finite differences.

| Directory | Contents |
| --- | --- |
| [MATLAB/video_newtonian/](MATLAB/video_newtonian/) | Simulates planar motion using the pendulum angle as the state variable. The angular equation includes gravity and an approximate spring restoring term. `untitled_4.m` varies the spring constant, estimates the period from the first zero crossing, and compares it with the ideal spring-only prediction. |
| [MATLAB/video_lagrangian/](MATLAB/video_lagrangian/) | Evolves the horizontal coordinates and calculates the vertical position from the fixed pendulum length. `plot2D.m` and `plot3D.m` export animations from two viewpoints. The active update uses spring forces and the geometric constraint. |
| [MATLAB/數據/](MATLAB/數據/) | Python scripts for fitting and visualizing experimental data from spring–pendulum and coupled-oscillator setups. |

Open the repository folder in MATLAB to generate a 2D animation or run the period comparison.

## OpenCV video tracking

The [OpenCV/](OpenCV/) scripts use HSV color thresholding and contour detection to track liquid and colored reference markers frame by frame. The C++ program estimates the liquid centroid and an image-based moment of inertia, then exports the measurements and an annotated video.

To build the C++ example, use GCC with C++17 and OpenMP support, GNU Make, and OpenCV 4 development files discoverable through `pkg-config`. Place a compatible input video named `testvideo_5.gif` in `OpenCV/`, or change the input path in `test_cv2_video.cpp`. The HSV thresholds may need adjustment for different lighting or markers.

```bash
cd OpenCV
make
./test_cv2_video
```

The program opens a preview window and writes `testvideo_output_5.mp4` and `testvideo_output_5.txt`.
