# Technical review log — pages 1–35

These are editorial review flags, not changes to the transcription. Validate before generating exam-ready answers.

| PDF page | Item to review |
|---|---|
| 1 | HDD/SDD as written; check whether SSD was intended. |
| 2 | Software classification says mainly two, but also lists programming and utility software; grouping not inferred from reverse-side ink, per user feedback. |
| 2 | OS example spelling “Anroid” and wording “Microsoft, Windows”; DOS expansion. |
| 3 | Statement about RD removing subdirectories/files conflicts with page 2's empty-directory description. Check command options and behavior before providing executable instructions. |
| 4 | “low level contact” retained as written; intended wording uncertain. |
| 5 | BCPL expansion and language history, spelling of Ken Thomson, and historical statements require verification before publication. |

| 6–7 | Turbo C conventions, getch syntax, scanf address argument, float/double precision. |
| 8 | Logical OR repeated row and identifier naming rules. |
| 9–10 | Unsequenced modifications of variables; handwritten results are not guaranteed. |
| 11–12 | Four-bit complement values 13 and 12 assume unsigned four-bit illustration; typical signed C int results are −3 and −4. Shift formulas need domain and overflow qualifications. |
| 13–14 | Conditional examples and equal-number cases. |
| 14 | Comma indicates a pause is an informal and inaccurate explanation; distinguish separator from comma operator. Address printing, sizeof format specifier and associativity. |
| 15 | Operator precedence, datatype classification, qualifiers, lowercase a ASCII value (97, not 99). |
| 16 | Datatype sizes, short int and negative integer representation. |
| 17 | Floating-point precision: digits, not bits. |
| 19 | Missing n argument in even-number printf. |
| 20–21 | Grade boundaries, especially 40. |
| 21–22 | Greatest of three numbers: equal inputs. |
| 24–25 | Switch-case definition and integer expressions. |
| 26 | Division/modulus by zero; integer division and multiline string formatting. |
| 27 | case 1+2 is valid as an integer constant expression; identifier length. |
| 32 | For-loop execution sequence illustration. |
| 33 | Negative factorial inputs and integer overflow. |
| 34–35 | Perfect number test accepts zero. |
| 35 | Extra semicolon after for; Fibonacci term count versus upper value. |


## User review clarifications
- Page 11: four-bit unsigned complement illustration; actual typical signed int complement of 2/3 is −3/−4.
- Page 14: comma as separator or operator, not execution pause. Preserve teacher wording.
- Pages 26–35 were not manually reviewed by user. Preserve as source transcription; verify before generating answers.


## PDF pages 036–045

- p36: palindrome program assumes nonnegative integers and can overflow on reversal.
- pp36–37: Armstrong example checks sum of cubes, suitable for three-digit numbers, not general digit-count definition; 156 is not Armstrong. The source does not assert it is.
- p37: braces may be omitted for a single controlled statement, not for every block or context.
- p38: omitted conio.h in source example; for and while flowcharts can be equivalent but continue semantics require care.
- pp38–39: prime program labels n<=1 prime; correct when preparing answers.
- p39: pencil factorial series is a separate margin annotation; final ellipsis inferred from visible dots. No relationship to prime test asserted.
- pp40–42: omitted headers in patterns retained. p41 first printf has no visible trailing space, though drawn output does; preserve both. p42 centered pattern has no program in source.
- p43: top date clipped. Array byte layout assumes two-byte int. Initialization is not inherently compile-time in every C context. Diagram labels reconstructed as address 100,101,102,104,106,108; unlabeled cells left unlabeled.
- p44: print example reads uninitialized local array; average program uses fixed 5-element storage and divisor 5.0 despite n input, no bounds check. Source uses an apparent overwritten s in sum; interpreted as s[i] from declaration and context. Linked list claim is contextual, not a universal fix.
- p45: handwritten sample matrix and later initializer use different values; kept separate. Syntax examples omit semicolon where absent in source. Memory sketch schematic; no extra address labels invented.
- Throughout: Turbo C conventions preserved; indentation and obvious capitalization/spacing normalized, crossed-out material omitted; no independent second reviewer.


## PDF pages 046–055

- 46–47: fixed array dimensions, no bounds checks or zero-subject validation; Turbo C conventions retained.
- 47–48: diagonal sum variable is declared but not initialized; source retained.
- 49: pencil alternative `if (a[i] != ele)` needs clarification; may access past array end. Original margin note retained separately.
- 50–51: binary search requires sorted input; prose says for loop, code uses while. Boxed midpoint has arrow into loop; interpreted as insertion, explicitly noted.
- 53: arithmetic swap can overflow signed integers.
- 54–55: selection sort worked example overwritten value interpreted as 5; clipped swap annotation and source comparison bracket retained. Program incomplete until p56.
- All code remains teacher-source transcription, not corrected exam-ready solutions.


