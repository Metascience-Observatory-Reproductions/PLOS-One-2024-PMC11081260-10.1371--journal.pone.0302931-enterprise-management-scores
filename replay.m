% Regenerate the numbers in S1 File of Xiao, "Investigation on the strategy of business
% administration level of enterprises in the new economic environment", PLOS ONE 19(5): e0302931
% (2024), and compare every cell with the published value. Runs in MATLAB and in GNU Octave.
%
% Recipe: rng(0) (the default generator), z = randn(7000,1), then for each of the 48 column blocks
% x = a + 0.1*z(s+1 : s+100), with a and s from the table below (the same as blocks.py).
% Octave's randn uses a different transform from MATLAB's, so under Octave the randn values are read
% from matlab_randn_seed0.csv (exported from MATLAB R2026b); in MATLAB they are generated and
% compared with that file.

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  printf('Octave: randn values read from matlab_randn_seed0.csv\n');
else
  rng(0);
  z = randn(7000, 1);
  printf('MATLAB randn equals matlab_randn_seed0.csv: %d\n', isequal(z, e(:, 2)));
end

% stream start (0-based), a; three columns per panel, in the order of the CSV
B = [
 600,0.72; 800,0.68; 1000,0.7;   % 图8 图8a Application
 700,0.64; 900,0.68; 1100,0.66;   % 图8 图8a audit
 1200,0.58; 1400,0.54; 1600,0.56;   % 图8 图8b Application
 1300,0.47; 1500,0.46; 1700,0.45;   % 图8 图8b audit
 1800,0.57; 2000,0.61; 2200,0.62;   % 图9 9a
 1900,0.71; 2100,0.76; 2300,0.75;   % 图9 9b
 3500,64; 3800,57; 4100,68;   % 图10 10a Q1
 3600,62; 3900,60; 4200,62;   % 图10 10a Q2
 3700,66; 4000,63; 4300,65;   % 图10 10a Q3
 4400,76; 4700,80; 5000,78;   % 图10 10B Q1
 4500,79; 4800,75; 5100,77;   % 图10 10B Q2
 4600,74; 4900,76; 5200,78;   % 图10 10B Q3
 5300,11.2; 5500,12.4; 5700,12.2;   % 图11 11a Income
 5400,4.2; 5600,46.0; 5800,4.8;   % 图11 11a Expenditure
 5900,15.2; 6100,15.8; 6300,16.0;   % 图11 11b Income
 6000,5.2; 6200,5.4; 6400,5.2;   % 图11 11b Expenditure
];

% published values: the CSV lists the 48 blocks in this order, 100 rows each
fid = fopen('PMC11081260-enterprise-management-scores.csv', 'r');
fgetl(fid);
pub = zeros(100, size(B, 1));
for b = 1:size(B, 1)
  for i = 1:100
    f = strsplit(fgetl(fid), ',');
    pub(i, b) = str2double(f{end});
  end
end
fclose(fid);

ok = 0; total = 0;
for b = 1:size(B, 1)
  x = B(b, 2) + 0.1*z(B(b, 1) + (1:100));
  % 15 significant digits are stored: half a unit of the 15th digit, plus floating-point slack
  tol = 0.5*10.^(floor(log10(abs(pub(:, b)))) - 14) + 4*eps(abs(pub(:, b)));
  good = abs(x - pub(:, b)) <= tol;
  ok = ok + sum(good);
  total = total + 100;
end
printf('\n%d of %d published cells (48 column blocks, 4 sheets) reproduced at 15 significant digits.\n', ok, total);
