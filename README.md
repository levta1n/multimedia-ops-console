# multimedia-ops-console
Lightweight Python GUI tool to simplify live worship multimedia operations. Controls multiple apps and drivers efficiently.

⚠️ Environment-specific; for showcase only.

<br>

**Problems Addressed**

- Eliminates the need for operators to manually set up the multimedia workspace before each service.

- Reduces operator stress so they can focus on preparing lyrics, backgrounds, images, and announcement videos.

- Prevents disruptions caused by manual setup errors or application crashes.

  <br>

In our church’s multimedia team, operators are responsible for handling lyrics, backgrounds, live streaming, and visual layouts during worship services. Traditionally, this workflow required juggling multiple applications and drivers:

⚪ Driver: Amyuni Virtual Display

⚪ Software: Streamlabs, OBS, EasyWorship, and a web browser

The complexity and the need for quick responses (especially when crashes occur mid-service) motivated me to develop a tool that makes the operator’s job faster and less error-prone.

<br><br><br>

**🚀 Project Evolution**

**Phase 1 (Initial approach – not used anymore)**

> Manual workflow: enabling drivers via CMD and launching applications one by one, then configuring layouts manually.

<br>

**Phase 2 (Batch automation – still in use)**

> Introduced a batch script to handle driver enabling and app launching in one go. While faster, this approach had a drawback: if one issue occurred mid-service, the script would close everything at once, directly disrupting the church worship service.

<br>

**Phase 3 (Current project – Python GUI Controller With PySide6)**

Developed a Python application with PySide6 for GUI and psutil for OS-level process control.

> Operators now have a simple control panel with buttons to launch, close, or switch applications individually.

> More flexible and fault-tolerant compared to the batch solution.

> Still specific to my church’s setup, but serves as a neat case study in workflow automation with Python.

<br><br><br><br><br>

**⚠️ Disclaimer**

This repository is public for portfolio and showcase purposes only. It is not meant to be a plug-and-play solution for different environments, since it is tightly scoped to a specific multimedia setup. Anyone interested in adapting it should understand the source code and adjust accordingly.
