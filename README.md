Building My Own Cyberdeck – Raspberry Pi 5 Project
Project status: In Development  
Platform: Raspberry Pi 5  
Project type: DIY Portable Computer / Cyberdeck  
Build approach: Designed and assembled at home
---
🚀 1. Project Vision
My goal is to build a fully customised cyberdeck from the ground up, using a Raspberry Pi 5 as its core computing system.
The idea is to create a portable, versatile and expandable computer, built entirely at home.
I want to explore the possibilities of an open computing platform, experiment with different software and hardware, and gradually transform the system into something uniquely my own.
This project is about more than just building a computer. It's about learning, experimenting, problem-solving and discovering just how much can be achieved with an open system.
The possibilities for this project are practically endless, and I'm excited to see where it takes me.
---
🛠️ 2. Initial Hardware
I've started by sourcing the essential components needed to bring the cyberdeck to life.
Current Hardware Inventory
Component	Specification
Main computer	Raspberry Pi 5
Display	MHS 3.45-inch IPS touchscreen
Keyboard	Rii Mini X1 with integrated mouse/touchpad
Storage	SanDisk Extreme Pro 64GB microSD
Cooling	Official Raspberry Pi 5 Active Cooler
Power	Raspberry Pi power supply
Enclosure	Fishing tackle box storage case (planned)
These components form the foundation of the project, with plenty of room for future upgrades and modifications.
---
💻 3. Initial Operating System Installation
My first major milestone was getting the Raspberry Pi 5 up and running.
I began by using Raspberry Pi Imager on my Windows laptop to install the operating system onto my SanDisk Extreme Pro 64GB microSD card.
During the imaging process, I configured several important settings:
Wi-Fi network name and password.
Raspberry Pi username and password.
SSH remote access.
Custom hostname.
These settings were important because I wanted to be able to access and manage the Raspberry Pi remotely from my laptop.
After preparing the microSD card, I inserted it into the Raspberry Pi 5 and attempted to boot the system.
However, I encountered some initial problems.
---
🔧 4. Windows microSD Troubleshooting
During the initial setup, I experienced difficulties locating the microSD card through the normal Windows File Explorer interface.
To investigate the issue, I used Windows Disk Management to locate and inspect the storage device.
This allowed me to investigate the card outside the usual file browsing interface and continue working through the installation and configuration process.
I also rewrote the microSD card using Raspberry Pi Imager to ensure that the operating system and SSH configuration were correctly prepared.
This was a useful introduction to Windows storage management and troubleshooting removable storage devices.
---
🌐 5. Network Discovery and SSH Configuration
Once the Raspberry Pi was configured with Wi-Fi and SSH, I needed to establish a remote connection from my laptop.
I used Windows Terminal and command-line tools to investigate the local Wi-Fi network.
This involved using ping commands to test connectivity and identify the Raspberry Pi on the network.
After establishing the correct network address, I used SSH to connect remotely.
The SSH connection allowed me to access the Raspberry Pi's Linux terminal directly from my Windows laptop.
Remote Development Workflow
My intended development workflow became:
Connect my laptop to the local Wi-Fi network.
Open Windows Terminal.
Establish an SSH connection to the Raspberry Pi.
Access the Raspberry Pi's Linux terminal remotely.
Install software and configure the system.
Write and test code directly on the Raspberry Pi.
This meant I could use my laptop as my main development workstation rather than relying entirely on the small touchscreen and keyboard.
---
🖥️ 6. MHS 3.45-inch IPS Display Troubleshooting
One of the biggest initial challenges was getting the MHS 3.45-inch IPS display working correctly.
The Raspberry Pi 5 supports different display interfaces, including DSI and HDMI, while smaller third-party displays can use different hardware interfaces and require additional software.
My display was not working correctly during the initial boot.
I therefore started investigating the problem through the microSD card's configuration files.
I removed the microSD card, connected it to my Windows laptop and examined the available configuration text files.
I then continued troubleshooting through the Raspberry Pi terminal using the SSH connection.
Installing Additional Display Software
During this process, I remember using Git to download additional software from GitHub.
The repository we identified during the reconstruction of this process was:
`https://github.com/goodtft/LCD-show`
The installation process likely involved commands similar to:
bash
```
sudo apt update
sudo apt install git -y

```
Downloading the repository:
bash
```
git clone https://github.com/goodtft/LCD-show.git

```
Entering the directory:
bash
```
cd LCD-show

```
And running a display installation script, which I remember as:
bash
```
sudo ./LCD35-show

```
This is the likely installation sequence, although the exact script and compatibility with my particular MHS display still need to be verified.
The additional display software and configuration were necessary to get the screen working correctly.
Successful Display Configuration
After working through the software installation and troubleshooting, I eventually reached the point where the Raspberry Pi successfully booted into the display environment.
The following components are now working:
MHS 3.45-inch IPS display.
Touchscreen functionality.
Rii Mini X1 keyboard and integrated touchpad.
Milestone achieved: The touchscreen and keyboard are working correctly, and the Raspberry Pi boots into its working display environment.
---
🔌 7. Boot Configuration and Automatic Startup
Another part of the troubleshooting process involved getting the Raspberry Pi to start correctly with the display.
I remember having to complete additional commands through the SSH terminal before everything worked.
The final installation step appeared to resolve the startup problem, allowing the Raspberry Pi to boot automatically into its working display environment.
Potential configuration areas involved include:
Display driver installation.
Boot configuration.
SPI interface configuration, if required by the display.
Display orientation.
Touchscreen configuration.
Hardware initialisation during startup.
The precise changes still need to be recovered or verified.
---
🧠 8. What I've Learned So Far
Even at this early stage, the project has introduced me to several practical areas of computing and system administration.
Some of the skills I've started developing include:
Raspberry Pi operating system installation.
Raspberry Pi Imager.
Windows Disk Management.
Windows Terminal.
Linux terminal commands.
MicroSD card configuration.
Network connectivity and IP addressing.
Ping commands and network investigation.
SSH remote access.
Git and GitHub repositories.
Software installation through the Linux terminal.
Display drivers and hardware compatibility.
Troubleshooting through configuration files.
Remote software development.
Every problem has presented another opportunity to learn something new.
---
📦 9. The Enclosure – Fishing Tackle Box Conversion
One of the more interesting aspects of this project will be the physical enclosure.
Rather than purchasing a dedicated cyberdeck case, I'm planning to repurpose a fishing tackle box storage case to house the complete system.
The intention is to create a compact and portable cyberdeck while making the most of the available internal space.
Potential modifications and considerations include:
Secure mounting for the Raspberry Pi 5.
A custom mounting position for the touchscreen.
Space for the Rii Mini X1 keyboard.
Internal cable management.
Adequate ventilation for the Raspberry Pi Active Cooler.
Power supply and potential battery integration.
Accessibility for future upgrades and modifications.
This part of the project will involve creative problem-solving, especially when working out how to arrange all the components within the enclosure.
---
🔮 10. Future Possibilities
The long-term possibilities for this cyberdeck are virtually endless.
I want to continue experimenting with the Raspberry Pi 5 and explore different ways of expanding its capabilities.
Some potential future developments include:
Custom cyberdeck enclosure modifications.
Portable battery power solutions.
Additional hardware interfaces.
Custom software environments.
Networking and system administration tools.
Programming and development environments.
Custom dashboards and interfaces.
Further hardware modifications and accessories.
Exploring Linux and open-source software.
Experimenting with automation and custom scripts.
These are ideas to explore as the project develops rather than a fixed specification.
I want the cyberdeck to evolve naturally as I learn more and discover new things I can do with it.
---
📖 11. Project Philosophy
I am building this project from home, learning as I go and documenting the process along the way.
I don't want this to simply be a finished piece of hardware.
I want it to be an evolving project that allows me to experiment, make mistakes, solve problems and develop new technical skills.
The Raspberry Pi 5 provides an open platform with enormous potential, and I'm enjoying discovering just how much can be achieved with it.
From the initial hardware assembly and operating system installation to troubleshooting display drivers, configuring SSH and exploring remote development, every stage is part of the journey.
This is only the beginning.
More updates, experiments, configurations, hardware modifications and developments will be documented as the cyberdeck evolves.
---
📁 12. Suggested GitHub Repository Structure
As the project grows, I plan to organise the repository so that other people can follow the development process and potentially recreate parts of the build.
text
```
raspberry-pi-5-cyberdeck/
│
├── README.md
├── BUILD_LOG.md
├── HARDWARE.md
├── SOFTWARE.md
├── TROUBLESHOOTING.md
│
├── documentation/
│   ├── operating-system-installation.md
│   ├── display-setup.md
│   ├── ssh-configuration.md
│   └── enclosure-design.md
│
└── images/
    ├── initial-hardware/
    ├── raspberry-pi-setup/
    ├── display-configuration/
    └── cyberdeck-build/

```
The intention is to maintain a detailed development journal documenting the commands, configurations, hardware changes, problems and solutions encountered throughout the project.
The ultimate goal is to build a fully customised, portable Raspberry Pi 5 cyberdeck from scratch, while documenting the entire journey from the first installation to the finished machine.
