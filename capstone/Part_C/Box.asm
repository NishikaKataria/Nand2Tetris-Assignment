// K = 57
// Starting row = 57
// Width = 32 pixels
// Height = 20 pixels
// Starting address = 18208

(START)

// Check keyboard
@KBD
D=M
@WHITE
D;JEQ

// Key pressed: black box
@color
M=-1
@DRAW
0;JMP

(WHITE)

// Key released: clear box
@color
M=0

(DRAW)

// Starting screen address
@18208
D=A
@addr
M=D

// Number of rows
@20
D=A
@rows
M=D

(LOOP)

// Draw first 16 pixels
@color
D=M
@addr
A=M
M=D

// Draw next 16 pixels
@addr
A=M+1
M=D

// Move to next screen row
@32
D=A
@addr
M=D+M

// Decrease row counter
@rows
MD=M-1
@LOOP
D;JGT

// Check keyboard again
@START
0;JMP