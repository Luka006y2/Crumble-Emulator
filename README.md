![Release](https://img.shields.io/github/v/release/Luka006y2/Crumble-Emulator?include_prereleases)
[![Project Status: WIP – Initial development is in progress, but there has not yet been a stable, usable release suitable for the public.](https://www.repostatus.org/badges/latest/wip.svg)](https://www.repostatus.org/#wip)
![License](https://img.shields.io/github/license/Luka006y2/Crumble-Emulator)
![Issues](https://img.shields.io/github/issues/Luka006y2/Crumble-Emulator)
![Stars](https://img.shields.io/github/stars/Luka006y2/Crumble-Emulator)

![Windows](https://img.shields.io/badge/Windows-Supported-0078D6?logo=windows&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-Untested-FCC624?logo=linux&logoColor=black)
![macOS](https://img.shields.io/badge/macOS-Untested-000000?logo=apple&logoColor=white)

<div align="center">
    <h1 align="center">Crumble Emulator</h1>
    <p align="center"><!--Subtitle here--></p>
</div>


<h2>Overview</h2>
<!--(GET AN IMAGE HERE ASAP!)-->
<p><strong>Crumble Emulator</strong> is a <strong>free, open-source tool</strong> that helps students practice block-based coding outside the classroom.</p>
<p><a href='https://redfernelectronics.co.uk/crumble/'>Crumble</a> is an excellent tool to teach coding, although there's a problem: Crumble equipment is often kept at school due to budget constraints and risk of damage. Crumble Emulator bridges that gap by providing students with a virtual environment where they can test their code, experiment with various <i>Crumbs</i> (Crumble equipment add-ons, such as motors or servomotors), and receive tailored feedback on mistakes (like misplaced cable connections).</p>
<p>Overall, Crumble Emulator intends to serve as a practice aid, not as a replacement for Crumble hardware, as it cannot model real-world applications such as growing a plant under a <i>Sparkle's</i> (RGB LED Crumb) light or making a lightweight vehicle using DC Motors.</p>

<h2>Related Documents</h2>
<p>Documents associated with Crumble Emulator can be found in the root of this repository, and are:<br>
- <b>CHANGELOG.md</b>. Contains a list of all releases since v1.0.0-alpha.4 listing additions, changes, deprecations, removals, fixes, and security-related concerns.<br>
- <b>CODE_OF_CONDUCT.md</b>. Contains the conduct expectations for all members of the Crumble Emulator community..<br>
- <b>CONTRIBUTING.md</b>. Contains .<br>
- <b>COPYING</b>. Contains a copy of the GNU General Public License version 3.0 (GPLv3), under which Crumble Emulator is licensed.<br>
- <b>README.md</b>. The very document you are now reading. Contains a description of the project and practical aspects (such as related documents, installation...).<br>
- <b>SECURITY.md</b>. Contains the Crumble Emulator Security Policy, detailing the process around reporting a security vulnerability within our software.</p>

<h2>Getting Started</h2>
<p>Crumble Emulator intends to be distributed as a standalone executable (.exe file), although it will be first released as such in version 1.0.0. You can check published builds on <a href='https://github.com/Luka006y2/Crumble-Emulator/releases'>Crumble Emulator Relases</a> page on GitHub.</p>
<p>Until then, you may run the latest build of the repository on your device using Python 3.14 using the following commands:</p>
<pre><code>git clone https://github.com/Luka006y2/Crumble-Emulator/
cd Crumble-Emulator
pip install PySide6
python main.py</code></pre>
<p>Please note the application has only been tested for Windows 11. Other Operating Systems may encounter OS-specific bugs: feel free to <a href='https://github.com/Luka006y2/Crumble-Emulator/issues/new'>open a GitHub issue</a> if you encounter them!</p>





<h2>Acknowledgements</h2>
<p>We would like to acknowledge a few people and websites for making Crumble Emulator possible as you can see it today. To thank them, their names (or preferred name/handle) are listed below:</p>
<h3>Dependencies</h3>
- <b>The team at Qt for Python</b> for creating PySide6, which provided the framework necessary to create our program's GUI <i>(Graphical User Interface)</i>. PySide6 is used under the GNU General Public License verion 3.0 (GPLv3), for further information please refer to <a href='qt.io/licensing'>qt.io/licensing</a>.<br>
- <b>The Python Software Foundation (PSF) and the Python community</b> for continuously developing and maintaining this amazing yet easy programming language, without which the development of Crumble Emulator wouldn't have been possible. Please visit <a href='python.org'>python.org</a> for more information.

<h3>Graphical Assets</h3>
- Image of the <b>Crumble Board</b>: <i><a href='https://redfernelectronics.co.uk/crumble/'>https://redfernelectronics.co.uk/crumble/</a></i><br>
- Image of a <b>DC motor</b>: <i><a href='https://projects.raspberrypi.org/en/projects/getting-started-crumble/8'>https://projects.raspberrypi.org/en/projects/getting-started-crumble/8</a></i><br>
- Image of a <b>Brass-colored gear</b>: <i>Designed by Magnific, <a href='https://www.magnific.com'>https://www.magnific.com</a></i>

<h3>Documentation Inspiration</h3>
- <b>CHANGELOG.md:</b> <i><a href='https://keepachangelog.com'>keepachangelog.com</a>.</i><br>
- <b>CODE_OF_CONDUCT.md:</b> <i><a href='https://www.contributor-covenant.org'>Contributor Covenant's website</a>.</i><br>
- <b>CONTRIBUTING.md:</b> <i><a href='https://github.com/thoughtbot/templates/blob/main/CONTRIBUTING.md.template'>Thoughtbot's CONTRIBUTING.md.template</a>.</i><br>
- <b>README.md:</b> <i><a href='https://github.com/banesullivan/README'>Bane Sullivan's "How to write a good README"</a>.</i><br>
- <b>SECURITY.md:</b> <i><a href='https://safeguard.sh/resources/blog/write-a-security-md-for-your-open-source-repo'>SafeGuard's SECURITY.md writing guide</a>, <a href='https://safeguard.sh/resources/blog/how-to-write-a-vulnerability-disclosure-policy-developers-respect'>SafeGuard's Vulnerability Disclosure Policy writing guide</a>, and <a href='https://disclose.io/'>disclose.io</a></i>.

<h3>Special Thanks</h3>
- <b>To Cecilia and everyone else who I taught Crumble</b> <i>for inspiring me into developing this project with the purpose of helping her and all of the others learn Crumble in an easy way.</i><br>
- <b>To Fernando</b> <i>for convincing me to learn Python in a car trip and always listening to my crazy ideas. Shoutout to <a href='https://www.youtube.com/watch?v=nKPbfIU442g'>Dalto's Python Course on YouTube!</a></i><br>
