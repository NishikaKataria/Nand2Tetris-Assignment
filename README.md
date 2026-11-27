# NAND2Tetris Assignment

**Course:** NAND2Tetris-I  
**Submitted by:** Nishika Chaudhary  
**Roll Number:** 2501420057  
**Program:** B.Tech CSE (Data Science)  
**Semester:** 3  
**University:** K.R. Mangalam University  

## Projects

### Project 1 – Boolean Logic
- HDL implementation of basic logic gates, multiplexers and demultiplexers.
- Project 1 PDF report.

### Project 2 – Boolean Arithmetic
- HDL implementation of HalfAdder, FullAdder, Add16 and ALU.
- Project 2 PDF report.

### Project 3 – Sequential Logic
- HDL implementation of Bit, Register, RAM8, RAM64, RAM512, RAM4K, RAM16K and PC.
- Project 3 PDF report.

## Capstone Project – Make the Computer Draw a Box
The capstone project consists of three parts: building the Hack computer, developing a Python assembler and displaying a keyboard-controlled box on the screen.

### Part A – Hardware Implementation

- CPU.hdl
- Memory.hdl
- Computer.hdl
All five hardware tests were completed successfully:
CPU, Memory, ComputerAdd, ComputerMax and ComputerRect.

### Part B – Python Assembler
- Developed a two-pass assembler using Python.
- Converts Hack assembly code (.asm) into 16-bit machine code (.hack).
- Successfully tested Add.asm, Max.asm, Rect.asm and Pong.asm against the official Nand2Tetris assembler.
- Generates symbols.txt containing labels, variables and their addresses.

### Part C – Draw a Box
- K Value: 57
- Box Width: 32 pixels
- Box Height: 20 pixels
- Starting Row: 57
- Starting Screen Address: 18208

A black box appears when any keyboard key is pressed and disappears when the key is released.
The Box.asm program was converted into Box.hack using the Python assembler and successfully tested in the CPU Emulator.

### Capstone Folder Structure
- capstone/
  - Part_A/ – Hardware HDL files
  - Part_B/ – Python assembler, test files and symbols.txt
  - Part_C/ – Box.asm, Box.hack and symbols.txt

## Tools Used
- Nand2Tetris Hardware Simulator
- Nand2Tetris Assembler
- Nand2Tetris CPU Emulator
- Python
- Visual Studio Code
- GitHub

## Purpose
This repository contains the HDL implementations, assembly programs, Python assembler and project reports completed as part of my NAND2Tetris coursework.
These projects helped me understand digital logic, computer architecture, machine language and the working of a computer from hardware to software.