## PDF pages 056–065

- p56–57: array bounds and Turbo C conventions; overwritten loop bounds read as `j<n` and `i<n`; pencil alternative retained separately.
- p59–60: `gets()` formerly in stdio.h, removed in C11; unbounded `%s`, missing EOF/bounds checks; handwritten `s[i]` versus `s1[i]` in terminator annotation retained; getchar result should be int for EOF.
- p61: `strrev`, `strlwr`, `strupr` are nonstandard; `strlen` returns size_t; concatenation/copy may overflow arrays; mutation inside printf can make displayed strings misleading. Odd wording "of is" preserved.
- p62–65: unbounded `%s`; concatenation needs sufficient capacity; snippets omit headers as written.
- p65: distinguish implicit conversion from explicit cast in exam-ready answers. Program continues on page 66.
No technical fixes have been applied to source transcription.


## PDF pages 066–075

- 66–67: linker explanation is simplified; compiler/linker/header roles need clarification. ASCII assumes ASCII-compatible encoding.
- 67: O(n/2) is O(n); average binary search is O(log n); sorting best cases stated as O(1) are incorrect for the supplied algorithms. Three loops do not automatically imply cubic complexity; best case is not always constant.
- 68–71: arguments and parameters differ in terminology; void main, clrscr/getch, missing conio.h are original conventions. Factorial overflow and negative input not handled. Page 70 first for header appears to contain comma before i++; retained. Page 71 crossed-out m omitted, printf correction retained; ambiguous closing brace interpreted after return.
- 72: alternate Fibonacci code is faint; printf argument appears to be first, not declared; verify. Both versions count terms, not a maximum value. First version always prints two initial values.
- 73–75: C passes arguments by value, including pointer values; reference-like effect via dereferencing. Teacher wording retained. Page 74 closing brace placement interpreted at continuation.
- 75: recursion does not automatically improve runtime or complexity; base case and progress required. Pencil Ackermann annotation read as such.


## PDF pages 076–085

- 76–77: base case only m == 1; zero/negative input and overflow not handled.
- 78: recursive Fibonacci has repeated computation and potential overflow.
- 79–81: passing array addresses is still pass by value in C; input sizes unchecked. Page 80 alternate parameter m conflicts with local m; faint overwritten declaration after i omitted. Page 81 inner bound appears m-i-1 (i not declared in sort); verify against source; likely intended j.
- 83–85: `%d` used to read float marks; should be `%f` in exam-ready code. Integer sum truncates fractional marks. Unbounded string input and array sizes; m=0 division. Page 83 pencil note about variable declarations uncertain.
- Turbo C conventions retained throughout. No technical corrections applied.


## PDF pages 086–095

- 86: long format string reaches edge; closing punctuation inferred. Input string unbounded.
- 87: union and structure sizes depend on alignment/padding; source illustration assumes 10 and 16 bytes.
- 88: malformed scanf quotation marks, overwritten float format specifier retained/flagged.
- 89: overwritten output specifiers interpreted as %f.
- 90: return &x3 returns address of automatic local object; dereference is undefined behavior. Pencil x2 assignment appears &c3 but program passes &c2. Faint middle addresses in memory sketch uncertain; 150/170 are provisional. Do not silently correct in transcription.
- 91: pointer arithmetic and subtraction are only defined within appropriate array bounds; array-name equivalence has exceptions. Tiny bottom-right stray annotation appears “e2.emp name;” and is unclear in context.
- 92: self-referential structure has a pointer to its own type, not necessarily itself.
- 93: char arrays cannot be assigned string literals after declaration; scanf %s arguments should use char pointers, not pointers to entire arrays; no width limits.
- 94–95: fixed array capacity not validated; input-loop closing brace inferred at boundary; alternative void main lacks parentheses in source. Turbo C conventions throughout retained.

## PDF pages 096–105

