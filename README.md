# Reproducing data in "Investigation on the strategy of business administration level of enterprises in the new economic environment" with a random number generator

**Summary**

- All 4,800 numeric cells of the paper's S1 File (four sheets, 图8 to 图11, 48 columns of 100 values) are reproduced at their stored precision (15 significant digits) by MATLAB's default random stream (`rng(0)`, `randn`).
- The recipe is the same in every column: `a + 0.1*randn`, where `a` is a short decimal such as 0.72, 64 or 11.2 and each column is the next 100 draws at a stream position that is a multiple of 100 (600 to 6499).
- The paper presents these sheets as the data behind its Figs 8 to 11 ("questionnaire survey", "100 companies are surveyed" each quarter). It does not say the values were simulated or randomly generated.
- The numbers `a` are the values the text and figures report (for example 0.7 and 0.66, or profits of 70,000 and 78,000 yuan), and the 100 values in each column scatter around them with a spread of about 0.1 whatever the unit.

## Paper

Zhuolin Xiao. "Investigation on the strategy of business administration level of enterprises in the new economic environment". *PLOS ONE* 19(5): e0302931 (2024).
DOI: [10.1371/journal.pone.0302931](https://doi.org/10.1371/journal.pone.0302931). Europe PMC: [PMC11081260](https://europepmc.org/article/PMC/PMC11081260).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The values are in "S1 File" (`pone.0302931.s001.xlsx`), the paper's data file. Its four sheets hold the data of Figs 8 to 11, 100 rows per column:

- **图8** (complexity of the management process): "Application" and "audit" in two panels, 8a and 8b, three columns each (1, 2, 3).
- **图9** (management efficiency): panels 9a and 9b, three columns each.
- **图10** (management score): panels 10a and 10B, each with quarters Q1, Q2, Q3 of three columns.
- **图11** (income and expenditure): panels 11a and 11b, "Income" and "Expenditure", three columns each.

What the paper says: "In the study of enterprise data, questionnaire survey is used in this paper." (Methods of data collection). "Each quarter, 100 companies are surveyed, ensuring a robust dataset spanning three quarters and comprising a total of three experiments." and "The average of the final results is taken to ensure the accuracy of the data." (Comparison of management modes in the new economic environment). Data availability: "Uploaded as supplementary information." The figure captions in the article XML are empty. The Methods list sampling approaches that "can be adopted" (random sampling, stratified sampling and others) but do not describe how the 4,800 values were produced, and the article does not mention simulated, synthetic or randomly generated values.

## Finding

The complete program in MATLAB (default generator; the constants are those of `blocks.py`):

```matlab
rng(0);                              % MATLAB's default generator, seed 0
z = randn(7000, 1);                  % one stream; block starting at s uses z(s+1:s+100)
sd = 0.1;                            % spread of every column

% Each row: stream start s of columns 1, 2, 3, then a of columns 1, 2, 3.
P = [
   600  800 1000   0.72 0.68 0.70;   % 图8 8a Application
   700  900 1100   0.64 0.68 0.66;   % 图8 8a audit
  1200 1400 1600   0.58 0.54 0.56;   % 图8 8b Application
  1300 1500 1700   0.47 0.46 0.45;   % 图8 8b audit
  1800 2000 2200   0.57 0.61 0.62;   % 图9 9a
  1900 2100 2300   0.71 0.76 0.75;   % 图9 9b
  3500 3800 4100   64 57 68;         % 图10 10a Q1
  3600 3900 4200   62 60 62;         % 图10 10a Q2
  3700 4000 4300   66 63 65;         % 图10 10a Q3
  4400 4700 5000   76 80 78;         % 图10 10B Q1
  4500 4800 5100   79 75 77;         % 图10 10B Q2
  4600 4900 5200   74 76 78;         % 图10 10B Q3
  5300 5500 5700   11.2 12.4 12.2;   % 图11 11a Income
  5400 5600 5800   4.2 46.0 4.8;     % 图11 11a Expenditure
  5900 6100 6300   15.2 15.8 16.0;   % 图11 11b Income
  6000 6200 6400   5.2 5.4 5.2];     % 图11 11b Expenditure

% X(:, k) is one published column of 100 cells (rows 2-101 of its sheet);
% columns 1-3 follow the first row of P, columns 4-6 the second row, up to columns 46-48 for the sixteenth.
X = zeros(100, 48);
for p = 1:16
  for c = 1:3
    s = P(p, c);                     % stream position of the first draw
    a = P(p, 3 + c);                 % centre of the column
    X(:, 3*(p-1) + c) = a + sd * z(s+1 : s+100);
  end
end

sheet8  = X(:, 1:12);                % 图8:  8a Application, 8a audit, 8b Application, 8b audit
sheet9  = X(:, 13:18);               % 图9:  9a, 9b
sheet10 = X(:, 19:36);               % 图10: 10a Q1-Q3, 10B Q1-Q3
sheet11 = X(:, 37:48);               % 图11: 11a Income, 11a Expenditure, 11b Income, 11b Expenditure
printf('%d values generated\n', numel(X));
```

- **Distribution.** Every block is `a + 0.1*z`, a normal distribution with standard deviation 0.1, whether the column holds complexity scores near 0.5, scores near 64 or amounts near 5 (the standard deviation of the printed columns is 0.085 to 0.111, checks 3). `a` takes values such as 0.72, 0.58, 64, 80, 11.2 and 46.0, listed in `blocks.py`.
- **Stream positions.** The 48 blocks occupy positions 600-1799 (图8), 1800-2399 (图9), 3500-5299 (图10) and 5300-6499 (图11) of one stream, each block starting at a multiple of 100. Positions 0-599 and 2400-3499 match no cell (see Not explained).
- **Precision.** The workbook stores 15 significant digits. A cell counts as reproduced when it equals the generated value rounded to 15 significant digits. 455 cells have an identical double; the largest difference is 5.7e-14 (see `compare.csv`).
- **The paper does not say the values were simulated.** It describes them as questionnaire results from 100 companies per quarter.
- **Run** `python replay.py`; it prints `4800 of 4800 published cells (48 column blocks, 4 sheets) reproduced at 15 significant digits.` and writes `compare.csv`. `replay.m` prints the same line in Octave or MATLAB.

## Published vs generated values

Twelve of the 4,800 cells, three from each of four blocks (the first two and last rows). All cells are in `compare.csv`; the generated column is shown at 15 significant digits.

<table>
<thead><tr><th rowspan="2">sheet, panel, column</th><th rowspan="2">cell</th><th rowspan="2">stream position</th><th colspan="2">value</th></tr><tr><th>published</th><th>generated, 15 digits</th></tr></thead><tbody>
<tr><td>图8 图8a Application, column 1</td><td>B2</td><td>600</td><td>0.767586058727834</td><td>0.767586058727834</td></tr>
<tr><td></td><td>B3</td><td>601</td><td>0.86122326864445</td><td>0.86122326864445</td></tr>
<tr><td></td><td>B101</td><td>699</td><td>0.630733859652296</td><td>0.630733859652296</td></tr>
<tr><td>图9 9b, column 1</td><td>G2</td><td>1900</td><td>0.855274196098984</td><td>0.855274196098984</td></tr>
<tr><td></td><td>G3</td><td>1901</td><td>0.847984575214444</td><td>0.847984575214444</td></tr>
<tr><td></td><td>G101</td><td>1999</td><td>0.739958040729993</td><td>0.739958040729993</td></tr>
<tr><td>图10 10a Q1, column 1</td><td>B2</td><td>3500</td><td>63.9244030495958</td><td>63.9244030495958</td></tr>
<tr><td></td><td>B3</td><td>3501</td><td>64.0121198930489</td><td>64.0121198930489</td></tr>
<tr><td></td><td>B101</td><td>3599</td><td>63.9723046172396</td><td>63.9723046172396</td></tr>
<tr><td>图11 11a Expenditure, column 2</td><td>H2</td><td>5600</td><td>46.0633084590071</td><td>46.0633084590071</td></tr>
<tr><td></td><td>H3</td><td>5601</td><td>46.2022389516314</td><td>46.2022389516314</td></tr>
<tr><td></td><td>H101</td><td>5699</td><td>45.8711176097915</td><td>45.8711176097915</td></tr>
</tbody></table>

## Supporting observations (`python checks.py`)

1. **Everything numeric is covered.** The four sheets hold 1,200 + 600 + 1,800 + 1,200 = 4,800 numeric cells below the header row, all in the 48 blocks (`transcribe.py` counts them from the workbook). No value is a whole number and all 4,800 are different; 4,303 cells are stored with 15 significant digits, the rest with 12 to 14.
2. **Constant spread.** The sample standard deviation of the 48 columns is 0.085 to 0.111 (median 0.100). On 图10 that is 0.1 around means of 57 to 80 (relative spread 0.1 to 0.2 %); on 图8 and 图9 it is 0.1 around means of 0.45 to 0.77 (12 to 22 %). Values above 1 occur in 图8a audit column 2 and in all three columns of 9b.
3. **The text reports the centres.** The averages in the text equal averages of the recipe's `a`: Fig 8 (0.70 and 0.66; 0.56 and 0.46; decrease 0.17), Fig 9A (0.57, 0.61, 0.62; average 0.60), Fig 10 (A: 64, 60, 65 are the means of `a` over columns 1, 2, 3 of the three quarter blocks, overall 63; B: 78, 77, 76 are the means over the three columns of each quarter block, overall 77; difference 14) and Fig 11B (income minus expenditure 10.0, 10.4, 10.8, i.e. 100,000, 104,000, 108,000 yuan, if the unit is 10,000 yuan). The sample means of the 100 cells differ from `a` by up to 0.033 (Fig 8 decrease from sample means: 0.164).
4. **Fig 11A.** Income minus expenditure gives 7.0, 7.4 and, for the second column, -33.6 with the sheet's expenditure of 46.0. With 4.6 the profit would be 7.8, and 70,000, 78,000 and 74,000 yuan are what the text reports for the three quarters.
5. **Fig 9B.** The text gives 0.74, 0.76, 0.75. The sheet's first column of 9b is centred on 0.71 (sample mean 0.720); the second and third columns match the text.

## Not explained

- **Stream positions 0-599 and 2400-3499.** 600 draws before 图8 and 1100 draws between 图9 and 图10 match no cell in the workbook. They could belong to other figures or data not in S1 File, discarded draws or test runs.
- **Precision.** Questionnaire scores and profits stored with up to 15 significant digits are not explained by anything in the paper.
- **The 46.0 and 0.71 columns (observations 4 and 5)** differ from what the text and figures report. A typing slip in the sheet is one possibility; the article does not say.
- **Fig 10A versus 10B.** The text's 10A values average `a` across quarter blocks per column, and its 10B values average across columns per quarter block. The paper does not explain the difference in grouping.

## Open checks

- The Fig 8 to 11 bars read by eye from the PDF: Fig 8 and Fig 10 bars appear at the values `a` (for example 0.72, 0.68, 0.70 in 8A), the Fig 9B first bar at 0.74 and the Fig 11A expenditure bars at about 4 to 5. This has not been measured.
- No earlier version of the work (preprint, thesis, conference paper) was found in a web search by title and author. The Methods describe a questionnaire but the survey instrument, the sampled companies and the raw responses are not in the paper or S1 File.

## Technical notes

- MATLAB's `randn` is a ziggurat transform of the Mersenne Twister and is not reproduced by NumPy or Octave, so the first 7,000 values of `rng(0); randn(7000,1)`, exported from MATLAB R2026b, are in `matlab_randn_seed0.csv`. The first values, 0.5377, 1.8339 and -2.2588, are the familiar start of MATLAB's default `randn` sequence.
- The blocks follow each other as column 1 of each group in turn, then column 2, then column 3, the order in which a 100-row matrix is filled column by column. Groups are Application and audit (图8a, 图8b), the panels 9a and 9b (图9), the quarters Q1 to Q3 (图10a, 图10B) and Income and Expenditure (图11a, 图11b). For 图8a the positions are 600 (Application, column 1), 700 (audit, column 1), 800, 900, 1000, 1100. Each of 图8a, 图8b, 图10a, 图10B, 图11a and 图11b is one run of consecutive draws, and 图9 is one run for both panels.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, supplementary spreadsheet, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3500–3599 | — of 100 |
| F1B2 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3800–3899 | — of 100 |
| F1B3 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4100–4199 | — of 100 |
| F1B4 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3600–3699 | — of 100 |
| F1B5 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3900–3999 | — of 100 |
| F1B6 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4200–4299 | — of 100 |
| F1B7 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3700–3799 | — of 100 |
| F1B8 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4000–4099 | — of 100 |
| F1B9 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4300–4399 | — of 100 |
| F1B10 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4400–4499 | — of 100 |
| F1B11 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4700–4799 | — of 100 |
| F1B12 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5000–5099 | — of 100 |
| F1B13 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4500–4599 | — of 100 |
| F1B14 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4800–4899 | — of 100 |
| F1B15 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5100–5199 | — of 100 |
| F1B16 | pone.0302931.s001.xlsx [图10], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4600–4699 | — of 100 |
| F1B17 | pone.0302931.s001.xlsx [图10], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4900–4999 | — of 100 |
| F1B18 | pone.0302931.s001.xlsx [图10], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5200–5299 | — of 100 |
| F2B1 | pone.0302931.s001.xlsx [图11], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5300–5399 | — of 100 |
| F2B2 | pone.0302931.s001.xlsx [图11], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5500–5599 | — of 100 |
| F2B3 | pone.0302931.s001.xlsx [图11], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5700–5799 | — of 100 |
| F2B4 | pone.0302931.s001.xlsx [图11], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5400–5499 | — of 100 |
| F2B5 | pone.0302931.s001.xlsx [图11], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5600–5699 | — of 100 |
| F2B6 | pone.0302931.s001.xlsx [图11], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5800–5899 | — of 100 |
| F2B7 | pone.0302931.s001.xlsx [图11], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 5900–5999 | — of 100 |
| F2B8 | pone.0302931.s001.xlsx [图11], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 6100–6199 | — of 100 |
| F2B9 | pone.0302931.s001.xlsx [图11], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 6300–6399 | — of 100 |
| F2B10 | pone.0302931.s001.xlsx [图11], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 6000–6099 | — of 100 |
| F2B11 | pone.0302931.s001.xlsx [图11], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 6200–6299 | — of 100 |
| F2B12 | pone.0302931.s001.xlsx [图11], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 6400–6499 | — of 100 |
| F3B1 | pone.0302931.s001.xlsx [图8], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 600–699 | — of 100 |
| F3B2 | pone.0302931.s001.xlsx [图8], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 800–899 | — of 100 |
| F3B3 | pone.0302931.s001.xlsx [图8], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1000–1099 | — of 100 |
| F3B4 | pone.0302931.s001.xlsx [图8], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 700–799 | — of 100 |
| F3B5 | pone.0302931.s001.xlsx [图8], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 900–999 | — of 100 |
| F3B6 | pone.0302931.s001.xlsx [图8], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1100–1199 | — of 100 |
| F3B7 | pone.0302931.s001.xlsx [图8], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1200–1299 | — of 100 |
| F3B8 | pone.0302931.s001.xlsx [图8], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1400–1499 | — of 100 |
| F3B9 | pone.0302931.s001.xlsx [图8], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1600–1699 | — of 100 |
| F3B10 | pone.0302931.s001.xlsx [图8], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1300–1399 | — of 100 |
| F3B11 | pone.0302931.s001.xlsx [图8], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1500–1599 | — of 100 |
| F3B12 | pone.0302931.s001.xlsx [图8], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1700–1799 | — of 100 |
| F4B1 | pone.0302931.s001.xlsx [图9], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1800–1899 | — of 100 |
| F4B2 | pone.0302931.s001.xlsx [图9], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2000–2099 | — of 100 |
| F4B3 | pone.0302931.s001.xlsx [图9], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2200–2299 | — of 100 |
| F4B4 | pone.0302931.s001.xlsx [图9], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1900–1999 | — of 100 |
| F4B5 | pone.0302931.s001.xlsx [图9], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2100–2199 | — of 100 |
| F4B6 | pone.0302931.s001.xlsx [图9], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2300–2399 | — of 100 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC11081260-enterprise-management-scores.csv` | all 4,800 numeric cells of S1 File as stored (sheet, cell, panel, column 1-3, row, value) |
| `transcribe.py` | rebuilds that CSV from `sources/pone.0302931.s001.xlsx` and counts the cells |
| `blocks.py` | the 48 blocks: stream position and `a` |
| `replay.py` | regenerates every cell with NumPy and compares it; writes `compare.csv`; exits non-zero on a mismatch |
| `replay.m` | the same in MATLAB or GNU Octave |
| `matlab_randn_seed0.csv` | the first 7,000 values of `rng(0); randn(7000,1)`, exported from MATLAB R2026b |
| `checks.py` | recomputed summaries and the comparison with the text |
| `compare.csv` | published, generated and difference for every cell |
| `requirements.txt` | `numpy` |
| `sources/` | the downloaded S1 File (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This work was supported by the young innovative talents project in Guangdong Province in 2023 "Research on the High-quality Development Path of Qingyuan Chicken Industry from the Perspective of Industrial Integration" (Project NO. 2023WQNCX249)."
