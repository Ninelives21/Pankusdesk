# Figure register — pages 1–35

- Page 4: `assets/teacher-class-notes/pps-u1-p004-f01.png` — Three steps grouped with a brace labelled Pseudo code. (new redraw; repository integration review pending)
- Page 10: `assets/teacher-class-notes/pps-u1-p010-f01.png` — b remains 2; a changes from 4 to 5. (new redraw; repository integration review pending)
- Page 11: `assets/teacher-class-notes/pps-u1-p011-f01.png` — 0010 shifted right by two bits to 0000. (new redraw; repository integration review pending)
- Page 11: `assets/teacher-class-notes/pps-u1-p011-f02.png` — a=0010; b=0011; AND=0010; OR=0011. (new redraw; repository integration review pending)
- Page 12: `assets/teacher-class-notes/pps-u1-p012-f01.png` — 0011 shifted left by two bits to 1100 (12). (new redraw; repository integration review pending)
- Page 15: `assets/teacher-class-notes/pps-u1-p015-f01.png` — Three categories, with structures circled and arrow pointing towards user-defined category. (new redraw; repository integration review pending)
- Page 16: `assets/teacher-class-notes/pps-u1-p016-f01.png` — Separate 1-bit and 15-bit boxes. Sign labels 0/1; arrows from +3 and −3 point left to respective 15-bit fields. No inferred bit patterns inside the blank fields. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 17: `assets/teacher-class-notes/pps-u1-p017-f01.png` — True goes down to if block stat; false branches right and returns left to a circle; circle leads down to Stop. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 18: `assets/teacher-class-notes/pps-u1-p018-f01.png` — True leads down to if block statement. False branches right and down to else block statement. Both join below the if block, then Stop. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 20: `assets/teacher-class-notes/pps-u1-p020-f01.png` — Three conditions staggered diagonally. Each True path goes down to its own statement block; False goes right/down to the next condition, with a dotted continuation before else. Four block exits join a common circle before Stop. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 24: `assets/teacher-class-notes/pps-u1-p024-f01.png` — Start → Read a,b,c → if a>b. True tests a>c and False tests b>c. Their respective True/False outputs are a/c and b/c, four parallelograms. Common circular join leads down to Stop. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 25: `assets/teacher-class-notes/pps-u1-p025-f01.png` — Switch expression diamond → case value1 → case value2 → dotted continuation → default diamond, in the unmatched path. Matched branches go right to their statement blocks. Blocks exit through common right-hand line to Stop. (retained from user-approved pilot layout; individual semantic review not independently repeated)
- Page 30: `assets/teacher-class-notes/pps-u2-p030-f01.png` — Initialization → condition; true → body → update → condition; false → other statements. (new redraw; repository integration review pending)
- Page 31: `assets/teacher-class-notes/pps-u2-p031-f01.png` — Initialization → body → update → condition; true returns to body; false exits. (new redraw; repository integration review pending)
- Page 31: `assets/teacher-class-notes/pps-u2-p031-f02.png` — Initialization → condition; true → body → update → condition; false exits. (new redraw; repository integration review pending)
- Page 32: `assets/teacher-class-notes/pps-u2-p032-f01.png` — Sequence copied from transcription; technical review needed for initial condition check. (new redraw; repository integration review pending)
- Page 32: `assets/teacher-class-notes/pps-u2-p032-f02.png` — Start, initialize i and sum; test i≤20; true adds i and increments by 2; false displays sum and stops. (new redraw; repository integration review pending)
- Page 33: `assets/teacher-class-notes/pps-u2-p033-f01.png` — Start, initialize i and fact and read n; true multiplies and increments; false displays fact and stops. (new redraw; repository integration review pending)
- Page 34: `assets/teacher-class-notes/pps-u2-p034-f01.png` — Factors 1, 2 and 3 of 6 add to 6. (new redraw; repository integration review pending)

## PDF pages 036–045

