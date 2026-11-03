
clc, clear
% put the number of your GLORIA version
gloria_vrs = 59;
years = 2021; 

%% setwd
% hard drive location for GLORIA
wd.hd = ['D:\GLORIA_MRIOS_' num2str(gloria_vrs)];
wd.hd_strs = fullfile(wd.hd, 'stressor');

%%
% GLORIA value-added block: 6 components per region (ReadMe, sheet "Value added and final demand")
% 1 Compensation of employees D.1 | 2 Taxes on production D.29 | 3 Subsidies on production D.39
% 4 Net operating surplus B.2n    | 5 Net mixed income B.3n    | 6 Consumption of fixed capital K.1

VA     = {'VA_Compensation_Employees', 'VA_Taxes_Production', 'VA_Subsidies_Production', 'VA_Net_Surplus'};
VA_row = [1, 2, 3, 4];

%% create the helper to sum among countries

n_reg = 164; n_comp = 6;
h = zeros(n_reg * n_comp, n_comp);  % 984 rows, 6 columns
% Define indices for each column in a single step
for k = 1:n_comp
    h(k:n_comp:end, k) = 1;  % Increment by 6, starting from k
end

%% looping over the years

for Year = years
    
    tic
    % Define the base and target directories
     targetDir     = fullfile(wd.hd, sprintf('GLORIA_MRIOs_%d_%d', gloria_vrs, Year));
    searchPattern = sprintf("*_120secMother_AllCountries_002_V-Results_%d_0%d_Markup001(full).csv", Year, gloria_vrs);
    files = dir(fullfile(targetDir, searchPattern));
    assert(numel(files) == 1, 'Expected one file matching %s in %s, found %d', searchPattern, targetDir, numel(files));

    V = readmatrix(fullfile(files(1).folder, files(1).name), 'FileType', 'text');   % 984 x 39360, thousand USD
    assert(isequal(size(V), [n_reg * n_comp, 39360]), 'Unexpected size of V: %d x %d', size(V,1), size(V,2));

    r = (V' * h)';

  for i = 1:numel(VA)
        
        data = r(VA_row(i), :);                 % must stay named 'data': GLORIA_BIFROST_Full.m loads it by that name
        save(fullfile(wd.hd_strs, ['CQ_T_' VA{i} '_' num2str(Year) '.mat']), 'data')  
  end
  toc;

end