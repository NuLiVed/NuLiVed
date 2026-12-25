<div align="center">

# Caster Jarette Orticio · NuLi

**Computer Engineering student. I build the circuit, the firmware, the model and the app that talks to it.**

[![Typing SVG](https://readme-typing-svg.herokuapp.com?font=Fira+Code&pause=1000&color=198754&center=true&vCenter=true&width=520&lines=ESP32+%E2%86%92+Raspberry+Pi+%E2%86%92+Cloud+%E2%86%92+App;Embedded+%C2%B7+Edge+AI+%C2%B7+Full-Stack;Antipolo+%2F+Pasig+City%2C+PH)](https://git.io/typing-svg)

[caster.orticio@gmail.com](mailto:caster.orticio@gmail.com) · [DALLOH case study](https://github.com/NuLiVed/DALLOH-Workforce-Platform-WebApp)

</div>

---

### 📄 Device overview

| Parameter | Value |
|---|---|
| **Part no.** | NuLi / CJO |
| **Class** | Computer Engineering student, aspiring embedded systems engineer |
| **Operating range** | Microcontroller firmware ↔ edge AI ↔ backend ↔ mobile and desktop apps |
| **Typical application** | Cyber-physical and IoT systems: sensors in, decisions out, a screen for people |
| **Location** | Antipolo / Pasig City, Philippines |

---

### 🔌 Pinout (tech stack)

<p align="left">
  <img src="https://skillicons.dev/icons?i=arduino,raspberrypi,c,cpp,py,opencv,fastapi,cs,dotnet,rust,ts,vue,react,postgres,sqlite,docker,githubactions,jenkins,nginx,linux&perline=10" />
</p>

| Bus | Signals |
|---|---|
| **Firmware** | C / C++, Arduino, ESP32, Arduino Mega and UNO R4, ArduinoJson, HTTP clients |
| **Edge AI and vision** | Python, OpenCV, YOLO (Ultralytics), ONNX, Roboflow, Raspberry Pi 5, systemd |
| **Backend** | Python FastAPI, C# ASP.NET Core (MVC, Identity, SignalR), EF Core, Rust, REST APIs |
| **Data** | PostgreSQL, SQL Server, SQLite |
| **Frontend and apps** | TypeScript, Vue, JavaScript, React Native with Expo, Python Tkinter |
| **DevOps** | Git, GitHub Actions, Docker, Jenkins, Nginx, DigitalOcean, Vercel, Tailscale, Linux |

---

### 🛠️ Current projects

#### 🖨️ AutoPrint · Monitoring and recovery system for a 3D printer *(team project, private repo)*
A Raspberry Pi 5 acts as the coordinator for a Klipper printer that it talks to through Moonraker. It tracks the printer's identity, job state, telemetry and camera evidence. It also makes the safety decisions, and stops when unsure, for example when evidence is stale or the printer restarts. Operators use an ASP.NET Core dashboard with login (Identity) and live updates (SignalR). Separate Windows workers handle vision-language-model checks and slicing. Jobs and audit history live in PostgreSQL.

**My part:** the Pi service and the dashboard. On the Pi I built bed-clearance checks before a print is released, cooldown sampling on its own timing, and checks for whether the printer is idle. On the dashboard I added the features and their regression tests. I also worked on the CI scripts.
`Raspberry Pi 5` `Python` `FastAPI` `ASP.NET Core` `SignalR` `PostgreSQL` `Moonraker` `GitHub Actions`

#### 🍞 [Shelvy](https://github.com/NuLiVed/my-expo-app) · Thesis: bread freshness control with vision-based mold detection
ESP32 sensor and relay nodes watch and control storage conditions. A Raspberry Pi 5 runs a YOLO model, trained with Ultralytics and Roboflow and exported to ONNX, to spot early mold through OpenCV, and streams live video over MJPEG. Readings go to a backend on Vercel, and a React Native (Expo) app shows the dashboard, alerts, logs and device manager.
`ESP32` `Raspberry Pi 5` `YOLO` `ONNX` `OpenCV` `React Native` `Expo`

#### 🧧 [Heishou Ledger](https://github.com/NuLiVed/heishou-ledger) · Personal budgeting app *(in progress)*
Runs on Windows and Android. Tracks spending against budgets and projects bills, income and savings goals months ahead. Data stays on your own devices, and the PC and phone sync with each other directly over Tailscale, with no cloud or account.
`Flutter` `Windows` `Android` `Tailscale`

#### 🧮 [3DP Cost Calculator](https://github.com/NuLiVed/3DP-Cal) · Desktop pricing tool for 3D printing
Prices prints from material, weight, print time and electricity cost. Stores filament profiles in SQLite, exports PNG/PDF receipts with ReportLab and monthly CSV reports, and has tests in pytest.
`Python` `Tkinter` `SQLite` `ReportLab` `pytest`

### 📁 Earlier work

#### 📅 [DALLOH Workforce Platform](https://github.com/NuLiVed/DALLOH-Workforce-Platform-WebApp) · Internship at Nimbus Solutions
Built a reporting engine and an interactive CRUD calendar for an MVP productivity platform. Sped up data retrieval with EF Core and SQL grouping, and fixed layout issues with CSS Flexbox.
`C#` `ASP.NET Core MVC` `EF Core` `SQL Server`

#### ⠃ IoT-based refreshable Braille display
Turns digital text into physical Braille characters in real time with an Arduino Mega and UNO R4, as a portable reading aid for visually impaired users.
`Arduino Mega` `UNO R4` `C++`

<sub>I also contribute to private team projects in Vue/Strapi web development and Rust tooling.</sub>

---

### 📈 Revision history

| Rev | Date | Change |
|---|---|---|
| F | Nov 2026 | AutoPrint: Raspberry Pi printer controller, FastAPI, ASP.NET dashboard, PostgreSQL |
| E | Oct 2026 | Shelvy: trained YOLO and deployed it as ONNX on a Pi 5, built the Expo mobile app |
| D | Aug 2026 | 3DP Cost Calculator: Tkinter, SQLite, PDF export, pytest |
| C | May 2026 | Internship at Nimbus Solutions: ASP.NET MVC, EF Core, SQL Server |
| B | Nov 2025 | CI/CD pipelines with Docker and Jenkins |
| A | Aug 2025 | Studied for Cisco DevNet Associate (DEVASC) |

---

### 💻 Activity

<p align="left">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=NuLiVed&theme=dracula&hide_border=true&area=true" width="100%" />
</p>

---

<div align="center">

*"Building the future, one sensor and one line of code at a time."*

</div>