- pps-u2-p038-f01: Start → initialize i=1 → i<=10; false exits; true tests i==5; true breaks and exits, false prints i then increments and returns to loop test. Programmatic NRS-style PNG; compare against original before publication.
- pps-u2-p040-f01: Start, initialize i=1, test i<=10; false exits; true tests i==5. True continues to i++; false prints i then i++; both return to loop test. Programmatic NRS-style PNG; compare against original before publication.
- pps-u2-p040-f02: Source alternative begins at i<=10; false goes to Stop; true tests i==5; true continues, false prints; both merge before i++ and return to loop test. Programmatic NRS-style PNG; compare against original before publication.
- pps-u2-p043-f01: Ten one-byte locations with printed address labels 100, 101, 102, 104, 106, 108; adjacent pairs grouped as s[0] through s[4]. Programmatic NRS-style PNG; compare against original before publication.
- pps-u2-p045-f01: Sequential 2-D array memory slots, addresses 100 and 102, row-major labels a[0][0] through a[0][3], a[1][0], ellipsis, a[2][0] through a[2][3]. Programmatic NRS-style PNG; compare against original before publication.


## PDF pages 046–055

- pps-u3-p052-f01: Source array states in sequence, with adjacent comparison brackets and annotations.
- pps-u3-p054-f01: Array states and minimum-index annotations, including overwritten 5 in iteration II read as 5 from context.
- pps-u3-p055-f01: Final three source array rows; bracket under last two cells retained as drawn. Swap annotation clipped at right edge.
Programmatic PNG redraws, source compared; independent NRS review pending.


## PDF pages 056–065

- pps-u3-p058-f01 — PDF p58: Insertion sort: four rounds, original intermediate array states, circled keys and partition lines. NRS-style raster redraw; independent visual review pending.
- pps-u2-p059-f01 — PDF p59: Input illustration: scanf stops at the space; gets takes the complete string. NRS-style raster redraw; independent visual review pending.


## PDF pages 066–075

- pps-u3-p074-f01: Margin memory illustration: x at address 50 stores 100; a at 100 stores 3; b at 200 stores 5; y at 250 stores 200; temp stores 3. Pointer expressions listed as in source. Programmatic NRS-style PNG; independent style/semantic review pending.


## PDF pages 076–085

- pps-u3-p076-f01: Recursive factorial call and return trace for 5; schematic raster redraw, independent visual review pending.
- pps-u3-p078-f01: Recursive Fibonacci trace for fib(2); schematic raster redraw, independent visual review pending.


## PDF pages 086–095

- pps-u4-p087-f01: Union storage (10 bytes) compared with structure storage (2 + 10 + 4 bytes), as illustrated in the notes. Programmatic PNG redraw, independent visual check pending.
- pps-u4-p090-f01: Structure and pointer memory sketch: addresses 50, 100, 150, 170, 200 and 300; faint middle addresses are uncertain. Programmatic PNG redraw, independent visual check pending.
- pps-u4-p091-f01: Pointer memory example: a at 50, c at 100, d stores 100 and b stores 50. Programmatic PNG redraw, independent visual check pending.
- pps-u4-p093-f01: Employee structure memory sketch: e3 at 100, e2 at 200, e1 at 300. Programmatic PNG redraw, independent visual check pending.
- pps-u4-p093-f02: Linked list e1 → e2 → e3; last link marked X. Programmatic PNG redraw, independent visual check pending.
- pps-u4-p094-f01: Linked-list sketch using addresses 100, 200 and 300; distinct from page 93. Programmatic PNG redraw, independent visual check pending.

## PDF pages 096–105

- p102: prg2.c → prg2.obj → prg2.exe, NRS-style programmatic PNG; independent style review pending. p100 comparison reproduced as HTML table, not a raster image.

## PDF pages 106–115

- pps-u5-p108-f01: File containing the character a; raster redraw, independent NRS review pending.
- pps-u5-p109-f01: Example file contents; raster redraw, independent NRS review pending.
- pps-u5-p115-f01: File example indicating 6th position; raster redraw, independent NRS review pending.

## PDF pages 116–125

- Page 121: Files f1 and f2; f1 contains Hello everyone. PNG redraw; visual semantics compared to original; independent style review pending.
- Page 125: Both #ifndef (if not defined) and #ifdef (if defined) should end by #endif. PNG redraw; visual semantics compared to original; independent style review pending.