- p96: rightmost “runtime” partly obscured by curved edge; context supports reading. `free` crossed-out ending omitted. `calloc` spelling correction retained. Both malloc and calloc allocate contiguous storage.
- p97: calloc initializes all allocated bytes to zero; malloc leaves contents indeterminate. Direct assignment of realloc result risks leaking original allocation on failure.
- p98–100: examples omit allocation failure checks and valid size checks; stdlib.h is a pencil annotation, not a full include directive; Turbo C conventions retained. p99 left edge partly obscures opening # and void/main; restored from visible text and program context. Insertion free(ptr) placed before getch; crossed-out scanf restored per pencil correction.
- p100: storage-class table preserved; register storage is not guaranteed; scope, linkage and lifetime depend on declaration context. Uninitialized automatic objects have indeterminate values.
- p101: register count claim is not universal. `print` rather than `printf` in register example retained. Static example initializes b=5 but handwritten output lists 0; retain both, correct in exam answer. Pencil function prototypes incorporated before local declarations.
- p102: including a .c file is not the usual separate-compilation practice; prg2.c without main cannot normally be linked into a standalone executable. Pencil display declaration/call recorded separately rather than treating them as part of original first example.
- p103: filename extensions are conventions, not requirements; FTP does not require LAN specifically. Date read as 03/12/25.
- p104–105: light pencil annotations transcribed from visible text; right-edge lines in write mode reconstructed where clear. Mode descriptions conflate failure if missing with successful opening if present; w/w+ truncate existing files, append writes go to end. fopen failure returns NULL. `gets` is unsafe and removed in C11; fscanf %s needs a field width; fclose invalidates the stream, does not reset it.
- No technical corrections applied to the teacher's underlying code or claims. Wording, punctuation and layout lightly normalized; independent verification pending.

## PDF pages 106–115

- 106: check both fopen calls and do not fclose NULL; bound %s; pencil final word unclear; annotation describes stream as address.
- 107–108: faint pencil program appears to write to fptr1 instead of fptr2, reopen without close, test undeclared fptr, and read b but print c. Retained apparent source; recheck before deriving answers. File names p1/p2 and punctuation normalized where legible.
- 109–110: use int for fgetc/EOF, avoid gets; counting spaces is not word counting, newline count is not sentence count. Teacher also wrote “need to check this one.”
- 110: filename partly overwritten, read as p.txt; 111: pencil “int fpt” unclear.
- 112: binary is not encryption; structure typedef examples are illustrative alternatives, not one compilable program; roll no normalized to rollno.
- 113–114: pencil array variant preserved separately rather than merged into scalar program; check return values and portability of binary structure representation. Numeric whence constants not portable; negative offset with unsigned sizeof requires care.
- 115: ftell returns long; use %ld; gets unsafe; int for EOF; scanset alternative has trailing s as written; offset 5 points to sixth character (space in Hello everyone), illustrated output omits space. Program continues on 116; do not complete from inference. Handwritten ch declaration has overwritten text; read as char s1[20],ch.
- General: handwritten punctuation, indentation and spacing normalized; no technical corrections applied to teacher content. Independent transcription review pending.

## PDF pages 116–125

- 116–117: atoi requires stdlib.h; validate argc and conversion; example paths and pg1 spelling interpreted. Multiword argument in page 118 requires quoting in common shells.
- 119–120: errno is not a numeric constant; perror is not printf-style; error numbers/messages vary by implementation; EXIT_FAILURE need not be 1. exit and status macros require stdlib.h, omitted in source. Preserve teacher claims.
- 121: gets unsafe; fscanf %s copies only one word, not full file; check fopen and buffer lengths. Brace placed before declarations by layout interpretation; crossed-out pointer names resolved.
- 122: faint pencil writing; heading clipped; overwritten fscanf arguments interpreted from visible strokes, particularly f1/f2 and s4. Final fscanf appears f2 (retained), may intend f3. f3 mode read as a+. Margin loop fragment incomplete. Same unsafe input and token-only copy caveats.
- 123–124: macro examples need parentheses to avoid precedence bugs; Area parameter read as r (handwritten shape ambiguous); ARRANGE replacement has a separating space; do not silently fix.
- 125: bit-fields cannot have addresses taken; scanf annotation about byte is misleading. Plain int bit-field signedness implementation-defined; 10 and 29 may not fit signed 4/5-bit fields. Use unsigned in verified answer, not transcription. Storage savings not guaranteed.
- General: Turbo C conventions retained; punctuation/spacing lightly normalised; no independent second transcription audit.

## Final integration audit

- Verified that all 125 physical PDF pages have one canonical navigation destination. The split sections for pages 100 and 125 share their respective physical page numbers while retaining separate unit anchors.
- Preserved all existing IDs and page content. Page 95 now links to the new topic on page 96. Page 105 links to the worked example on page 106. The program on page 115 links to its supplied continuation on page 116, with both pages in the topic index provenance.
- Checked all 234 topic destinations and their source anchors, all internal notes links, and all 45 diagram files against the manifest. Existing page 28 is tagged for both Units 1 and 2 and remains the source destination for the Unit 1 goto continuation.
- Checked DOM-order page and topic highlighting across all five units at 1440 px and 390 px. The A4 print output includes all 125 source-page headings, with no blank sheets in Chromium.
- Independent transcription and figure-style reviews remain pending as recorded above.
