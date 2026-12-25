<div align="center">

<img src="assets/banner.svg" width="100%" alt="Caster Jarette Orticio (NuLi), Computer Engineering student" />

<img src="assets/scramble.svg" width="100%" alt="ESP32 > Raspberry Pi > Cloud > App. I build the circuit, the model and the app. Embedded / Edge AI / Full-Stack." />

[![Email](https://img.shields.io/badge/EMAIL-caster.orticio%40gmail.com-b3001b?style=for-the-badge&labelColor=0f1013)](mailto:caster.orticio@gmail.com)
[![Case study](https://img.shields.io/badge/CASE_STUDY-DALLOH-5d7f9e?style=for-the-badge&labelColor=0f1013)](https://github.com/NuLiVed/DALLOH-Workforce-Platform-WebApp)

</div>

### ◆ ABOUT

| | |
|---|---|
| **Name** | Caster Jarette Orticio (NuLi) |
| **Studying** | Computer Engineering, aiming for embedded systems |
| **What I build** | Microcontroller firmware ↔ edge AI ↔ backend ↔ mobile and desktop apps |
| **Focus** | Cyber-physical and IoT systems: sensors in, decisions out, a screen for people |
| **Location** | Antipolo / Pasig City, Philippines |

<img src="assets/divider.svg" width="100%" alt="" />

<img src="assets/loadout.svg" width="100%" alt="Skills. Hardware and firmware: C, C++, Arduino, ESP32, Raspberry Pi 5, systemd. Vision and edge AI: Python, OpenCV, YOLO, ONNX, Roboflow. Backend: FastAPI, ASP.NET Core, EF Core, Identity, SignalR, Rust. Data: PostgreSQL, SQL Server, SQLite. Frontend and apps: TypeScript, JavaScript, React Native with Expo, Tkinter. Ops: Git, GitHub Actions, Docker, Nginx, Linux, DigitalOcean, Tailscale." />

<p align="center">
  <img src="https://skillicons.dev/icons?i=arduino,raspberrypi,c,cpp,py,opencv,fastapi,cs,dotnet,rust,ts,react,postgres,sqlite,docker,githubactions,nginx,linux&perline=9&theme=dark" />
</p>

<img src="assets/divider.svg" width="100%" alt="" />

### ◆ PROJECTS

#### 🖨️ AutoPrint · Monitoring and recovery system for a 3D printer *(team project, private repo)*
A Raspberry Pi 5 acts as the coordinator for a Klipper printer that it talks to through Moonraker. It tracks the printer's identity, job state, telemetry and camera evidence. It also makes the safety decisions, and stops when unsure, for example when evidence is stale or the printer restarts. Operators use an ASP.NET Core dashboard with login (Identity) and live updates (SignalR). Separate Windows workers handle vision-language-model checks and slicing. Jobs and audit history live in PostgreSQL.

> **My part:** the Pi service and the dashboard. On the Pi I built bed-clearance checks before a print is released, cooldown sampling on its own timing, and checks for whether the printer is idle. On the dashboard I added the features and their regression tests. I also worked on the CI scripts.

`Raspberry Pi 5` `Python` `FastAPI` `ASP.NET Core` `SignalR` `PostgreSQL` `Moonraker` `GitHub Actions`

#### 🍞 [Shelvy](https://github.com/NuLiVed/my-expo-app) · Thesis: bread freshness control with vision-based mold detection
ESP32 sensor and relay nodes watch and control storage conditions. A Raspberry Pi 5 runs a YOLO model, trained with Ultralytics and Roboflow and exported to ONNX, to spot early mold through OpenCV, and streams live video over MJPEG. Readings go to a cloud backend, and a React Native (Expo) app shows the dashboard, alerts, logs and device manager.

`ESP32` `Raspberry Pi 5` `YOLO` `ONNX` `OpenCV` `React Native` `Expo`

#### 🧧 [Heishou Ledger](https://github.com/NuLiVed/heishou-ledger) · Personal budgeting app *(in progress)*
Runs on Windows and Android. Tracks spending against budgets and projects bills, income and savings goals months ahead. Data stays on your own devices, and the PC and phone sync with each other directly over Tailscale, with no cloud or account.

`Flutter` `Windows` `Android` `Tailscale`

#### 🧮 [3DP Cost Calculator](https://github.com/NuLiVed/3DP-Cal) · Desktop pricing tool for 3D printing
Prices prints from material, weight, print time and electricity cost. Stores filament profiles in SQLite, exports PNG/PDF receipts with ReportLab and monthly CSV reports, and has tests in pytest.

`Python` `Tkinter` `SQLite` `ReportLab` `pytest`

### ◆ EARLIER WORK

#### 📅 [DALLOH Workforce Platform](https://github.com/NuLiVed/DALLOH-Workforce-Platform-WebApp) · Internship at Nimbus Solutions
Built a reporting engine and an interactive CRUD calendar for an MVP productivity platform. Sped up data retrieval with EF Core and SQL grouping, and fixed layout issues with CSS Flexbox.

`C#` `ASP.NET Core MVC` `EF Core` `SQL Server`

#### ⠃ IoT-based refreshable Braille display
Turns digital text into physical Braille characters in real time with Arduino boards, as a portable reading aid for visually impaired users.

`Arduino` `C++`

<sub>I also contribute to private team projects in web development and Rust tooling.</sub>

<img src="assets/divider.svg" width="100%" alt="" />

### ◆ ACTIVITY

<p align="left">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=NuLiVed&bg_color=0f1013&color=ebe6da&title_color=8fb0cc&line=8fb0cc&point=b3001b&area=true&area_color=5d7f9e&hide_border=true" width="100%" />
</p>

<div align="center">

*"Building the future, one sensor and one line of code at a time."*

</div>
