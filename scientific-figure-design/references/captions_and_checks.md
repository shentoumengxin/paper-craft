# Captions and Final Checks

Many reviewers read the figures and captions before the text. Check each figure together with its caption as if you had read nothing else.

## Caption

- Open with one sentence that says what the reader should take away. "Results of RQ2" says nothing.
- Then give what the reader needs to decode the figure: what is measured, on how many items, under which condition, and what the bars, bands or markers mean.
- Do not repeat numbers already printed in the figure.
- Keep it to two to five lines. If the user prefers short captions without numbers, follow that.
- If the last line holds only one or two words, shorten the caption to save a line.

```latex
\begin{figure}[t]
  \centering
  \includegraphics{figures/example.pdf}
  \caption{\textbf{One sentence with the point of the figure.}
    What is measured, on which data ($N=\dots$), and what the error bars show.}
  \label{fig:example}
\end{figure}
```

## Words in the figure

- Use the same name for the same thing in the figure, caption and text.
- Use only terms that the paper has defined before the figure appears, or that every reader in the field knows.
- Replace internal names with plain ones.

| Avoid | Prefer |
|---|---|
| Variable or column names, such as `asr_mean` | "Attack success rate (%)" |
| A nickname used only inside the project | The term defined in the text |
| Squeezed abbreviations, such as "Verif." or "cond." | The full word |
| Model names with a vendor or gateway prefix | The official model name |

## Meaning

- Groups that overlap are labelled so nobody adds them up.
- A plot of differences says which side of zero is better.
- Conditions that are not comparable are separated by a line or a gap, and the caption says why.
- Panels that belong together use the same order, colours and axis range.
- "Drops by 20 points" (against its own earlier value) and "is 20 points behind" (against another method) are different claims. Check which one the data supports.
- Every number and panel mentioned in the caption or text matches the figure.

## View it on the page

For important figures, compile a copy of the paper in a temporary folder with the new figure, render the page to PNG at about 200 DPI, and look at it. Text size, white space and caption wrapping are hard to judge from the figure alone. Leave the user's paper folder untouched unless they asked for the change there.

## Before submission

```bash
python scripts/audit_and_scrub_pdfs.py --scrub --width 234.8 figures/fig1.pdf
python scripts/audit_and_scrub_pdfs.py --scrub --log main.log --max-body-pages 8 --ban-regex "surname|internal_name" main.pdf
```

`--scrub` rewrites the PDF without metadata. The script also reports a wrong width, unwanted fonts, leaked paths, keys or names, unresolved references, and overfull lines in the LaTeX log.
