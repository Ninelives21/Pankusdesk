# PPS teacher-led answer pilot

Five answer families were selected from Unit 1. Paper references below use the examination date and regulation recorded in the question database. A month-only date retains the source precision.

| Permanent question ID | Original wording | Examination and marks | Selection |
| --- | --- | --- | --- |
| `2026-10-08-Mid1-A-a` | Define an algorithm. Write the characteristics of an algorithm. | 8 Oct 2026 · R25 Mid 1, Part A · 2 | Short definition with a genuine source gap |
| `2026-10-08-Mid1-B-2a` | Explain the Structure of the C program with proper example. | 8 Oct 2026 · R25 Mid 1, Part B · 4 | Same structure and example as the repeated descriptive prompt |
| `2025-10-31-Mid1-B-1a` | Explain the structure of a C program with example. | 31 Oct 2025 · Mid 1, Part B · 4 · regulation unconfirmed (header cropped) | Repeated occurrence |
| `2024-01-R22-22ES1CS101-EndSem-B-1b` | Explain the structure of C program. | Jan 2024 · R22 End Sem, Part B · common branches · 5 | Five-mark descriptive selection |
| `2026-01-EndSem-B-2` | Explain various branching statements in C with examples. | Jan 2026 · R25 End Sem, Part B · common branches · 10 | Detailed theory with examples and an existing flowchart |
| `2026-01-R25-25ES1DS101-EndSem-B-4` | Classify the different types of decision-making statements. | Jan 2026 · R25 AE End Sem, Part B · 10 | Same classification, with examples optional in the prompt |
| `2024-01-R22-22ES1IT101-EndSem-B-3a` | Write a C program to implement simple calculator using switch-statement. | Jan 2024 · R22 AE End Sem, Part B · 5 | Executable program with a source-backed menu and testable edge cases |
| `2026-01-EndSem-B-1b` | Explain about type conversion in C | Jan 2026 · R25 End Sem, Part B · common branches · 5 | Fully covered material that still needs a terminology correction |

## Teacher-notes coverage

| Answer | Exact topic anchors and physical PDF pages | Coverage | Correction required | Review and supplementary material |
| --- | --- | --- | --- | --- |
| Algorithm | `pseudocode-and-algorithm` (4–5) | Partial | No | The definition and read/add/display sequence are present. The notes give no formal characteristics list. Supplement with input, output, definiteness, finiteness and effectiveness. No applicable flag in the technical review log. |
| C program structure | `structure-of-c-program` (5–6), `addition-program` (6) | Full | Yes | The five sections and sum example are present. The pp. 6–7 review flags the Turbo C convention. Use hosted `int main(void)`; show a helper definition to illustrate the subprogram section. The five-mark variant explains prototypes and separate translation units. |
| Branching | `decision-making-statements` (17–24), `switch-case` (24–27), `goto-statement` (27) | Full | Yes | The notes classify the four `if` forms, `switch` and `goto`, with examples. Reuse the approved p. 20 else-if ladder flowchart. The pp. 20–22 review flags grade-boundary and equal-input examples; use complete boundary checks in the short illustrations. The pp. 24–27 review flags switch expression and label rules; supply the C rule for integer constant expressions and explain fall-through. |
| Calculator | `switch-case` (24–25), `menu-driven-calculator` (25–26) | Full | Yes | The teacher's menu and integer operations are present. The p. 26 review flags zero divisors, integer division and program formatting. Use standard C, validate input, bound operands for portable arithmetic and guard both division and remainder. |
| Type conversion | `type-casting` (65–66), `explicit-type-casting` (66) | Full | Yes | The conversion categories, assignment examples and cast syntax are present. The p. 65 review distinguishes implicit conversion from explicit casting. Explain truncation toward zero for in-range float-to-integer conversions and distinguish conversion of an expression from changing a variable's declaration. |

See [the technical review log](teacher-class-notes-technical-review.md) and [the permanent topic index](../teacher-class-notes-topic-index.json). Coverage measures what the source teaches, independently of its technical accuracy.

## C17 verification

Compiled the exact two complete programs from the canonical JSON using Debian GCC 14.2.0. Both compiled with zero warnings under
`-std=c17 -Wall -Wextra -Wpedantic -Wconversion -Werror -fsanitize=undefined -fno-sanitize-recover=undefined`.
All executions matched the expected output and exit status, with no sanitizer diagnostics. The branching answer contains statement fragments intended for use inside a function.

| Program | Standard input | Final output line | Exit |
| --- | --- | --- | --- |
| C structure | None | `The sum is 5` | 0 |
| Calculator | `17 5 4` | `3` | 0 |
| Calculator | `17 5 1` | `22` | 0 |
| Calculator | `17 5 2` | `12` | 0 |
| Calculator | `-9999 9999 3` | `-99980001` | 0 |
| Calculator | `9999 9999 3` | `99980001` | 0 |
| Calculator | `-17 5 4` | `-3` | 0 |
| Calculator | `-17 5 5` | `-2` | 0 |
| Calculator | `17 5 5` | `2` | 0 |
| Calculator | `0 5 4` | `0` | 0 |
| Calculator | `17 0 4` | `Division by zero` | 1 |
| Calculator | `17 0 5` | `Remainder by zero` | 1 |
| Calculator | `17 5 0` | `Invalid choice` | 1 |
| Calculator | `10000 5 1`, `-10000 5 1`, `999999999999999 5 1` | `Invalid input` for each | 1 |
| Calculator | `17 5 1 junk`, `abc`, `17 5`, EOF | `Invalid input` for each | 1 |

The calculator prints its menu prompt before each result, as shown in the verified sample. The field widths bound every numeric conversion, and the operand range keeps addition, subtraction and multiplication within the minimum C17 range of `long`.

## Publication and scope

The [canonical answer data](../teacher-questions/answer-pilot.json) covers five answer families. The three C structure occurrences share an answer, with an extra paragraph for the five-mark paper. The two branching occurrences share the same classification. The consolidated FAQ displays the C structure answer and keeps links to each occurrence. The independent End-Semester page shows expandable teacher-led answers beside its existing solutions at five matching anchors. The standalone Mid-II, FAQ and Unit 3–5 question banks contain no matching pilot occurrences.

The notes display six nonempty topic panels in both the complete and Unit 1 views. Exact secondary citations remain clickable from answers. For the calculator, the shared switch-case panel keeps the related entries together. The support and correction statements apply to this pilot's answers. The source review flags and transcription retain their existing status.

See the [extension instructions](../teacher-questions/README.md#teacher-led-answer-pilot).
