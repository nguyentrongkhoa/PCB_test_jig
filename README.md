# 🌍Overview of testing setup

Our testing procedure includes 2 parts:

1️⃣ Hardware: a mechanical bed-of-nails (BoN) test jig

2️⃣ Software: the programming of the [Analog Discovery 3](https://digilent.com/reference/test-and-measurement/analog-discovery-3/start)

<details>
<summary><h1>Bed-of-nails test jig</h1></summary>
  
## Hardware requirements
To assemble the aforementioned BoN test jig, make sure you have the following things ready:
- [x] 2 [Adafruit 2x3 through hole pogo pins](https://www.adafruit.com/product/5382)
- [x] A 3D-printed base plate that hosts the pogo pins (.3MF file in this folder)
- [x] 4 M3x30mm screws to connect the top and bottom halves of the test jig
- [x] 4 M3x12mm screws to assemble the (PCB-carrying) top part of the test jig
- [x] 4 M3 hex nuts 
- [x] Glue
- [x] A tripad perboard
- [x] 2 5-pin male headers
- [x] 9x35mm compression spring (Druckfedern). I used the ones from [here](https://www.amazon.de/teiliges-Feder-Sortiment-Schwingfedern-Aufbewahrungsbox/dp/B0CLR4B59K?crid=34IUS5NOZAAJG&dib=eyJ2IjoiMSJ9.taKBSwTB0-VUoUnn-5AKwSiJjSWQgy8xFM4h-ep6Ah0Zs48VeI_foIPQHIsBCiRBgRFPHiMg4AX6C9iVUlRGpbcYSh5p0xR2ZVDdNNTsY-xP92OV-q1bdTpvzuhNE_3o6lCI45sjtxLbuRp2fGPwYDKg64m3CTyNcRSfMCA1H9yfm5up8iEyQKitvYbjADL71OqCFe5-u1J5b0ktdu1XtGM3p4rSLbXqzHd795nXDlk32fgKLHFuSRxWQ6Wem8c77iNg7maNznYtCVJ7B0xcOFbBzqFv1YmFsN79S5Zevl0.NJxXl08zN7JkhR1X9LFUlrYkvd7RpSju3_ZQziCQzrE&dib_tag=se&keywords=spring+assortment&qid=1764669798&sprefix=spring+ass%2Caps%2C246&sr=8-8). To ensure that the clamping force pressing the pogo pins against the test pads on the PCB suffices, use at least 4 springs. There are a total of 6 spring holders on test_jig_bottom

## Assembly 
### Tripad perfboard
0️⃣ Solder the 2 2x3-pogo pins to the tripad board first and then the pin headers according to this schematic, otherwise the perfboard would not fit onto the rectangular slots and holes on the top part of the test jig (the board shown here has the exact dimension as the one used in the test)

<p align="center">
  <img src="\\images\\test_jig_perfboard.png" width="60%">
</p>

ℹ️ The 2 black wires represent the position of the pogo pins, with the top of the pins pointing out of the plane towards you

ℹ️ The two pin headers should point in the opposite direction of the pogo pins, so that the headers can connect to the AD3

### 3D-printed test jig
1️⃣ Take test_jig_bottom and glue the M3 hex nuts into the 4 slots in the shafts in the corners. Make sure there is no glue liquid in the hole of the nuts, which could prevent the screws from going through  

2️⃣ Insert the compression springs into the spring holders. There are 6 holders, 2 on the top, 4 on the bottom; however 2 springs on the top and 2 on the bottom would suffice already

<p align="center">
  <img src="\\images\\spring_holders.png" width="60%">
</p>

❗Note that the top part has to be cut in the slicer at h=1.7mm (perfboard thickness) due to its geometry

<p align="center">
  <img src="\\images\\print_2_parts.png" width="24%">
  <img src="\\images\\cut_in_slicer_1.png" width="24%">
  <img src="\\images\\cut_in_slicer_2.png" width="24%">
  <img src="\\images\\cut_in_slicer_3.png" width="24%">
</p>

3️⃣ Take the 2 halves making up test_jig_top and use 4 M3x12mm screws and 4 hex nuts to mount them together. For this, use the through holes organized in groups of 5 and **NOT** the 4 holes in the corners

<p align="center">
  <img src="\\images\\assemble_top.png" width="60%">
</p>

### Putting everything together
4️⃣ Connect the desired pins on the pin headers to the oscilloscope measuring channel, since the wires and pins are barely accessible after the complete assembly process

5️⃣ Put 4 M3x30mm screws through the 4 corners of test_jig_top

<p align="center">
  <img src="\\images\\assemble_top.png" width="60%">
</p>

6️⃣ Place and suspend the perfboard on the springs, put test_jig_top on top and align the perfboard so that the pogo pins sit flush in the intended slot. If done correctly, the pogo pins should stick out around 1mm above test_jig_top's top surface

<p align="center">
  <img src="\\images\\pogo_pins.png" width="60%">
</p>

7️⃣ Align and screw the M3x30mm screws to the corresponding hex nuts on test_jig_bottom. The screws sink at least 5mm so that the springs can push against the perfboard with enough force in order for the pogo pins to contact the test pads on the PCB

<p align="center">
  <img src="\\images\\M3_hex_nuts.png" width="60%">
</p>

8️⃣ Place the PCB to be tested into the slot on test_jig_top with the corresponding outline. The outline is fairly tight, hence some force is required to snap the PCB in and ensure it can stay in position despite the force coming from the pogo pins. This completes the assembly process

<p align="center">
  <img src="\\images\\M3_hex_nuts.png" width="48%">
  <img src="\\images\\snap_pcb.png" width="48%">
</p>

🎇 Here are some photos for reference of the assembled test jig

<p align="center">
  <img src="\\images\\test_jig_overview.jpg" width="60%">
</p>

<p align="center">
  <img src="\\images\\test_jig_top.jpg" width="30%">
  <img src="\\images\\test_jig_bottom.jpg" width="30%">
  <img src="\\images\\pogo_2.jpg" width="30%">
</p>

<p align="center">
  <img src="\\images\\test_jig_middle.jpg" width="48%">
  <img src="\\images\\pogo_1.jpg" width="48%">
</p>


## Additional resources
For more information, please consult the following resources:
1. [How to design custom PCB bed-of-nails test fixtures](https://www.youtube.com/watch?v=jEBBgkq-HaY)
2. [Using Fixtures for Critical PCB Testing, Programming and Debugging](https://www.youtube.com/watch?v=YKuUM8z1n0Q)
3. [Basic PCBA design test DFT guide](https://www.fixturfab.com/articles/basic-pcba-design-test-dft-guide)
4. [Functional test system overview](https://www.fixturfab.com/articles/functional-test-system-overview)
5. [Selecting test probes and receptacles](https://www.fixturfab.com/articles/selecting-test-probes-and-receptacles)
6. [Creating test points CSV file](https://www.fixturfab.com/articles/creating-test-point-csv-file)
7. [Writing PCBA functional test specification](https://www.fixturfab.com/articles/writing-pcba-functional-test-specification)

</details>

<details>
<summary><h1>Analog Discovery 3</h1></summary>

## ⚙️Software installation

⬇️ Download WaveForms from the official Digilent website

❗ Note that the installation of WaveForm also includes WaveForms SDK

## 📁Project structure overview
- ```/custom_code```: the most important folder, since it contains ```main_test.py```, where our testing procedure is defined and implemented
- ```/github_sample_code```: python wrapper for WaveForms SDK. This folder should be consulted when writing new code
- ```/sample_code```: is only included for the sake of completeness and hence rather unimportant 

## 🧪Test script and procedure
- The most important inside ```/custom_code``` is ```main_test_with_threads.py``` 
- This main test is divided into 2 threads: one to measure analog signals (using the 2 scope channels) like BAT+, V_CHG, V_LOAD, FAN+ ...; one to measure digital signals like PWM_FAN
- For analog signals, a measurement is carried out every second (to facilitate plotting). This parameter should only be changed after thorough consideration
- Each test writes its results into 2 files in the ```/custom_code/test_results``` folder (for analog and digital), which can be plotted by running ```main_test_visualizer.py```
- A test is terminated properly by pressing Ctrl-C in the terminal to generate a KeyboardInterruptError
- Before running any script, search for comments with **TODO** that provide instructions on which variables to change when starting a new test 
(e.g test number, output CSV file name ...). Failing to do this could lead to important test results being inadvertently overwritten❗❗❗
- Remember to change the settings on your computer so that the screen stays on for the entire duration of the tests. A screen timeout will 
disconnect the AD3 ❗❗❗

ℹ️ For reference, the test jig was 3D-printed with a BambuLab A1 Mini 

ℹ️ Longer tests can also be done in multiple sessions if your computer needs recharging in between. When measuring battery charge/discharge time
for example, terminate the test when the computer battery is low, after that disconnect the battery from the PCB to make sure we can pick up where we left off. Reconnect the battery when the computer is ready and run the test without changing the TEST_NUMBER parameter, so that new results can be appended to an already existing file. 

ℹ️ For longer tests, it is advisable to get a [USB-C active hub](https://www.amazon.de/UGREEN-Hochgeschwindigkeits-Multiport-Splitter-Chromebook/dp/B0D9Q9WCLX?crid=105SD92TV7S2M&dib=eyJ2IjoiMSJ9.xvVcLlyX0KqnIA9dki-sERqMl6AuVAlVfRG3TPZemKRTT8uZLscdalaw0a4USLF7s2aie62Jz6sroqxezcVi312D4Zpl_B8tLh4fIbps7LN5CDYo8oxy6ZwsM8f8cVgKnnFEuQvnkH6FZ3YKj9dZHvrTrMqdv3bNaCGT2fAD_4jnzNeBM8iCVsd8a7zKCctp_EzVapIaoagaAQkx5aaCMz6bHIrA_6-nLoXpmemKiHA.JdjsSRYnFO0vb1vGIfAbnHw-QecL28DsyCn8um42MsU&dib_tag=se&keywords=usb+c+active+hub&qid=1764682085&sprefix=%2Caps%2C723&sr=8-4) if your computer only has one USB-C port so that the AD3 does not prevent the computer from being charged

## Additional resources
For more information, please consult the following resources:
1. [Getting started with the Analog Discovery 3](https://digilent.com/reference/test-and-measurement/analog-discovery-3/start)
2. [Getting started with WaveForms SDK (Python)](https://digilent.com/reference/test-and-measurement/guides/waveforms-sdk-getting-started)
3. [WaveForms SDK Python Github repository](https://github.com/Digilent/WaveForms-SDK-Getting-Started-PY)

</details>

<details>
<summary><h1>🧪Tests</h1></summary>

❗All the test results were obtained with a  with a W01-P-H03-S01 PCB and **NOT** a PCB from the H04 series

<p align="center">
  <img src="\\images\\test_pcb.jpg" width="60%">
</p>

## Overview
|**Test number** | **Description**| **Signals measured**
|---------------|--------------------|-----------------|
|1|Normal operation with the battery not fully charged|BAT+ and V_LOAD
|3|Turbo mode on an almost empty battery              |BAT+ and V_LOAD
|5|Turbo mode on a fully charged battery              |BAT+ and V_LOAD
|6|Charging an empty battery                          |BAT+ and V_CHG
|7|Normal operation with the battery fully charged    |BAT+ and V_LOAD
|8|Charging an empty battery                          |BAT+ and V_CHG
|9|Turbo mode on a fully charged battery              |BAT+ and FAN+
|10|Turbo mode when charging an empty battery         |BAT+ and V_CHG
|11|Turbo mode on an almost fully charged battery     |BAT+ (ignore V_LOAD in the plot for this test)
|12|Normal mode on a fully charged battery            |BAT+ and V_LOAD
|13|Charging an empty battery                         |BAT+ and V_CHG
|14|Turbo mode on a fully charged battery             |BAT+ and V_LOAD

For reference, the 3 modes of operation shall be listed here:

|**Mode**|**PWM duty cycle**|**Indicators**|**How to enter the mode**
|---------------|--------------------|-----------------|--------------|
|Silent|28|LED slowly flashing with intensity ramping up and down|Press user button once while in normal mode
|Mode|38|LED does not flash and stays constant|On startup
|Turbo|48|LED rapidly flashing with constant brightness|Quick double press of the user button 

**NOTE** - tests 1-10 were done with the [orange fans](https://descapde.sharepoint.com/sites/DesCap/Freigegebene%20Dokumente/Forms/AllItems.aspx?id=%2Fsites%2FDesCap%2FFreigegebene%20Dokumente%2FGeneral%2F50%5FProdukt%2FQualit%C3%A4tsmanagement%2F09%20L%C3%BCfter%2FMG4010HH12BX%20V1%20Orange&viewid=199314f1%2Dce72%2D459c%2Db586%2D4da20176bbf2&CT=1746684483791&OR=OWA%2DNT%2DMail&CID=77217c10%2Da93b%2D1446%2Df8e3%2D2469f5eee701&sharingv2=true&fromShare=true&at=9&FolderCTID=0x012000A3DC0C4378D00A4D80B06F286F0BB233), everything after that with [blue fans](https://descapde.sharepoint.com/sites/DesCap/Freigegebene%20Dokumente/Forms/AllItems.aspx?id=%2Fsites%2FDesCap%2FFreigegebene%20Dokumente%2FGeneral%2F50%5FProdukt%2FQualit%C3%A4tsmanagement%2F09%20L%C3%BCfter%2FMG4010HH12BX%20V2%20Blue&viewid=199314f1%2Dce72%2D459c%2Db586%2D4da20176bbf2&CT=1746684483791&OR=OWA%2DNT%2DMail&CID=77217c10%2Da93b%2D1446%2Df8e3%2D2469f5eee701&sharingv2=true&fromShare=true&at=9&FolderCTID=0x012000A3DC0C4378D00A4D80B06F286F0BB233)

## Results and comments
- A fully charged battery lasts around 3 to 3.5 hours in turbo mode and around 5.5 hours in normal operation
- Silent mode lasts 11 hours
- Charging a completely empty battery takes about 2 hours
- The indirectly "measured" charging current I_CHG is about 880mA, which is very close to the typical value given in the datasheet of the chip BQ24072 (890mA)
- The 12V voltage regulator for the fans shows virtually no output drop up until failure

</details>

<details>
<summary><h1>✅TODOs for next version</h1></summary>

- [ ] Redesign so that the pins on the perfboard can be wired more easily (maybe replace the entire test_jig_bottom with a breadboard to host the perfboard)
- [ ] Add a clamping mechanism to keep the PCB from popping out due to longer exposure to the pogo pins' spring force
- [ ] Migrate the CAD design from SolidWorks to Fusion360 or another open-source software

</details>





