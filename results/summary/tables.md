
### Table B: official dataset attacks (leakage-free, vehicle-disjoint; threshold = 1% FPR on benign validation)

| scenario | family/subset | method | AUROC [95% CI] | TPR@1%FPR [95% CI] | test FPR | pi3_precision | pi10_precision | seeds |
|---|---|---|---|---|---|---|---|---|
| ext | dataset:ConstPosOffset_1416 / all | RxWitness | 0.595 [0.546, 0.645] | 0.057 [0.027, 0.096] | 0.016 | 0.104 | 0.342 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | RxWitness+GBDT | 0.907 [0.882, 0.927] | 0.379 [0.311, 0.459] | 0.015 | 0.445 | 0.771 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | RxW count rule | 0.597 [0.570, 0.626] | 0.092 [0.059, 0.133] | 0.010 | 0.198 | 0.592 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | Neighbour vote | 0.600 [0.578, 0.624] | 0.153 [0.114, 0.194] | 0.007 | 0.376 | 0.741 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | ART | 0.730 [0.690, 0.767] | 0.032 [0.018, 0.053] | 0.012 | 0.082 | 0.259 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | GBDT+rcv-dist | 0.896 [0.870, 0.917] | 0.333 [0.281, 0.382] | 0.014 | 0.428 | 0.745 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | CaTCH-style | 0.602 [0.567, 0.636] | 0.021 [0.013, 0.031] | 0.009 | 0.094 | 0.263 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | XGBoost | 0.505 [0.450, 0.562] | 0.007 [0.000, 0.025] | 0.004 | 0.051 | 0.026 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | LightGBM | 0.501 [0.448, 0.555] | 0.015 [0.000, 0.042] | 0.007 | 0.111 | 0.078 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | RandomForest | 0.510 [0.445, 0.568] | 0.011 [0.000, 0.042] | 0.005 | 0.057 | 0.023 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | LSTM | 0.498 [0.446, 0.557] | 0.009 [0.004, 0.018] | 0.011 | 0.077 | 0.082 | 3 |
| ext | dataset:ConstPosOffset_1416 / all | PAMPOS-style | 0.491 [0.466, 0.517] | 0.012 [0.005, 0.024] | 0.014 | 0.003 | 0.110 | 3 |
| ext | dataset:ConstPos_1416 / all | RxWitness | 0.956 [0.930, 0.977] | 0.661 [0.437, 0.857] | 0.007 | 0.681 | 0.926 | 3 |
| ext | dataset:ConstPos_1416 / all | RxWitness+GBDT | 0.998 [0.993, 1.000] | 0.934 [0.789, 0.998] | 0.005 | 0.827 | 0.958 | 3 |
| ext | dataset:ConstPos_1416 / all | RxW count rule | 0.951 [0.927, 0.973] | 0.721 [0.597, 0.855] | 0.008 | 0.698 | 0.922 | 3 |
| ext | dataset:ConstPos_1416 / all | Neighbour vote | 0.950 [0.925, 0.972] | 0.620 [0.287, 0.834] | 0.007 | 0.599 | 0.922 | 3 |
| ext | dataset:ConstPos_1416 / all | ART | 0.981 [0.968, 0.991] | 0.701 [0.367, 0.905] | 0.007 | 0.697 | 0.932 | 3 |
| ext | dataset:ConstPos_1416 / all | GBDT+rcv-dist | 0.998 [0.995, 1.000] | 0.966 [0.897, 0.999] | 0.006 | 0.811 | 0.954 | 3 |
| ext | dataset:ConstPos_1416 / all | CaTCH-style | 0.958 [0.929, 0.981] | 0.742 [0.654, 0.863] | 0.005 | 0.803 | 0.951 | 3 |
| ext | dataset:ConstPos_1416 / all | XGBoost | 0.998 [0.994, 1.000] | 0.958 [0.893, 0.989] | 0.006 | 0.818 | 0.956 | 3 |
| ext | dataset:ConstPos_1416 / all | LightGBM | 0.998 [0.995, 1.000] | 0.958 [0.888, 0.990] | 0.006 | 0.813 | 0.955 | 3 |
| ext | dataset:ConstPos_1416 / all | RandomForest | 0.998 [0.994, 1.000] | 0.922 [0.784, 0.991] | 0.006 | 0.818 | 0.955 | 3 |
| ext | dataset:ConstPos_1416 / all | LSTM | 0.998 [0.995, 1.000] | 0.971 [0.946, 0.986] | 0.006 | 0.818 | 0.956 | 3 |
| ext | dataset:ConstPos_1416 / all | PAMPOS-style | 0.863 [0.844, 0.880] | 0.009 [0.003, 0.017] | 0.010 | 0.035 | 0.120 | 3 |
| ext | dataset:DataReplay_1416 / all | RxWitness | 0.756 [0.717, 0.792] | 0.120 [0.073, 0.174] | 0.008 | 0.307 | 0.682 | 3 |
| ext | dataset:DataReplay_1416 / all | RxWitness+GBDT | 0.991 [0.988, 0.994] | 0.923 [0.875, 0.953] | 0.008 | 0.811 | 0.935 | 3 |
| ext | dataset:DataReplay_1416 / all | RxW count rule | 0.797 [0.772, 0.820] | 0.272 [0.197, 0.332] | 0.008 | 0.510 | 0.818 | 3 |
| ext | dataset:DataReplay_1416 / all | Neighbour vote | 0.802 [0.779, 0.824] | 0.408 [0.314, 0.495] | 0.009 | 0.591 | 0.855 | 3 |
| ext | dataset:DataReplay_1416 / all | ART | 0.638 [0.597, 0.677] | 0.057 [0.032, 0.084] | 0.012 | 0.087 | 0.412 | 3 |
| ext | dataset:DataReplay_1416 / all | GBDT+rcv-dist | 0.987 [0.982, 0.991] | 0.898 [0.838, 0.935] | 0.007 | 0.834 | 0.944 | 3 |
| ext | dataset:DataReplay_1416 / all | CaTCH-style | 0.978 [0.969, 0.984] | 0.791 [0.384, 0.972] | 0.007 | 0.829 | 0.943 | 3 |
| ext | dataset:DataReplay_1416 / all | XGBoost | 0.940 [0.923, 0.955] | 0.798 [0.643, 0.887] | 0.005 | 0.850 | 0.951 | 3 |
| ext | dataset:DataReplay_1416 / all | LightGBM | 0.939 [0.921, 0.955] | 0.806 [0.651, 0.893] | 0.009 | 0.787 | 0.924 | 3 |
| ext | dataset:DataReplay_1416 / all | RandomForest | 0.940 [0.924, 0.955] | 0.842 [0.772, 0.890] | 0.006 | 0.827 | 0.942 | 3 |
| ext | dataset:DataReplay_1416 / all | LSTM | 0.997 [0.993, 0.999] | 0.930 [0.826, 0.982] | 0.007 | 0.832 | 0.944 | 3 |
| ext | dataset:DataReplay_1416 / all | PAMPOS-style | 0.963 [0.953, 0.971] | 0.720 [0.392, 0.883] | 0.006 | 0.808 | 0.935 | 3 |
| ext | dataset:EventualStop_1416 / all | RxWitness | 0.799 [0.755, 0.838] | 0.401 [0.265, 0.508] | 0.007 | 0.701 | 0.885 | 3 |
| ext | dataset:EventualStop_1416 / all | RxWitness+GBDT | 0.912 [0.886, 0.936] | 0.695 [0.504, 0.800] | 0.010 | 0.700 | 0.891 | 3 |
| ext | dataset:EventualStop_1416 / all | RxW count rule | 0.780 [0.744, 0.815] | 0.420 [0.267, 0.555] | 0.005 | 0.766 | 0.917 | 3 |
| ext | dataset:EventualStop_1416 / all | Neighbour vote | 0.780 [0.745, 0.815] | 0.395 [0.173, 0.558] | 0.006 | 0.657 | 0.896 | 3 |
| ext | dataset:EventualStop_1416 / all | ART | 0.784 [0.742, 0.821] | 0.398 [0.220, 0.525] | 0.008 | 0.602 | 0.868 | 3 |
| ext | dataset:EventualStop_1416 / all | GBDT+rcv-dist | 0.912 [0.884, 0.936] | 0.674 [0.408, 0.810] | 0.012 | 0.679 | 0.880 | 3 |
| ext | dataset:EventualStop_1416 / all | CaTCH-style | 0.753 [0.703, 0.802] | 0.389 [0.305, 0.478] | 0.013 | 0.483 | 0.790 | 3 |
| ext | dataset:EventualStop_1416 / all | XGBoost | 0.917 [0.892, 0.940] | 0.697 [0.527, 0.798] | 0.012 | 0.658 | 0.877 | 3 |
| ext | dataset:EventualStop_1416 / all | LightGBM | 0.916 [0.892, 0.939] | 0.699 [0.512, 0.799] | 0.011 | 0.688 | 0.886 | 3 |
| ext | dataset:EventualStop_1416 / all | RandomForest | 0.915 [0.889, 0.941] | 0.679 [0.472, 0.796] | 0.010 | 0.699 | 0.889 | 3 |
| ext | dataset:EventualStop_1416 / all | LSTM | 0.919 [0.893, 0.944] | 0.676 [0.422, 0.805] | 0.009 | 0.742 | 0.913 | 3 |
| ext | dataset:EventualStop_1416 / all | PAMPOS-style | 0.646 [0.613, 0.673] | 0.002 [0.000, 0.004] | 0.009 | 0.006 | 0.013 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | RxWitness | 0.474 [0.430, 0.518] | 0.013 [0.003, 0.029] | 0.010 | 0.015 | 0.165 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | RxWitness+GBDT | 0.996 [0.982, 1.000] | 0.883 [0.656, 0.988] | 0.009 | 0.758 | 0.927 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | RxW count rule | 0.549 [0.521, 0.579] | 0.024 [0.010, 0.044] | 0.010 | 0.005 | 0.256 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | Neighbour vote | 0.551 [0.528, 0.577] | 0.014 [0.007, 0.025] | 0.008 | 0.032 | 0.174 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | ART | 0.531 [0.489, 0.575] | 0.020 [0.007, 0.037] | 0.017 | 0.029 | 0.125 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | GBDT+rcv-dist | 0.996 [0.980, 1.000] | 0.882 [0.664, 0.988] | 0.009 | 0.756 | 0.926 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | CaTCH-style | 0.990 [0.979, 0.995] | 0.869 [0.671, 0.991] | 0.009 | 0.749 | 0.925 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | XGBoost | 0.996 [0.980, 1.000] | 0.859 [0.571, 0.989] | 0.009 | 0.744 | 0.925 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | LightGBM | 0.996 [0.983, 1.000] | 0.869 [0.642, 0.990] | 0.008 | 0.764 | 0.929 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | RandomForest | 0.995 [0.982, 1.000] | 0.820 [0.468, 0.988] | 0.008 | 0.746 | 0.926 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | LSTM | 0.995 [0.984, 1.000] | 0.859 [0.621, 0.992] | 0.008 | 0.758 | 0.929 | 3 |
| ext | dataset:RandomPosOffset_1416 / all | PAMPOS-style | 0.976 [0.967, 0.981] | 0.688 [0.528, 0.946] | 0.007 | 0.751 | 0.928 | 3 |
| ext | dataset:RandomPos_1416 / all | RxWitness | 0.997 [0.995, 0.999] | 0.787 [0.511, 0.959] | 0.005 | 0.896 | 0.957 | 3 |
| ext | dataset:RandomPos_1416 / all | RxWitness+GBDT | 1.000 [1.000, 1.000] | 0.987 [0.941, 1.000] | 0.003 | 0.933 | 0.972 | 3 |
| ext | dataset:RandomPos_1416 / all | RxW count rule | 0.998 [0.997, 0.999] | 0.870 [0.668, 0.994] | 0.005 | 0.882 | 0.955 | 3 |
| ext | dataset:RandomPos_1416 / all | Neighbour vote | 0.999 [0.998, 0.999] | 0.707 [0.198, 0.999] | 0.005 | 0.903 | 0.958 | 3 |
| ext | dataset:RandomPos_1416 / all | ART | 1.000 [0.999, 1.000] | 0.917 [0.715, 0.999] | 0.003 | 0.930 | 0.973 | 3 |
| ext | dataset:RandomPos_1416 / all | GBDT+rcv-dist | 1.000 [1.000, 1.000] | 0.911 [0.683, 1.000] | 0.004 | 0.925 | 0.969 | 3 |
| ext | dataset:RandomPos_1416 / all | CaTCH-style | 0.994 [0.992, 0.995] | 0.889 [0.687, 0.986] | 0.004 | 0.916 | 0.965 | 3 |
| ext | dataset:RandomPos_1416 / all | XGBoost | 1.000 [1.000, 1.000] | 0.900 [0.650, 0.999] | 0.004 | 0.924 | 0.969 | 3 |
| ext | dataset:RandomPos_1416 / all | LightGBM | 1.000 [1.000, 1.000] | 0.911 [0.715, 0.999] | 0.003 | 0.927 | 0.970 | 3 |
| ext | dataset:RandomPos_1416 / all | RandomForest | 1.000 [1.000, 1.000] | 0.900 [0.675, 0.999] | 0.003 | 0.928 | 0.970 | 3 |
| ext | dataset:RandomPos_1416 / all | LSTM | 1.000 [1.000, 1.000] | 0.876 [0.619, 0.999] | 0.003 | 0.928 | 0.970 | 3 |
| ext | dataset:RandomPos_1416 / all | PAMPOS-style | 0.982 [0.980, 0.984] | 0.813 [0.449, 0.983] | 0.005 | 0.896 | 0.955 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | RxWitness | 0.803 [0.769, 0.835] | 0.481 [0.410, 0.547] | 0.012 | 0.592 | 0.807 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | RxWitness+GBDT | 0.813 [0.779, 0.844] | 0.481 [0.388, 0.555] | 0.011 | 0.603 | 0.813 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | RxW count rule | 0.746 [0.716, 0.778] | 0.288 [0.231, 0.350] | 0.011 | 0.491 | 0.722 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | Neighbour vote | 0.745 [0.713, 0.783] | 0.394 [0.280, 0.489] | 0.011 | 0.542 | 0.778 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | ART | 0.570 [0.529, 0.611] | 0.039 [0.018, 0.065] | 0.007 | 0.032 | 0.379 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | GBDT+rcv-dist | 0.587 [0.554, 0.618] | 0.118 [0.085, 0.152] | 0.010 | 0.230 | 0.562 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | CaTCH-style | 0.563 [0.518, 0.609] | 0.017 [0.001, 0.044] | 0.010 | 0.060 | 0.243 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | XGBoost | 0.473 [0.436, 0.507] | 0.004 [0.001, 0.011] | 0.006 | 0.028 | 0.053 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | LightGBM | 0.478 [0.442, 0.512] | 0.004 [0.002, 0.010] | 0.005 | 0.035 | 0.088 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | RandomForest | 0.474 [0.436, 0.513] | 0.004 [0.001, 0.013] | 0.007 | 0.019 | 0.079 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | LSTM | 0.491 [0.427, 0.578] | 0.012 [0.003, 0.031] | 0.008 | 0.045 | 0.137 | 3 |
| ng_highway_2 | dataset:constantPositionOffset / all | PAMPOS-style | 0.512 [0.468, 0.556] | 0.014 [0.000, 0.051] | 0.017 | 0.016 | 0.093 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | RxWitness | 0.490 [0.452, 0.527] | 0.014 [0.003, 0.031] | 0.013 | 0.019 | 0.140 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | RxWitness+GBDT | 0.999 [0.998, 0.999] | 0.984 [0.974, 0.991] | 0.016 | 0.713 | 0.877 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | RxW count rule | 0.496 [0.483, 0.509] | 0.016 [0.004, 0.035] | 0.015 | 0.016 | 0.146 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | Neighbour vote | 0.492 [0.478, 0.507] | 0.009 [0.000, 0.021] | 0.011 | 0.000 | 0.122 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | ART | 0.506 [0.463, 0.549] | 0.010 [0.003, 0.021] | 0.008 | 0.016 | 0.161 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | GBDT+rcv-dist | 0.999 [0.999, 1.000] | 0.984 [0.974, 0.991] | 0.012 | 0.770 | 0.907 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | CaTCH-style | 0.918 [0.883, 0.947] | 0.652 [0.542, 0.759] | 0.014 | 0.654 | 0.843 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | XGBoost | 0.999 [0.999, 1.000] | 0.984 [0.973, 0.992] | 0.013 | 0.742 | 0.894 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | LightGBM | 0.999 [0.998, 1.000] | 0.984 [0.975, 0.991] | 0.015 | 0.720 | 0.883 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | RandomForest | 0.999 [0.998, 0.999] | 0.980 [0.968, 0.988] | 0.015 | 0.715 | 0.880 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | LSTM | 0.997 [0.994, 0.999] | 0.961 [0.938, 0.979] | 0.021 | 0.640 | 0.837 | 3 |
| ng_highway_2 | dataset:constantSpeedOffset / all | PAMPOS-style | 0.848 [0.812, 0.878] | 0.014 [0.008, 0.023] | 0.013 | 0.029 | 0.091 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | RxWitness | 0.546 [0.509, 0.583] | 0.014 [0.003, 0.034] | 0.015 | 0.016 | 0.097 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | RxWitness+GBDT | 0.754 [0.714, 0.785] | 0.231 [0.177, 0.289] | 0.011 | 0.408 | 0.696 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | RxW count rule | 0.519 [0.493, 0.543] | 0.004 [0.000, 0.013] | 0.013 | 0.004 | 0.024 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | Neighbour vote | 0.515 [0.492, 0.537] | 0.003 [0.000, 0.009] | 0.008 | 0.014 | 0.032 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | ART | 0.492 [0.447, 0.539] | 0.007 [0.002, 0.016] | 0.010 | 0.029 | 0.099 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | GBDT+rcv-dist | 0.753 [0.713, 0.783] | 0.235 [0.186, 0.277] | 0.010 | 0.428 | 0.719 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | CaTCH-style | 0.513 [0.472, 0.558] | 0.005 [0.000, 0.020] | 0.009 | 0.042 | 0.015 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | XGBoost | 0.753 [0.717, 0.782] | 0.244 [0.198, 0.288] | 0.010 | 0.438 | 0.719 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | LightGBM | 0.762 [0.724, 0.794] | 0.241 [0.185, 0.289] | 0.010 | 0.447 | 0.725 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | RandomForest | 0.749 [0.718, 0.775] | 0.244 [0.184, 0.297] | 0.012 | 0.388 | 0.683 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | LSTM | 0.836 [0.808, 0.865] | 0.467 [0.378, 0.550] | 0.024 | 0.419 | 0.684 | 3 |
| ng_highway_2 | dataset:positionMirroring / all | PAMPOS-style | 0.682 [0.642, 0.720] | 0.014 [0.003, 0.031] | 0.011 | 0.014 | 0.140 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | RxWitness | 0.853 [0.826, 0.879] | 0.522 [0.326, 0.659] | 0.013 | 0.576 | 0.818 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | RxWitness+GBDT | 1.000 [0.999, 1.000] | 0.989 [0.984, 0.993] | 0.014 | 0.690 | 0.883 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | RxW count rule | 0.776 [0.741, 0.811] | 0.245 [0.179, 0.322] | 0.012 | 0.427 | 0.654 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | Neighbour vote | 0.795 [0.763, 0.827] | 0.480 [0.344, 0.588] | 0.011 | 0.584 | 0.828 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | ART | 0.546 [0.500, 0.593] | 0.033 [0.018, 0.055] | 0.010 | 0.069 | 0.169 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | GBDT+rcv-dist | 1.000 [0.999, 1.000] | 0.987 [0.983, 0.990] | 0.014 | 0.691 | 0.885 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | CaTCH-style | 0.990 [0.988, 0.992] | 0.975 [0.970, 0.980] | 0.013 | 0.710 | 0.892 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | XGBoost | 0.999 [0.999, 1.000] | 0.979 [0.973, 0.986] | 0.011 | 0.734 | 0.903 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | LightGBM | 0.999 [0.999, 1.000] | 0.977 [0.969, 0.983] | 0.011 | 0.738 | 0.906 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | RandomForest | 0.999 [0.999, 1.000] | 0.981 [0.974, 0.987] | 0.014 | 0.693 | 0.884 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | LSTM | 0.999 [0.999, 1.000] | 0.984 [0.974, 0.990] | 0.012 | 0.722 | 0.896 | 3 |
| ng_highway_2 | dataset:randomPositionOffset / all | PAMPOS-style | 0.946 [0.938, 0.953] | 0.915 [0.893, 0.929] | 0.008 | 0.784 | 0.924 | 3 |
| ng_highway_2 | dataset:suddenStop / all | RxWitness | 0.812 [0.757, 0.855] | 0.599 [0.488, 0.690] | 0.016 | 0.374 | 0.650 | 3 |
| ng_highway_2 | dataset:suddenStop / all | RxWitness+GBDT | 0.969 [0.935, 0.991] | 0.937 [0.881, 0.973] | 0.018 | 0.514 | 0.758 | 3 |
| ng_highway_2 | dataset:suddenStop / all | RxW count rule | 0.801 [0.752, 0.842] | 0.425 [0.297, 0.531] | 0.010 | 0.369 | 0.689 | 3 |
| ng_highway_2 | dataset:suddenStop / all | Neighbour vote | 0.799 [0.749, 0.839] | 0.404 [0.269, 0.520] | 0.009 | 0.391 | 0.713 | 3 |
| ng_highway_2 | dataset:suddenStop / all | ART | 0.707 [0.639, 0.769] | 0.344 [0.230, 0.462] | 0.010 | 0.316 | 0.639 | 3 |
| ng_highway_2 | dataset:suddenStop / all | GBDT+rcv-dist | 0.970 [0.938, 0.989] | 0.934 [0.879, 0.971] | 0.021 | 0.451 | 0.717 | 3 |
| ng_highway_2 | dataset:suddenStop / all | CaTCH-style | 0.920 [0.889, 0.946] | 0.481 [0.383, 0.587] | 0.008 | 0.833 | 0.858 | 3 |
| ng_highway_2 | dataset:suddenStop / all | XGBoost | 0.971 [0.946, 0.989] | 0.932 [0.876, 0.971] | 0.011 | 0.722 | 0.860 | 3 |
| ng_highway_2 | dataset:suddenStop / all | LightGBM | 0.968 [0.938, 0.988] | 0.933 [0.878, 0.971] | 0.010 | 0.764 | 0.880 | 3 |
| ng_highway_2 | dataset:suddenStop / all | RandomForest | 0.969 [0.940, 0.987] | 0.935 [0.878, 0.972] | 0.023 | 0.435 | 0.703 | 3 |
| ng_highway_2 | dataset:suddenStop / all | LSTM | 0.949 [0.885, 0.985] | 0.915 [0.827, 0.963] | 0.066 | 0.425 | 0.607 | 3 |
| ng_highway_2 | dataset:suddenStop / all | PAMPOS-style | 0.809 [0.773, 0.850] | 0.022 [0.009, 0.039] | 0.019 | 0.010 | 0.066 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | RxWitness | 0.874 [0.861, 0.886] | 0.255 [0.168, 0.326] | 0.007 | 0.528 | 0.803 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | RxWitness+GBDT | 0.910 [0.900, 0.919] | 0.458 [0.353, 0.559] | 0.008 | 0.641 | 0.867 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | RxW count rule | 0.796 [0.778, 0.813] | 0.209 [0.120, 0.291] | 0.007 | 0.489 | 0.775 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | Neighbour vote | 0.808 [0.792, 0.824] | 0.266 [0.175, 0.357] | 0.007 | 0.517 | 0.807 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | ART | 0.559 [0.534, 0.587] | 0.197 [0.169, 0.226] | 0.014 | 0.312 | 0.605 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | GBDT+rcv-dist | 0.764 [0.743, 0.783] | 0.230 [0.199, 0.263] | 0.017 | 0.324 | 0.615 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | CaTCH-style | 0.558 [0.532, 0.583] | 0.013 [0.005, 0.026] | 0.010 | 0.048 | 0.132 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | XGBoost | 0.499 [0.472, 0.524] | 0.017 [0.011, 0.023] | 0.017 | 0.036 | 0.103 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | LightGBM | 0.500 [0.470, 0.527] | 0.014 [0.008, 0.023] | 0.017 | 0.034 | 0.089 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | RandomForest | 0.502 [0.472, 0.529] | 0.015 [0.007, 0.027] | 0.017 | 0.027 | 0.091 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | LSTM | 0.496 [0.455, 0.530] | 0.017 [0.008, 0.032] | 0.022 | 0.027 | 0.085 | 3 |
| ng_urban_2 | dataset:constantPositionOffset / all | PAMPOS-style | 0.495 [0.473, 0.517] | 0.011 [0.007, 0.017] | 0.010 | 0.040 | 0.112 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | RxWitness | 0.515 [0.484, 0.548] | 0.015 [0.003, 0.032] | 0.011 | 0.016 | 0.106 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | RxWitness+GBDT | 1.000 [1.000, 1.000] | 0.995 [0.992, 0.996] | 0.009 | 0.755 | 0.922 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | RxW count rule | 0.505 [0.490, 0.521] | 0.013 [0.003, 0.026] | 0.011 | 0.011 | 0.088 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | Neighbour vote | 0.507 [0.493, 0.521] | 0.015 [0.005, 0.028] | 0.011 | 0.027 | 0.122 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | ART | 0.499 [0.474, 0.526] | 0.012 [0.008, 0.016] | 0.014 | 0.027 | 0.096 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | GBDT+rcv-dist | 1.000 [1.000, 1.000] | 0.994 [0.991, 0.996] | 0.008 | 0.769 | 0.927 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | CaTCH-style | 0.968 [0.956, 0.978] | 0.591 [0.494, 0.686] | 0.009 | 0.630 | 0.879 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | XGBoost | 1.000 [1.000, 1.000] | 0.993 [0.989, 0.995] | 0.008 | 0.775 | 0.929 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | LightGBM | 1.000 [1.000, 1.000] | 0.994 [0.990, 0.997] | 0.008 | 0.775 | 0.929 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | RandomForest | 1.000 [0.999, 1.000] | 0.991 [0.985, 0.995] | 0.009 | 0.748 | 0.919 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | LSTM | 1.000 [0.999, 1.000] | 0.992 [0.983, 0.997] | 0.009 | 0.754 | 0.921 | 3 |
| ng_urban_2 | dataset:constantSpeedOffset / all | PAMPOS-style | 0.941 [0.932, 0.949] | 0.054 [0.009, 0.186] | 0.010 | 0.046 | 0.268 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | RxWitness | 0.577 [0.554, 0.598] | 0.015 [0.001, 0.035] | 0.015 | 0.037 | 0.101 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | RxWitness+GBDT | 0.805 [0.790, 0.821] | 0.361 [0.336, 0.390] | 0.024 | 0.304 | 0.622 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | RxW count rule | 0.535 [0.523, 0.547] | 0.013 [0.001, 0.032] | 0.015 | 0.028 | 0.090 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | Neighbour vote | 0.535 [0.524, 0.547] | 0.015 [0.002, 0.028] | 0.015 | 0.033 | 0.098 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | ART | 0.485 [0.459, 0.511] | 0.022 [0.013, 0.035] | 0.018 | 0.034 | 0.110 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | GBDT+rcv-dist | 0.802 [0.786, 0.819] | 0.378 [0.347, 0.403] | 0.028 | 0.276 | 0.592 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | CaTCH-style | 0.628 [0.608, 0.648] | 0.018 [0.008, 0.031] | 0.017 | 0.023 | 0.086 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | XGBoost | 0.801 [0.787, 0.816] | 0.370 [0.337, 0.408] | 0.024 | 0.311 | 0.632 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | LightGBM | 0.797 [0.781, 0.816] | 0.359 [0.331, 0.392] | 0.023 | 0.305 | 0.625 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | RandomForest | 0.771 [0.756, 0.788] | 0.318 [0.284, 0.348] | 0.023 | 0.283 | 0.601 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | LSTM | 0.954 [0.946, 0.964] | 0.721 [0.692, 0.750] | 0.024 | 0.464 | 0.762 | 3 |
| ng_urban_2 | dataset:positionMirroring / all | PAMPOS-style | 0.744 [0.728, 0.762] | 0.019 [0.010, 0.030] | 0.009 | 0.054 | 0.183 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | RxWitness | 0.919 [0.911, 0.928] | 0.243 [0.119, 0.342] | 0.010 | 0.394 | 0.697 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | RxWitness+GBDT | 1.000 [1.000, 1.000] | 0.999 [0.998, 1.000] | 0.008 | 0.780 | 0.928 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | RxW count rule | 0.845 [0.826, 0.861] | 0.160 [0.062, 0.257] | 0.010 | 0.301 | 0.592 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | Neighbour vote | 0.857 [0.840, 0.872] | 0.236 [0.124, 0.332] | 0.010 | 0.426 | 0.716 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | ART | 0.542 [0.517, 0.568] | 0.124 [0.105, 0.145] | 0.016 | 0.183 | 0.440 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | GBDT+rcv-dist | 1.000 [1.000, 1.000] | 0.998 [0.997, 0.999] | 0.008 | 0.781 | 0.928 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | CaTCH-style | 0.996 [0.995, 0.996] | 0.991 [0.990, 0.991] | 0.007 | 0.800 | 0.935 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | XGBoost | 1.000 [1.000, 1.000] | 0.996 [0.995, 0.998] | 0.008 | 0.779 | 0.927 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | LightGBM | 1.000 [1.000, 1.000] | 0.997 [0.995, 0.998] | 0.008 | 0.773 | 0.925 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | RandomForest | 1.000 [1.000, 1.000] | 0.996 [0.995, 0.998] | 0.008 | 0.775 | 0.926 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | LSTM | 1.000 [1.000, 1.000] | 0.997 [0.996, 0.999] | 0.007 | 0.794 | 0.933 | 3 |
| ng_urban_2 | dataset:randomPositionOffset / all | PAMPOS-style | 0.981 [0.980, 0.983] | 0.979 [0.976, 0.981] | 0.011 | 0.717 | 0.901 | 3 |
| ng_urban_2 | dataset:suddenStop / all | RxWitness | 0.938 [0.927, 0.947] | 0.782 [0.718, 0.833] | 0.013 | 0.526 | 0.800 | 3 |
| ng_urban_2 | dataset:suddenStop / all | RxWitness+GBDT | 0.993 [0.989, 0.996] | 0.984 [0.976, 0.991] | 0.009 | 0.707 | 0.890 | 3 |
| ng_urban_2 | dataset:suddenStop / all | RxW count rule | 0.917 [0.903, 0.929] | 0.748 [0.686, 0.804] | 0.013 | 0.508 | 0.791 | 3 |
| ng_urban_2 | dataset:suddenStop / all | Neighbour vote | 0.922 [0.909, 0.933] | 0.784 [0.732, 0.821] | 0.013 | 0.536 | 0.805 | 3 |
| ng_urban_2 | dataset:suddenStop / all | ART | 0.848 [0.822, 0.870] | 0.717 [0.678, 0.752] | 0.015 | 0.468 | 0.759 | 3 |
| ng_urban_2 | dataset:suddenStop / all | GBDT+rcv-dist | 0.994 [0.991, 0.997] | 0.983 [0.974, 0.991] | 0.005 | 0.803 | 0.931 | 3 |
| ng_urban_2 | dataset:suddenStop / all | CaTCH-style | 0.947 [0.922, 0.967] | 0.411 [0.274, 0.582] | 0.016 | 0.337 | 0.653 | 3 |
| ng_urban_2 | dataset:suddenStop / all | XGBoost | 0.993 [0.990, 0.996] | 0.983 [0.974, 0.991] | 0.004 | 0.856 | 0.949 | 3 |
| ng_urban_2 | dataset:suddenStop / all | LightGBM | 0.992 [0.988, 0.996] | 0.983 [0.974, 0.990] | 0.006 | 0.781 | 0.922 | 3 |
| ng_urban_2 | dataset:suddenStop / all | RandomForest | 0.993 [0.989, 0.996] | 0.983 [0.974, 0.991] | 0.008 | 0.722 | 0.899 | 3 |
| ng_urban_2 | dataset:suddenStop / all | LSTM | 0.993 [0.988, 0.996] | 0.984 [0.976, 0.991] | 0.012 | 0.621 | 0.853 | 3 |
| ng_urban_2 | dataset:suddenStop / all | PAMPOS-style | 0.907 [0.895, 0.917] | 0.013 [0.007, 0.021] | 0.010 | 0.029 | 0.065 | 3 |

### Table C: adaptive suite (content-only injection on clean base traces)

| scenario | family/subset | method | AUROC [95% CI] | TPR@1%FPR [95% CI] | test FPR | pi3_precision | pi10_precision | seeds |
|---|---|---|---|---|---|---|---|---|
| ext | offset / all | RxWitness | 0.573 [0.475, 0.679] | 0.062 [0.022, 0.134] | 0.011 | 0.044 | 0.555 | 3 |
| ext | offset / all | RxWitness+GBDT | 0.707 [0.608, 0.787] | 0.152 [0.088, 0.259] | 0.014 | 0.132 | 0.709 | 3 |
| ext | offset / all | RxW count rule | 0.575 [0.512, 0.648] | 0.075 [0.027, 0.143] | 0.008 | 0.187 | 0.679 | 3 |
| ext | offset / all | Neighbour vote | 0.574 [0.513, 0.645] | 0.085 [0.036, 0.169] | 0.009 | 0.133 | 0.656 | 3 |
| ext | offset / all | ART | 0.631 [0.529, 0.740] | 0.067 [0.021, 0.122] | 0.011 | 0.076 | 0.577 | 3 |
| ext | offset / all | GBDT+rcv-dist | 0.699 [0.611, 0.781] | 0.124 [0.063, 0.200] | 0.015 | 0.115 | 0.648 | 3 |
| ext | offset / all | CaTCH-style | 0.533 [0.473, 0.604] | 0.036 [0.006, 0.096] | 0.009 | 0.054 | 0.518 | 3 |
| ext | offset / all | XGBoost | 0.525 [0.447, 0.607] | 0.007 [0.000, 0.024] | 0.004 | 0.139 | 0.066 | 3 |
| ext | offset / all | LightGBM | 0.524 [0.443, 0.586] | 0.008 [0.000, 0.022] | 0.008 | 0.156 | 0.066 | 3 |
| ext | offset / all | RandomForest | 0.518 [0.449, 0.576] | 0.006 [0.000, 0.019] | 0.007 | 0.191 | 0.064 | 3 |
| ext | offset / all | LSTM | 0.509 [0.442, 0.585] | 0.014 [0.003, 0.030] | 0.008 | 0.004 | 0.261 | 3 |
| ext | offset / all | PAMPOS-style | 0.508 [0.454, 0.564] | 0.015 [0.006, 0.025] | 0.014 | 0.047 | 0.099 | 3 |
| ext | offset / offset=10 | RxWitness | 0.565 [0.383, 0.823] | 0.023 [0.000, 0.294] | 0.011 | 0.011 | 0.097 | 3 |
| ext | offset / offset=10 | RxWitness+GBDT | 0.581 [0.402, 0.802] | 0.034 [0.000, 0.247] | 0.014 | 0.018 | 0.092 | 3 |
| ext | offset / offset=10 | RxW count rule | 0.496 [0.388, 0.602] | 0.002 [0.000, 0.013] | 0.008 | 0.000 | 0.018 | 3 |
| ext | offset / offset=10 | Neighbour vote | 0.500 [0.390, 0.617] | 0.006 [0.000, 0.066] | 0.009 | 0.004 | 0.060 | 3 |
| ext | offset / offset=10 | ART | 0.544 [0.367, 0.756] | 0.029 [0.000, 0.269] | 0.011 | 0.025 | 0.082 | 3 |
| ext | offset / offset=10 | GBDT+rcv-dist | 0.570 [0.399, 0.794] | 0.034 [0.000, 0.237] | 0.015 | 0.026 | 0.081 | 3 |
| ext | offset / offset=10 | CaTCH-style | 0.507 [0.390, 0.655] | 0.002 [0.000, 0.009] | 0.009 | 0.000 | 0.018 | 3 |
| ext | offset / offset=10 | XGBoost | 0.534 [0.401, 0.697] | 0.000 [0.000, 0.000] | 0.004 | 0.000 | 0.000 | 3 |
| ext | offset / offset=10 | LightGBM | 0.517 [0.396, 0.686] | 0.003 [0.000, 0.010] | 0.008 | 0.013 | 0.035 | 3 |
| ext | offset / offset=10 | RandomForest | 0.505 [0.378, 0.682] | 0.000 [0.000, 0.000] | 0.007 | 0.000 | 0.000 | 3 |
| ext | offset / offset=10 | LSTM | 0.505 [0.338, 0.682] | 0.010 [0.000, 0.073] | 0.008 | 0.000 | 0.109 | 3 |
| ext | offset / offset=10 | PAMPOS-style | 0.522 [0.385, 0.627] | 0.012 [0.000, 0.069] | 0.014 | 0.006 | 0.085 | 3 |
| ext | offset / offset=100 | RxWitness | 0.485 [0.311, 0.627] | 0.024 [0.000, 0.120] | 0.011 | 0.106 | 0.171 | 3 |
| ext | offset / offset=100 | RxWitness+GBDT | 0.822 [0.712, 0.929] | 0.111 [0.016, 0.324] | 0.014 | 0.245 | 0.424 | 3 |
| ext | offset / offset=100 | RxW count rule | 0.589 [0.455, 0.709] | 0.070 [0.000, 0.280] | 0.008 | 0.210 | 0.436 | 3 |
| ext | offset / offset=100 | Neighbour vote | 0.585 [0.457, 0.702] | 0.071 [0.000, 0.208] | 0.009 | 0.220 | 0.466 | 3 |
| ext | offset / offset=100 | ART | 0.658 [0.535, 0.753] | 0.023 [0.000, 0.089] | 0.011 | 0.027 | 0.158 | 3 |
| ext | offset / offset=100 | GBDT+rcv-dist | 0.820 [0.712, 0.912] | 0.081 [0.008, 0.234] | 0.015 | 0.169 | 0.318 | 3 |
| ext | offset / offset=100 | CaTCH-style | 0.458 [0.327, 0.595] | 0.002 [0.000, 0.009] | 0.009 | 0.003 | 0.016 | 3 |
| ext | offset / offset=100 | XGBoost | 0.598 [0.397, 0.746] | 0.000 [0.000, 0.000] | 0.004 | 0.000 | 0.000 | 3 |
| ext | offset / offset=100 | LightGBM | 0.562 [0.436, 0.712] | 0.001 [0.000, 0.008] | 0.008 | 0.003 | 0.022 | 3 |
| ext | offset / offset=100 | RandomForest | 0.559 [0.427, 0.702] | 0.001 [0.000, 0.004] | 0.007 | 0.004 | 0.014 | 3 |
| ext | offset / offset=100 | LSTM | 0.528 [0.303, 0.708] | 0.017 [0.000, 0.048] | 0.008 | 0.059 | 0.235 | 3 |
| ext | offset / offset=100 | PAMPOS-style | 0.520 [0.418, 0.676] | 0.019 [0.000, 0.065] | 0.014 | 0.032 | 0.127 | 3 |
| ext | offset / offset=20 | RxWitness | 0.496 [0.386, 0.656] | 0.011 [0.000, 0.133] | 0.011 | 0.002 | 0.116 | 3 |
| ext | offset / offset=20 | RxWitness+GBDT | 0.573 [0.432, 0.701] | 0.019 [0.000, 0.097] | 0.014 | 0.003 | 0.135 | 3 |
| ext | offset / offset=20 | RxW count rule | 0.498 [0.401, 0.614] | 0.010 [0.000, 0.057] | 0.008 | 0.049 | 0.140 | 3 |
| ext | offset / offset=20 | Neighbour vote | 0.499 [0.399, 0.608] | 0.021 [0.000, 0.083] | 0.009 | 0.083 | 0.245 | 3 |
| ext | offset / offset=20 | ART | 0.497 [0.352, 0.679] | 0.012 [0.000, 0.105] | 0.011 | 0.016 | 0.111 | 3 |
| ext | offset / offset=20 | GBDT+rcv-dist | 0.561 [0.419, 0.685] | 0.030 [0.000, 0.155] | 0.015 | 0.002 | 0.163 | 3 |
| ext | offset / offset=20 | CaTCH-style | 0.512 [0.386, 0.673] | 0.006 [0.000, 0.041] | 0.009 | 0.008 | 0.076 | 3 |
| ext | offset / offset=20 | XGBoost | 0.560 [0.388, 0.686] | 0.017 [0.000, 0.118] | 0.004 | 0.000 | 0.249 | 3 |
| ext | offset / offset=20 | LightGBM | 0.557 [0.408, 0.689] | 0.017 [0.000, 0.085] | 0.008 | 0.099 | 0.245 | 3 |
| ext | offset / offset=20 | RandomForest | 0.538 [0.387, 0.668] | 0.017 [0.000, 0.092] | 0.007 | 0.125 | 0.341 | 3 |
| ext | offset / offset=20 | LSTM | 0.478 [0.267, 0.673] | 0.017 [0.000, 0.060] | 0.008 | 0.060 | 0.268 | 3 |
| ext | offset / offset=20 | PAMPOS-style | 0.509 [0.410, 0.641] | 0.017 [0.000, 0.058] | 0.014 | 0.041 | 0.136 | 3 |
| ext | offset / offset=200 | RxWitness | 0.754 [0.616, 0.885] | 0.073 [0.000, 0.230] | 0.011 | 0.168 | 0.348 | 3 |
| ext | offset / offset=200 | RxWitness+GBDT | 0.900 [0.854, 0.943] | 0.311 [0.162, 0.500] | 0.014 | 0.358 | 0.644 | 3 |
| ext | offset / offset=200 | RxW count rule | 0.604 [0.470, 0.755] | 0.079 [0.000, 0.214] | 0.008 | 0.246 | 0.477 | 3 |
| ext | offset / offset=200 | Neighbour vote | 0.608 [0.477, 0.750] | 0.111 [0.000, 0.283] | 0.009 | 0.271 | 0.532 | 3 |
| ext | offset / offset=200 | ART | 0.888 [0.805, 0.955] | 0.062 [0.004, 0.210] | 0.011 | 0.106 | 0.287 | 3 |
| ext | offset / offset=200 | GBDT+rcv-dist | 0.892 [0.836, 0.942] | 0.232 [0.080, 0.386] | 0.015 | 0.250 | 0.555 | 3 |
| ext | offset / offset=200 | CaTCH-style | 0.578 [0.455, 0.674] | 0.028 [0.000, 0.059] | 0.009 | 0.063 | 0.220 | 3 |
| ext | offset / offset=200 | XGBoost | 0.531 [0.420, 0.649] | 0.000 [0.000, 0.000] | 0.004 | 0.000 | 0.000 | 3 |
| ext | offset / offset=200 | LightGBM | 0.537 [0.416, 0.665] | 0.002 [0.000, 0.014] | 0.008 | 0.000 | 0.036 | 3 |
| ext | offset / offset=200 | RandomForest | 0.529 [0.438, 0.633] | 0.000 [0.000, 0.000] | 0.007 | 0.000 | 0.000 | 3 |
| ext | offset / offset=200 | LSTM | 0.532 [0.355, 0.670] | 0.004 [0.000, 0.026] | 0.008 | 0.013 | 0.062 | 3 |
| ext | offset / offset=200 | PAMPOS-style | 0.485 [0.376, 0.575] | 0.021 [0.000, 0.075] | 0.014 | 0.035 | 0.130 | 3 |
| ext | offset / offset=300 | RxWitness | 0.866 [0.724, 0.933] | 0.313 [0.091, 0.620] | 0.011 | 0.505 | 0.717 | 3 |
| ext | offset / offset=300 | RxWitness+GBDT | 0.953 [0.855, 0.983] | 0.640 [0.436, 0.866] | 0.014 | 0.571 | 0.809 | 3 |
| ext | offset / offset=300 | RxW count rule | 0.769 [0.664, 0.900] | 0.342 [0.142, 0.592] | 0.008 | 0.614 | 0.811 | 3 |
| ext | offset / offset=300 | Neighbour vote | 0.769 [0.669, 0.886] | 0.373 [0.165, 0.635] | 0.009 | 0.590 | 0.817 | 3 |
| ext | offset / offset=300 | ART | 0.951 [0.823, 0.987] | 0.385 [0.145, 0.704] | 0.011 | 0.510 | 0.743 | 3 |
| ext | offset / offset=300 | GBDT+rcv-dist | 0.948 [0.856, 0.978] | 0.526 [0.322, 0.737] | 0.015 | 0.526 | 0.761 | 3 |
| ext | offset / offset=300 | CaTCH-style | 0.732 [0.635, 0.829] | 0.231 [0.029, 0.518] | 0.009 | 0.501 | 0.714 | 3 |
| ext | offset / offset=300 | XGBoost | 0.495 [0.283, 0.640] | 0.001 [0.000, 0.014] | 0.004 | 0.000 | 0.019 | 3 |
| ext | offset / offset=300 | LightGBM | 0.510 [0.273, 0.656] | 0.008 [0.000, 0.045] | 0.008 | 0.000 | 0.097 | 3 |
| ext | offset / offset=300 | RandomForest | 0.498 [0.312, 0.665] | 0.006 [0.000, 0.036] | 0.007 | 0.000 | 0.183 | 3 |
| ext | offset / offset=300 | LSTM | 0.521 [0.245, 0.704] | 0.009 [0.000, 0.069] | 0.008 | 0.000 | 0.087 | 3 |
| ext | offset / offset=300 | PAMPOS-style | 0.509 [0.427, 0.634] | 0.006 [0.000, 0.039] | 0.014 | 0.013 | 0.042 | 3 |
| ext | offset / offset=5 | RxWitness | 0.457 [0.233, 0.639] | 0.004 [0.000, 0.022] | 0.011 | 0.015 | 0.042 | 3 |
| ext | offset / offset=5 | RxWitness+GBDT | 0.536 [0.300, 0.730] | 0.020 [0.000, 0.098] | 0.014 | 0.058 | 0.110 | 3 |
| ext | offset / offset=5 | RxW count rule | 0.500 [0.409, 0.619] | 0.008 [0.000, 0.053] | 0.008 | 0.027 | 0.127 | 3 |
| ext | offset / offset=5 | Neighbour vote | 0.497 [0.409, 0.608] | 0.004 [0.000, 0.027] | 0.009 | 0.016 | 0.054 | 3 |
| ext | offset / offset=5 | ART | 0.486 [0.259, 0.722] | 0.007 [0.000, 0.033] | 0.011 | 0.010 | 0.045 | 3 |
| ext | offset / offset=5 | GBDT+rcv-dist | 0.534 [0.334, 0.718] | 0.014 [0.000, 0.093] | 0.015 | 0.038 | 0.073 | 3 |
| ext | offset / offset=5 | CaTCH-style | 0.501 [0.337, 0.703] | 0.002 [0.000, 0.015] | 0.009 | 0.008 | 0.031 | 3 |
| ext | offset / offset=5 | XGBoost | 0.491 [0.260, 0.669] | 0.022 [0.000, 0.142] | 0.004 | 0.082 | 0.291 | 3 |
| ext | offset / offset=5 | LightGBM | 0.502 [0.268, 0.709] | 0.014 [0.000, 0.123] | 0.008 | 0.000 | 0.146 | 3 |
| ext | offset / offset=5 | RandomForest | 0.519 [0.297, 0.756] | 0.012 [0.000, 0.108] | 0.007 | 0.004 | 0.180 | 3 |
| ext | offset / offset=5 | LSTM | 0.476 [0.201, 0.675] | 0.023 [0.000, 0.108] | 0.008 | 0.114 | 0.311 | 3 |
| ext | offset / offset=5 | PAMPOS-style | 0.485 [0.402, 0.594] | 0.017 [0.000, 0.050] | 0.014 | 0.041 | 0.147 | 3 |
| ext | offset / offset=50 | RxWitness | 0.503 [0.375, 0.667] | 0.022 [0.000, 0.197] | 0.011 | 0.023 | 0.188 | 3 |
| ext | offset / offset=50 | RxWitness+GBDT | 0.676 [0.564, 0.822] | 0.054 [0.000, 0.202] | 0.014 | 0.106 | 0.337 | 3 |
| ext | offset / offset=50 | RxW count rule | 0.591 [0.473, 0.751] | 0.053 [0.000, 0.179] | 0.008 | 0.143 | 0.423 | 3 |
| ext | offset / offset=50 | Neighbour vote | 0.587 [0.477, 0.739] | 0.052 [0.000, 0.190] | 0.009 | 0.125 | 0.387 | 3 |
| ext | offset / offset=50 | ART | 0.537 [0.422, 0.712] | 0.008 [0.000, 0.088] | 0.011 | 0.000 | 0.076 | 3 |
| ext | offset / offset=50 | GBDT+rcv-dist | 0.660 [0.479, 0.801] | 0.044 [0.000, 0.195] | 0.015 | 0.095 | 0.278 | 3 |
| ext | offset / offset=50 | CaTCH-style | 0.478 [0.322, 0.612] | 0.003 [0.000, 0.016] | 0.009 | 0.005 | 0.050 | 3 |
| ext | offset / offset=50 | XGBoost | 0.488 [0.304, 0.772] | 0.004 [0.000, 0.029] | 0.004 | 0.064 | 0.098 | 3 |
| ext | offset / offset=50 | LightGBM | 0.495 [0.340, 0.696] | 0.005 [0.000, 0.049] | 0.008 | 0.016 | 0.082 | 3 |
| ext | offset / offset=50 | RandomForest | 0.487 [0.334, 0.693] | 0.003 [0.000, 0.027] | 0.007 | 0.027 | 0.136 | 3 |
| ext | offset / offset=50 | LSTM | 0.538 [0.400, 0.741] | 0.015 [0.000, 0.081] | 0.008 | 0.028 | 0.238 | 3 |
| ext | offset / offset=50 | PAMPOS-style | 0.520 [0.389, 0.671] | 0.015 [0.000, 0.056] | 0.014 | 0.044 | 0.143 | 3 |
| ext | power / power0.5|offset=100 | RxWitness | 0.352 [0.196, 0.545] | 0.003 [0.000, 0.032] | 0.011 | 0.022 | 0.030 | 3 |
| ext | power / power0.5|offset=100 | RxWitness+GBDT | 0.813 [0.703, 0.882] | 0.176 [0.040, 0.367] | 0.011 | 0.346 | 0.588 | 3 |
| ext | power / power0.5|offset=100 | RxW count rule | 0.578 [0.421, 0.703] | 0.054 [0.000, 0.198] | 0.008 | 0.146 | 0.356 | 3 |
| ext | power / power0.5|offset=100 | Neighbour vote | 0.575 [0.424, 0.700] | 0.051 [0.000, 0.155] | 0.009 | 0.155 | 0.379 | 3 |
| ext | power / power0.5|offset=100 | ART | 0.542 [0.442, 0.637] | 0.000 [0.000, 0.000] | 0.011 | 0.000 | 0.000 | 3 |
| ext | power / power0.5|offset=100 | GBDT+rcv-dist | 0.791 [0.677, 0.872] | 0.064 [0.000, 0.187] | 0.013 | 0.162 | 0.311 | 3 |
| ext | power / power0.5|offset=100 | CaTCH-style | 0.394 [0.242, 0.572] | 0.001 [0.000, 0.006] | 0.009 | 0.000 | 0.005 | 3 |
| ext | power / power0.5|offset=100 | LightGBM | 0.559 [0.421, 0.691] | 0.002 [0.000, 0.009] | 0.008 | 0.003 | 0.022 | 3 |
| ext | power / power0.5|offset=50 | RxWitness | 0.247 [0.145, 0.415] | 0.002 [0.000, 0.019] | 0.011 | 0.000 | 0.022 | 3 |
| ext | power / power0.5|offset=50 | RxWitness+GBDT | 0.823 [0.765, 0.893] | 0.117 [0.023, 0.205] | 0.011 | 0.302 | 0.581 | 3 |
| ext | power / power0.5|offset=50 | RxW count rule | 0.568 [0.466, 0.752] | 0.046 [0.000, 0.178] | 0.008 | 0.143 | 0.378 | 3 |
| ext | power / power0.5|offset=50 | Neighbour vote | 0.564 [0.466, 0.738] | 0.042 [0.000, 0.193] | 0.009 | 0.119 | 0.320 | 3 |
| ext | power / power0.5|offset=50 | ART | 0.341 [0.230, 0.478] | 0.000 [0.000, 0.000] | 0.011 | 0.000 | 0.000 | 3 |
| ext | power / power0.5|offset=50 | GBDT+rcv-dist | 0.742 [0.619, 0.821] | 0.044 [0.000, 0.121] | 0.013 | 0.130 | 0.319 | 3 |
| ext | power / power0.5|offset=50 | CaTCH-style | 0.407 [0.250, 0.563] | 0.002 [0.000, 0.013] | 0.009 | 0.003 | 0.035 | 3 |
| ext | power / power0.5|offset=50 | LightGBM | 0.493 [0.345, 0.702] | 0.004 [0.000, 0.044] | 0.008 | 0.016 | 0.076 | 3 |
| ext | power / power0.75|offset=100 | RxWitness | 0.393 [0.217, 0.574] | 0.004 [0.000, 0.032] | 0.011 | 0.025 | 0.034 | 3 |
| ext | power / power0.75|offset=100 | RxWitness+GBDT | 0.812 [0.722, 0.913] | 0.120 [0.027, 0.313] | 0.014 | 0.253 | 0.434 | 3 |
| ext | power / power0.75|offset=100 | RxW count rule | 0.568 [0.412, 0.691] | 0.051 [0.000, 0.180] | 0.008 | 0.156 | 0.366 | 3 |
| ext | power / power0.75|offset=100 | Neighbour vote | 0.565 [0.413, 0.689] | 0.050 [0.000, 0.136] | 0.009 | 0.159 | 0.383 | 3 |
| ext | power / power0.75|offset=100 | ART | 0.602 [0.517, 0.712] | 0.000 [0.000, 0.000] | 0.011 | 0.000 | 0.000 | 3 |
| ext | power / power0.75|offset=100 | GBDT+rcv-dist | 0.803 [0.685, 0.901] | 0.065 [0.000, 0.253] | 0.012 | 0.172 | 0.313 | 3 |
| ext | power / power0.75|offset=100 | CaTCH-style | 0.409 [0.277, 0.581] | 0.001 [0.000, 0.010] | 0.009 | 0.000 | 0.011 | 3 |
| ext | power / power0.75|offset=100 | LightGBM | 0.562 [0.440, 0.700] | 0.001 [0.000, 0.009] | 0.008 | 0.003 | 0.022 | 3 |
| ext | power / power0.75|offset=50 | RxWitness | 0.342 [0.245, 0.489] | 0.003 [0.000, 0.023] | 0.011 | 0.000 | 0.026 | 3 |
| ext | power / power0.75|offset=50 | RxWitness+GBDT | 0.718 [0.609, 0.823] | 0.072 [0.007, 0.163] | 0.014 | 0.179 | 0.388 | 3 |
| ext | power / power0.75|offset=50 | RxW count rule | 0.563 [0.463, 0.750] | 0.044 [0.000, 0.178] | 0.008 | 0.143 | 0.378 | 3 |
| ext | power / power0.75|offset=50 | Neighbour vote | 0.559 [0.462, 0.738] | 0.041 [0.000, 0.188] | 0.009 | 0.125 | 0.325 | 3 |
| ext | power / power0.75|offset=50 | ART | 0.447 [0.332, 0.630] | 0.000 [0.000, 0.000] | 0.011 | 0.000 | 0.000 | 3 |
| ext | power / power0.75|offset=50 | GBDT+rcv-dist | 0.673 [0.533, 0.781] | 0.050 [0.000, 0.137] | 0.012 | 0.145 | 0.339 | 3 |
| ext | power / power0.75|offset=50 | CaTCH-style | 0.425 [0.263, 0.585] | 0.003 [0.000, 0.013] | 0.009 | 0.005 | 0.040 | 3 |
| ext | power / power0.75|offset=50 | LightGBM | 0.495 [0.338, 0.697] | 0.004 [0.000, 0.042] | 0.008 | 0.016 | 0.076 | 3 |
| ng_highway_2 | drift / all | RxWitness | 0.676 [0.639, 0.714] | 0.169 [0.059, 0.254] | 0.010 | 0.282 | 0.629 | 3 |
| ng_highway_2 | drift / all | RxWitness+GBDT | 0.883 [0.850, 0.912] | 0.549 [0.468, 0.628] | 0.009 | 0.649 | 0.869 | 3 |
| ng_highway_2 | drift / all | RxW count rule | 0.625 [0.591, 0.657] | 0.107 [0.022, 0.214] | 0.010 | 0.181 | 0.487 | 3 |
| ng_highway_2 | drift / all | Neighbour vote | 0.625 [0.591, 0.657] | 0.118 [0.061, 0.176] | 0.010 | 0.208 | 0.514 | 3 |
| ng_highway_2 | drift / all | ART | 0.526 [0.484, 0.561] | 0.058 [0.041, 0.076] | 0.009 | 0.144 | 0.427 | 3 |
| ng_highway_2 | drift / all | GBDT+rcv-dist | 0.831 [0.789, 0.864] | 0.515 [0.424, 0.606] | 0.009 | 0.631 | 0.866 | 3 |
| ng_highway_2 | drift / all | CaTCH-style | 0.586 [0.533, 0.633] | 0.003 [0.000, 0.013] | 0.005 | 0.003 | 0.198 | 3 |
| ng_highway_2 | drift / all | XGBoost | 0.817 [0.768, 0.858] | 0.494 [0.404, 0.597] | 0.008 | 0.651 | 0.876 | 3 |
| ng_highway_2 | drift / all | LightGBM | 0.818 [0.766, 0.859] | 0.485 [0.389, 0.582] | 0.007 | 0.670 | 0.884 | 3 |
| ng_highway_2 | drift / all | RandomForest | 0.813 [0.763, 0.852] | 0.475 [0.394, 0.570] | 0.010 | 0.590 | 0.842 | 3 |
| ng_highway_2 | drift / all | LSTM | 0.866 [0.828, 0.906] | 0.583 [0.491, 0.682] | 0.007 | 0.720 | 0.905 | 3 |
| ng_highway_2 | drift / all | PAMPOS-style | 0.610 [0.554, 0.660] | 0.016 [0.008, 0.025] | 0.015 | 0.025 | 0.071 | 3 |
| ng_highway_2 | drift / drift=20 | RxWitness | 0.634 [0.580, 0.681] | 0.076 [0.016, 0.155] | 0.010 | 0.107 | 0.399 | 3 |
| ng_highway_2 | drift / drift=20 | RxWitness+GBDT | 0.839 [0.797, 0.877] | 0.403 [0.325, 0.516] | 0.009 | 0.492 | 0.829 | 3 |
| ng_highway_2 | drift / drift=20 | RxW count rule | 0.582 [0.535, 0.618] | 0.046 [0.003, 0.133] | 0.010 | 0.064 | 0.291 | 3 |
| ng_highway_2 | drift / drift=20 | Neighbour vote | 0.582 [0.535, 0.617] | 0.049 [0.001, 0.112] | 0.010 | 0.087 | 0.295 | 3 |
| ng_highway_2 | drift / drift=20 | ART | 0.509 [0.452, 0.570] | 0.032 [0.015, 0.054] | 0.009 | 0.065 | 0.289 | 3 |
| ng_highway_2 | drift / drift=20 | GBDT+rcv-dist | 0.799 [0.744, 0.842] | 0.419 [0.301, 0.549] | 0.009 | 0.529 | 0.843 | 3 |
| ng_highway_2 | drift / drift=20 | CaTCH-style | 0.508 [0.413, 0.600] | 0.004 [0.000, 0.022] | 0.005 | 0.010 | 0.030 | 3 |
| ng_highway_2 | drift / drift=20 | XGBoost | 0.797 [0.742, 0.850] | 0.423 [0.302, 0.565] | 0.008 | 0.568 | 0.859 | 3 |
| ng_highway_2 | drift / drift=20 | LightGBM | 0.797 [0.740, 0.847] | 0.408 [0.279, 0.547] | 0.007 | 0.581 | 0.868 | 3 |
| ng_highway_2 | drift / drift=20 | RandomForest | 0.791 [0.734, 0.841] | 0.403 [0.288, 0.548] | 0.010 | 0.496 | 0.824 | 3 |
| ng_highway_2 | drift / drift=20 | LSTM | 0.842 [0.790, 0.897] | 0.512 [0.388, 0.656] | 0.007 | 0.653 | 0.899 | 3 |
| ng_highway_2 | drift / drift=20 | PAMPOS-style | 0.572 [0.505, 0.635] | 0.013 [0.003, 0.028] | 0.015 | 0.024 | 0.108 | 3 |
| ng_highway_2 | drift / drift=50 | RxWitness | 0.721 [0.672, 0.760] | 0.269 [0.103, 0.391] | 0.010 | 0.345 | 0.781 | 3 |
| ng_highway_2 | drift / drift=50 | RxWitness+GBDT | 0.931 [0.901, 0.955] | 0.712 [0.644, 0.784] | 0.009 | 0.686 | 0.904 | 3 |
| ng_highway_2 | drift / drift=50 | RxW count rule | 0.670 [0.602, 0.714] | 0.170 [0.027, 0.314] | 0.010 | 0.176 | 0.644 | 3 |
| ng_highway_2 | drift / drift=50 | Neighbour vote | 0.670 [0.604, 0.715] | 0.193 [0.100, 0.260] | 0.010 | 0.264 | 0.711 | 3 |
| ng_highway_2 | drift / drift=50 | ART | 0.541 [0.454, 0.600] | 0.084 [0.046, 0.114] | 0.009 | 0.166 | 0.525 | 3 |
| ng_highway_2 | drift / drift=50 | GBDT+rcv-dist | 0.866 [0.824, 0.906] | 0.621 [0.532, 0.707] | 0.009 | 0.662 | 0.885 | 3 |
| ng_highway_2 | drift / drift=50 | CaTCH-style | 0.668 [0.608, 0.718] | 0.003 [0.000, 0.009] | 0.005 | 0.016 | 0.130 | 3 |
| ng_highway_2 | drift / drift=50 | XGBoost | 0.840 [0.779, 0.893] | 0.574 [0.481, 0.668] | 0.008 | 0.679 | 0.890 | 3 |
| ng_highway_2 | drift / drift=50 | LightGBM | 0.841 [0.781, 0.891] | 0.571 [0.476, 0.671] | 0.007 | 0.701 | 0.898 | 3 |
| ng_highway_2 | drift / drift=50 | RandomForest | 0.838 [0.781, 0.889] | 0.557 [0.471, 0.660] | 0.010 | 0.621 | 0.863 | 3 |
| ng_highway_2 | drift / drift=50 | LSTM | 0.892 [0.847, 0.930] | 0.662 [0.569, 0.761] | 0.007 | 0.750 | 0.917 | 3 |
| ng_highway_2 | drift / drift=50 | PAMPOS-style | 0.653 [0.594, 0.716] | 0.019 [0.007, 0.036] | 0.015 | 0.019 | 0.153 | 3 |
| ng_highway_2 | offset / all | RxWitness | 0.772 [0.722, 0.814] | 0.413 [0.287, 0.511] | 0.010 | 0.565 | 0.795 | 3 |
| ng_highway_2 | offset / all | RxWitness+GBDT | 0.769 [0.710, 0.814] | 0.420 [0.300, 0.536] | 0.020 | 0.438 | 0.677 | 3 |
| ng_highway_2 | offset / all | RxW count rule | 0.724 [0.680, 0.764] | 0.346 [0.232, 0.465] | 0.010 | 0.532 | 0.759 | 3 |
| ng_highway_2 | offset / all | Neighbour vote | 0.725 [0.681, 0.765] | 0.364 [0.270, 0.460] | 0.010 | 0.542 | 0.767 | 3 |
| ng_highway_2 | offset / all | ART | 0.595 [0.551, 0.641] | 0.202 [0.135, 0.283] | 0.009 | 0.462 | 0.693 | 3 |
| ng_highway_2 | offset / all | GBDT+rcv-dist | 0.622 [0.575, 0.667] | 0.214 [0.154, 0.296] | 0.025 | 0.283 | 0.488 | 3 |
| ng_highway_2 | offset / all | CaTCH-style | 0.588 [0.529, 0.663] | 0.189 [0.099, 0.301] | 0.023 | 0.275 | 0.477 | 3 |
| ng_highway_2 | offset / all | XGBoost | 0.506 [0.455, 0.569] | 0.015 [0.005, 0.035] | 0.012 | 0.022 | 0.159 | 3 |
| ng_highway_2 | offset / all | LightGBM | 0.504 [0.452, 0.563] | 0.029 [0.004, 0.082] | 0.023 | 0.029 | 0.231 | 3 |
| ng_highway_2 | offset / all | RandomForest | 0.499 [0.445, 0.567] | 0.032 [0.007, 0.086] | 0.029 | 0.030 | 0.145 | 3 |
| ng_highway_2 | offset / all | LSTM | 0.501 [0.437, 0.580] | 0.006 [0.001, 0.014] | 0.006 | 0.043 | 0.165 | 3 |
| ng_highway_2 | offset / all | PAMPOS-style | 0.494 [0.462, 0.531] | 0.012 [0.007, 0.019] | 0.012 | 0.029 | 0.085 | 3 |
| ng_highway_2 | offset / offset=10 | RxWitness | 0.608 [0.509, 0.684] | 0.043 [0.000, 0.163] | 0.010 | 0.081 | 0.410 | 3 |
| ng_highway_2 | offset / offset=10 | RxWitness+GBDT | 0.590 [0.465, 0.694] | 0.060 [0.002, 0.222] | 0.020 | 0.067 | 0.347 | 3 |
| ng_highway_2 | offset / offset=10 | RxW count rule | 0.566 [0.491, 0.634] | 0.050 [0.000, 0.191] | 0.010 | 0.107 | 0.380 | 3 |
| ng_highway_2 | offset / offset=10 | Neighbour vote | 0.566 [0.491, 0.632] | 0.037 [0.000, 0.157] | 0.010 | 0.067 | 0.292 | 3 |
| ng_highway_2 | offset / offset=10 | ART | 0.521 [0.432, 0.601] | 0.020 [0.004, 0.064] | 0.009 | 0.069 | 0.203 | 3 |
| ng_highway_2 | offset / offset=10 | GBDT+rcv-dist | 0.517 [0.388, 0.624] | 0.037 [0.008, 0.107] | 0.025 | 0.057 | 0.149 | 3 |
| ng_highway_2 | offset / offset=10 | CaTCH-style | 0.535 [0.446, 0.644] | 0.023 [0.002, 0.080] | 0.023 | 0.028 | 0.079 | 3 |
| ng_highway_2 | offset / offset=10 | XGBoost | 0.519 [0.390, 0.643] | 0.011 [0.000, 0.030] | 0.012 | 0.035 | 0.103 | 3 |
| ng_highway_2 | offset / offset=10 | LightGBM | 0.518 [0.396, 0.638] | 0.033 [0.000, 0.148] | 0.023 | 0.071 | 0.165 | 3 |
| ng_highway_2 | offset / offset=10 | RandomForest | 0.522 [0.387, 0.648] | 0.031 [0.000, 0.135] | 0.029 | 0.042 | 0.116 | 3 |
| ng_highway_2 | offset / offset=10 | LSTM | 0.518 [0.386, 0.650] | 0.009 [0.000, 0.049] | 0.006 | 0.029 | 0.069 | 3 |
| ng_highway_2 | offset / offset=10 | PAMPOS-style | 0.530 [0.435, 0.613] | 0.015 [0.005, 0.033] | 0.012 | 0.029 | 0.109 | 3 |
| ng_highway_2 | offset / offset=100 | RxWitness | 0.863 [0.817, 0.907] | 0.588 [0.429, 0.714] | 0.010 | 0.653 | 0.861 | 3 |
| ng_highway_2 | offset / offset=100 | RxWitness+GBDT | 0.868 [0.815, 0.913] | 0.574 [0.399, 0.732] | 0.020 | 0.513 | 0.763 | 3 |
| ng_highway_2 | offset / offset=100 | RxW count rule | 0.799 [0.721, 0.872] | 0.453 [0.227, 0.668] | 0.010 | 0.585 | 0.824 | 3 |
| ng_highway_2 | offset / offset=100 | Neighbour vote | 0.801 [0.723, 0.873] | 0.501 [0.342, 0.651] | 0.010 | 0.607 | 0.845 | 3 |
| ng_highway_2 | offset / offset=100 | ART | 0.576 [0.458, 0.666] | 0.212 [0.108, 0.312] | 0.009 | 0.454 | 0.716 | 3 |
| ng_highway_2 | offset / offset=100 | GBDT+rcv-dist | 0.637 [0.534, 0.732] | 0.230 [0.118, 0.352] | 0.025 | 0.271 | 0.514 | 3 |
| ng_highway_2 | offset / offset=100 | CaTCH-style | 0.569 [0.473, 0.704] | 0.187 [0.085, 0.354] | 0.023 | 0.268 | 0.531 | 3 |
| ng_highway_2 | offset / offset=100 | XGBoost | 0.487 [0.376, 0.589] | 0.017 [0.000, 0.064] | 0.012 | 0.048 | 0.121 | 3 |
| ng_highway_2 | offset / offset=100 | LightGBM | 0.487 [0.384, 0.595] | 0.040 [0.000, 0.185] | 0.023 | 0.068 | 0.148 | 3 |
| ng_highway_2 | offset / offset=100 | RandomForest | 0.475 [0.374, 0.577] | 0.038 [0.000, 0.163] | 0.029 | 0.054 | 0.125 | 3 |
| ng_highway_2 | offset / offset=100 | LSTM | 0.456 [0.339, 0.547] | 0.003 [0.000, 0.028] | 0.006 | 0.071 | 0.106 | 3 |
| ng_highway_2 | offset / offset=100 | PAMPOS-style | 0.497 [0.405, 0.591] | 0.009 [0.000, 0.029] | 0.012 | 0.017 | 0.071 | 3 |
| ng_highway_2 | offset / offset=20 | RxWitness | 0.712 [0.586, 0.791] | 0.165 [0.007, 0.347] | 0.010 | 0.290 | 0.572 | 3 |
| ng_highway_2 | offset / offset=20 | RxWitness+GBDT | 0.692 [0.531, 0.777] | 0.170 [0.015, 0.390] | 0.020 | 0.203 | 0.444 | 3 |
| ng_highway_2 | offset / offset=20 | RxW count rule | 0.629 [0.546, 0.716] | 0.092 [0.000, 0.244] | 0.010 | 0.211 | 0.431 | 3 |
| ng_highway_2 | offset / offset=20 | Neighbour vote | 0.630 [0.546, 0.717] | 0.097 [0.002, 0.226] | 0.010 | 0.220 | 0.496 | 3 |
| ng_highway_2 | offset / offset=20 | ART | 0.494 [0.373, 0.597] | 0.033 [0.011, 0.062] | 0.009 | 0.089 | 0.300 | 3 |
| ng_highway_2 | offset / offset=20 | GBDT+rcv-dist | 0.517 [0.355, 0.617] | 0.031 [0.012, 0.069] | 0.025 | 0.049 | 0.167 | 3 |
| ng_highway_2 | offset / offset=20 | CaTCH-style | 0.488 [0.362, 0.687] | 0.038 [0.001, 0.123] | 0.023 | 0.044 | 0.144 | 3 |
| ng_highway_2 | offset / offset=20 | XGBoost | 0.485 [0.349, 0.650] | 0.004 [0.000, 0.016] | 0.012 | 0.010 | 0.045 | 3 |
| ng_highway_2 | offset / offset=20 | LightGBM | 0.480 [0.373, 0.628] | 0.006 [0.000, 0.030] | 0.023 | 0.011 | 0.027 | 3 |
| ng_highway_2 | offset / offset=20 | RandomForest | 0.469 [0.360, 0.582] | 0.009 [0.000, 0.035] | 0.029 | 0.011 | 0.040 | 3 |
| ng_highway_2 | offset / offset=20 | LSTM | 0.485 [0.353, 0.623] | 0.007 [0.000, 0.043] | 0.006 | 0.012 | 0.106 | 3 |
| ng_highway_2 | offset / offset=20 | PAMPOS-style | 0.516 [0.418, 0.612] | 0.013 [0.002, 0.035] | 0.012 | 0.020 | 0.113 | 3 |
| ng_highway_2 | offset / offset=200 | RxWitness | 0.910 [0.821, 0.970] | 0.755 [0.507, 0.919] | 0.010 | 0.695 | 0.875 | 3 |
| ng_highway_2 | offset / offset=200 | RxWitness+GBDT | 0.928 [0.857, 0.980] | 0.761 [0.517, 0.925] | 0.020 | 0.569 | 0.783 | 3 |
| ng_highway_2 | offset / offset=200 | RxW count rule | 0.877 [0.744, 0.957] | 0.677 [0.408, 0.901] | 0.010 | 0.679 | 0.868 | 3 |
| ng_highway_2 | offset / offset=200 | Neighbour vote | 0.878 [0.747, 0.958] | 0.717 [0.490, 0.897] | 0.010 | 0.688 | 0.880 | 3 |
| ng_highway_2 | offset / offset=200 | ART | 0.684 [0.590, 0.759] | 0.370 [0.237, 0.484] | 0.009 | 0.563 | 0.814 | 3 |
| ng_highway_2 | offset / offset=200 | GBDT+rcv-dist | 0.740 [0.653, 0.832] | 0.387 [0.265, 0.519] | 0.025 | 0.365 | 0.621 | 3 |
| ng_highway_2 | offset / offset=200 | CaTCH-style | 0.669 [0.552, 0.772] | 0.347 [0.185, 0.479] | 0.023 | 0.350 | 0.663 | 3 |
| ng_highway_2 | offset / offset=200 | XGBoost | 0.532 [0.412, 0.727] | 0.017 [0.000, 0.054] | 0.012 | 0.026 | 0.148 | 3 |
| ng_highway_2 | offset / offset=200 | LightGBM | 0.529 [0.417, 0.701] | 0.029 [0.000, 0.131] | 0.023 | 0.027 | 0.155 | 3 |
| ng_highway_2 | offset / offset=200 | RandomForest | 0.528 [0.401, 0.704] | 0.037 [0.003, 0.146] | 0.029 | 0.024 | 0.141 | 3 |
| ng_highway_2 | offset / offset=200 | LSTM | 0.513 [0.370, 0.707] | 0.009 [0.000, 0.035] | 0.006 | 0.038 | 0.207 | 3 |
| ng_highway_2 | offset / offset=200 | PAMPOS-style | 0.470 [0.399, 0.544] | 0.013 [0.003, 0.029] | 0.012 | 0.023 | 0.109 | 3 |
| ng_highway_2 | offset / offset=300 | RxWitness | 0.963 [0.918, 0.989] | 0.915 [0.821, 0.977] | 0.010 | 0.734 | 0.906 | 3 |
| ng_highway_2 | offset / offset=300 | RxWitness+GBDT | 0.968 [0.924, 0.992] | 0.920 [0.835, 0.978] | 0.020 | 0.599 | 0.827 | 3 |
| ng_highway_2 | offset / offset=300 | RxW count rule | 0.956 [0.912, 0.984] | 0.877 [0.748, 0.947] | 0.010 | 0.714 | 0.900 | 3 |
| ng_highway_2 | offset / offset=300 | Neighbour vote | 0.958 [0.915, 0.986] | 0.902 [0.818, 0.953] | 0.010 | 0.724 | 0.908 | 3 |
| ng_highway_2 | offset / offset=300 | ART | 0.875 [0.770, 0.934] | 0.691 [0.506, 0.807] | 0.009 | 0.697 | 0.893 | 3 |
| ng_highway_2 | offset / offset=300 | GBDT+rcv-dist | 0.849 [0.735, 0.924] | 0.687 [0.504, 0.806] | 0.025 | 0.474 | 0.742 | 3 |
| ng_highway_2 | offset / offset=300 | CaTCH-style | 0.857 [0.751, 0.923] | 0.652 [0.432, 0.813] | 0.023 | 0.505 | 0.785 | 3 |
| ng_highway_2 | offset / offset=300 | XGBoost | 0.481 [0.359, 0.648] | 0.009 [0.000, 0.026] | 0.012 | 0.010 | 0.072 | 3 |
| ng_highway_2 | offset / offset=300 | LightGBM | 0.493 [0.379, 0.651] | 0.023 [0.000, 0.104] | 0.023 | 0.014 | 0.100 | 3 |
| ng_highway_2 | offset / offset=300 | RandomForest | 0.487 [0.385, 0.654] | 0.022 [0.000, 0.100] | 0.029 | 0.004 | 0.064 | 3 |
| ng_highway_2 | offset / offset=300 | LSTM | 0.506 [0.396, 0.615] | 0.002 [0.000, 0.014] | 0.006 | 0.008 | 0.056 | 3 |
| ng_highway_2 | offset / offset=300 | PAMPOS-style | 0.485 [0.406, 0.599] | 0.011 [0.001, 0.029] | 0.012 | 0.027 | 0.090 | 3 |
| ng_highway_2 | offset / offset=5 | RxWitness | 0.522 [0.441, 0.636] | 0.012 [0.000, 0.055] | 0.010 | 0.043 | 0.217 | 3 |
| ng_highway_2 | offset / offset=5 | RxWitness+GBDT | 0.535 [0.439, 0.668] | 0.023 [0.000, 0.094] | 0.020 | 0.054 | 0.204 | 3 |
| ng_highway_2 | offset / offset=5 | RxW count rule | 0.518 [0.480, 0.561] | 0.017 [0.000, 0.060] | 0.010 | 0.044 | 0.237 | 3 |
| ng_highway_2 | offset / offset=5 | Neighbour vote | 0.517 [0.480, 0.559] | 0.016 [0.000, 0.055] | 0.010 | 0.028 | 0.189 | 3 |
| ng_highway_2 | offset / offset=5 | ART | 0.533 [0.468, 0.595] | 0.014 [0.004, 0.029] | 0.009 | 0.043 | 0.178 | 3 |
| ng_highway_2 | offset / offset=5 | GBDT+rcv-dist | 0.533 [0.426, 0.662] | 0.029 [0.002, 0.107] | 0.025 | 0.021 | 0.121 | 3 |
| ng_highway_2 | offset / offset=5 | CaTCH-style | 0.505 [0.394, 0.634] | 0.028 [0.002, 0.122] | 0.023 | 0.028 | 0.090 | 3 |
| ng_highway_2 | offset / offset=5 | XGBoost | 0.543 [0.419, 0.689] | 0.011 [0.000, 0.031] | 0.012 | 0.033 | 0.120 | 3 |
| ng_highway_2 | offset / offset=5 | LightGBM | 0.541 [0.401, 0.685] | 0.038 [0.002, 0.154] | 0.023 | 0.095 | 0.214 | 3 |
| ng_highway_2 | offset / offset=5 | RandomForest | 0.529 [0.404, 0.678] | 0.049 [0.002, 0.223] | 0.029 | 0.041 | 0.169 | 3 |
| ng_highway_2 | offset / offset=5 | LSTM | 0.539 [0.437, 0.634] | 0.004 [0.000, 0.029] | 0.006 | 0.020 | 0.077 | 3 |
| ng_highway_2 | offset / offset=5 | PAMPOS-style | 0.501 [0.435, 0.583] | 0.012 [0.000, 0.031] | 0.012 | 0.030 | 0.090 | 3 |
| ng_highway_2 | offset / offset=50 | RxWitness | 0.829 [0.764, 0.884] | 0.414 [0.110, 0.663] | 0.010 | 0.550 | 0.807 | 3 |
| ng_highway_2 | offset / offset=50 | RxWitness+GBDT | 0.812 [0.715, 0.892] | 0.436 [0.163, 0.601] | 0.020 | 0.454 | 0.718 | 3 |
| ng_highway_2 | offset / offset=50 | RxW count rule | 0.730 [0.592, 0.833] | 0.272 [0.040, 0.468] | 0.010 | 0.434 | 0.699 | 3 |
| ng_highway_2 | offset / offset=50 | Neighbour vote | 0.731 [0.594, 0.834] | 0.300 [0.110, 0.427] | 0.010 | 0.459 | 0.769 | 3 |
| ng_highway_2 | offset / offset=50 | ART | 0.497 [0.379, 0.616] | 0.093 [0.036, 0.169] | 0.009 | 0.289 | 0.545 | 3 |
| ng_highway_2 | offset / offset=50 | GBDT+rcv-dist | 0.571 [0.450, 0.653] | 0.117 [0.057, 0.196] | 0.025 | 0.170 | 0.378 | 3 |
| ng_highway_2 | offset / offset=50 | CaTCH-style | 0.514 [0.377, 0.648] | 0.071 [0.018, 0.119] | 0.023 | 0.142 | 0.325 | 3 |
| ng_highway_2 | offset / offset=50 | XGBoost | 0.484 [0.380, 0.606] | 0.032 [0.000, 0.137] | 0.012 | 0.055 | 0.232 | 3 |
| ng_highway_2 | offset / offset=50 | LightGBM | 0.475 [0.377, 0.611] | 0.033 [0.000, 0.121] | 0.023 | 0.047 | 0.198 | 3 |
| ng_highway_2 | offset / offset=50 | RandomForest | 0.475 [0.363, 0.606] | 0.040 [0.000, 0.133] | 0.029 | 0.035 | 0.178 | 3 |
| ng_highway_2 | offset / offset=50 | LSTM | 0.481 [0.326, 0.671] | 0.005 [0.000, 0.028] | 0.006 | 0.012 | 0.125 | 3 |
| ng_highway_2 | offset / offset=50 | PAMPOS-style | 0.469 [0.396, 0.556] | 0.009 [0.001, 0.021] | 0.012 | 0.016 | 0.083 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | RxWitness | 0.947 [0.874, 0.984] | 0.798 [0.644, 0.929] | 0.010 | 0.648 | 0.877 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | RxWitness+GBDT | 0.963 [0.930, 0.989] | 0.802 [0.664, 0.929] | 0.018 | 0.492 | 0.797 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | RxW count rule | 0.896 [0.826, 0.961] | 0.738 [0.523, 0.906] | 0.010 | 0.616 | 0.866 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | Neighbour vote | 0.897 [0.829, 0.963] | 0.780 [0.639, 0.925] | 0.010 | 0.630 | 0.874 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | ART | 0.282 [0.188, 0.364] | 0.000 [0.000, 0.000] | 0.009 | 0.000 | 0.000 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | GBDT+rcv-dist | 0.713 [0.624, 0.815] | 0.025 [0.000, 0.088] | 0.012 | 0.031 | 0.160 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | CaTCH-style | 0.335 [0.196, 0.538] | 0.013 [0.000, 0.072] | 0.023 | 0.007 | 0.030 | 3 |
| ng_highway_2 | power / power0.5|offset=100 | LightGBM | 0.494 [0.375, 0.620] | 0.044 [0.000, 0.207] | 0.023 | 0.039 | 0.110 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | RxWitness | 0.969 [0.944, 0.993] | 0.809 [0.598, 0.961] | 0.010 | 0.659 | 0.871 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | RxWitness+GBDT | 0.982 [0.958, 0.996] | 0.824 [0.640, 0.954] | 0.018 | 0.507 | 0.790 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | RxW count rule | 0.902 [0.804, 0.979] | 0.746 [0.440, 0.936] | 0.010 | 0.630 | 0.854 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | Neighbour vote | 0.903 [0.807, 0.980] | 0.791 [0.597, 0.946] | 0.010 | 0.643 | 0.869 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | ART | 0.180 [0.143, 0.229] | 0.000 [0.000, 0.000] | 0.009 | 0.000 | 0.000 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | GBDT+rcv-dist | 0.806 [0.765, 0.843] | 0.049 [0.006, 0.190] | 0.012 | 0.056 | 0.237 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | CaTCH-style | 0.292 [0.186, 0.459] | 0.015 [0.000, 0.058] | 0.023 | 0.016 | 0.054 | 3 |
| ng_highway_2 | power / power0.5|offset=50 | LightGBM | 0.464 [0.358, 0.599] | 0.034 [0.000, 0.145] | 0.023 | 0.026 | 0.153 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | RxWitness | 0.887 [0.802, 0.944] | 0.644 [0.482, 0.767] | 0.010 | 0.652 | 0.854 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | RxWitness+GBDT | 0.900 [0.848, 0.959] | 0.639 [0.516, 0.759] | 0.013 | 0.581 | 0.817 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | RxW count rule | 0.830 [0.761, 0.898] | 0.539 [0.283, 0.730] | 0.010 | 0.597 | 0.828 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | Neighbour vote | 0.832 [0.765, 0.899] | 0.595 [0.447, 0.748] | 0.010 | 0.618 | 0.849 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | ART | 0.407 [0.295, 0.506] | 0.010 [0.001, 0.030] | 0.009 | 0.024 | 0.093 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | GBDT+rcv-dist | 0.621 [0.547, 0.696] | 0.022 [0.000, 0.082] | 0.013 | 0.036 | 0.158 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | CaTCH-style | 0.416 [0.283, 0.599] | 0.019 [0.000, 0.094] | 0.023 | 0.012 | 0.049 | 3 |
| ng_highway_2 | power / power0.75|offset=100 | LightGBM | 0.490 [0.380, 0.608] | 0.043 [0.000, 0.195] | 0.023 | 0.056 | 0.133 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | RxWitness | 0.936 [0.877, 0.971] | 0.696 [0.394, 0.869] | 0.010 | 0.687 | 0.873 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | RxWitness+GBDT | 0.944 [0.898, 0.977] | 0.716 [0.467, 0.863] | 0.013 | 0.626 | 0.845 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | RxW count rule | 0.852 [0.720, 0.938] | 0.607 [0.297, 0.791] | 0.010 | 0.642 | 0.852 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | Neighbour vote | 0.854 [0.722, 0.938] | 0.649 [0.401, 0.802] | 0.010 | 0.660 | 0.868 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | ART | 0.301 [0.246, 0.357] | 0.000 [0.000, 0.000] | 0.009 | 0.000 | 0.000 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | GBDT+rcv-dist | 0.688 [0.627, 0.756] | 0.030 [0.000, 0.139] | 0.013 | 0.057 | 0.163 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | CaTCH-style | 0.362 [0.264, 0.499] | 0.015 [0.000, 0.053] | 0.023 | 0.020 | 0.062 | 3 |
| ng_highway_2 | power / power0.75|offset=50 | LightGBM | 0.472 [0.367, 0.610] | 0.031 [0.000, 0.128] | 0.023 | 0.040 | 0.176 | 3 |
| ng_highway_2 | replay / all | RxWitness | 0.788 [0.738, 0.831] | 0.509 [0.448, 0.573] | 0.012 | 0.469 | 0.796 | 3 |
| ng_highway_2 | replay / all | RxWitness+GBDT | 0.901 [0.880, 0.922] | 0.605 [0.537, 0.672] | 0.012 | 0.530 | 0.817 | 3 |
| ng_highway_2 | replay / all | RxW count rule | 0.789 [0.755, 0.823] | 0.421 [0.305, 0.551] | 0.010 | 0.425 | 0.792 | 3 |
| ng_highway_2 | replay / all | Neighbour vote | 0.794 [0.762, 0.826] | 0.466 [0.396, 0.534] | 0.007 | 0.551 | 0.858 | 3 |
| ng_highway_2 | replay / all | ART | 0.607 [0.565, 0.653] | 0.217 [0.163, 0.277] | 0.009 | 0.291 | 0.702 | 3 |
| ng_highway_2 | replay / all | GBDT+rcv-dist | 0.746 [0.701, 0.787] | 0.323 [0.258, 0.398] | 0.015 | 0.357 | 0.692 | 3 |
| ng_highway_2 | replay / all | CaTCH-style | 0.680 [0.615, 0.743] | 0.148 [0.078, 0.209] | 0.003 | 0.507 | 0.835 | 3 |
| ng_highway_2 | replay / all | XGBoost | 0.638 [0.598, 0.690] | 0.153 [0.113, 0.193] | 0.011 | 0.276 | 0.587 | 3 |
| ng_highway_2 | replay / all | LightGBM | 0.630 [0.585, 0.679] | 0.151 [0.113, 0.193] | 0.012 | 0.269 | 0.565 | 3 |
| ng_highway_2 | replay / all | RandomForest | 0.630 [0.582, 0.686] | 0.157 [0.116, 0.198] | 0.014 | 0.232 | 0.518 | 3 |
| ng_highway_2 | replay / all | LSTM | 0.786 [0.743, 0.830] | 0.405 [0.291, 0.539] | 0.053 | 0.203 | 0.468 | 3 |
| ng_highway_2 | replay / all | PAMPOS-style | 0.655 [0.598, 0.729] | 0.082 [0.053, 0.122] | 0.011 | 0.200 | 0.442 | 3 |
| ng_highway_2 | replay / replay=10 | RxWitness | 0.856 [0.784, 0.928] | 0.632 [0.516, 0.763] | 0.012 | 0.570 | 0.833 | 3 |
| ng_highway_2 | replay / replay=10 | RxWitness+GBDT | 0.942 [0.913, 0.966] | 0.710 [0.607, 0.826] | 0.012 | 0.609 | 0.850 | 3 |
| ng_highway_2 | replay / replay=10 | RxW count rule | 0.832 [0.781, 0.889] | 0.567 [0.410, 0.748] | 0.010 | 0.591 | 0.848 | 3 |
| ng_highway_2 | replay / replay=10 | Neighbour vote | 0.840 [0.789, 0.896] | 0.617 [0.508, 0.747] | 0.007 | 0.685 | 0.892 | 3 |
| ng_highway_2 | replay / replay=10 | ART | 0.671 [0.598, 0.740] | 0.380 [0.293, 0.480] | 0.009 | 0.516 | 0.804 | 3 |
| ng_highway_2 | replay / replay=10 | GBDT+rcv-dist | 0.822 [0.739, 0.877] | 0.470 [0.375, 0.587] | 0.015 | 0.479 | 0.758 | 3 |
| ng_highway_2 | replay / replay=10 | CaTCH-style | 0.747 [0.668, 0.833] | 0.197 [0.116, 0.283] | 0.004 | 0.686 | 0.850 | 3 |
| ng_highway_2 | replay / replay=10 | XGBoost | 0.642 [0.567, 0.728] | 0.177 [0.116, 0.255] | 0.011 | 0.331 | 0.607 | 3 |
| ng_highway_2 | replay / replay=10 | LightGBM | 0.625 [0.545, 0.706] | 0.179 [0.117, 0.257] | 0.012 | 0.316 | 0.595 | 3 |
| ng_highway_2 | replay / replay=10 | RandomForest | 0.634 [0.558, 0.728] | 0.185 [0.120, 0.257] | 0.015 | 0.274 | 0.538 | 3 |
| ng_highway_2 | replay / replay=10 | LSTM | 0.786 [0.725, 0.843] | 0.428 [0.302, 0.616] | 0.056 | 0.227 | 0.486 | 3 |
| ng_highway_2 | replay / replay=10 | PAMPOS-style | 0.643 [0.539, 0.759] | 0.096 [0.048, 0.153] | 0.012 | 0.224 | 0.453 | 3 |
| ng_highway_2 | replay / replay=2 | RxWitness | 0.723 [0.638, 0.801] | 0.367 [0.279, 0.469] | 0.012 | 0.446 | 0.761 | 3 |
| ng_highway_2 | replay / replay=2 | RxWitness+GBDT | 0.846 [0.815, 0.880] | 0.461 [0.343, 0.570] | 0.012 | 0.505 | 0.799 | 3 |
| ng_highway_2 | replay / replay=2 | RxW count rule | 0.726 [0.668, 0.786] | 0.256 [0.116, 0.436] | 0.010 | 0.278 | 0.729 | 3 |
| ng_highway_2 | replay / replay=2 | Neighbour vote | 0.730 [0.677, 0.783] | 0.299 [0.207, 0.405] | 0.007 | 0.517 | 0.808 | 3 |
| ng_highway_2 | replay / replay=2 | ART | 0.545 [0.492, 0.598] | 0.073 [0.041, 0.122] | 0.009 | 0.126 | 0.480 | 3 |
| ng_highway_2 | replay / replay=2 | GBDT+rcv-dist | 0.661 [0.613, 0.729] | 0.185 [0.143, 0.243] | 0.015 | 0.275 | 0.587 | 3 |
| ng_highway_2 | replay / replay=2 | CaTCH-style | 0.621 [0.536, 0.724] | 0.074 [0.020, 0.129] | 0.004 | 0.563 | 0.779 | 3 |
| ng_highway_2 | replay / replay=2 | XGBoost | 0.610 [0.541, 0.683] | 0.120 [0.088, 0.155] | 0.011 | 0.251 | 0.541 | 3 |
| ng_highway_2 | replay / replay=2 | LightGBM | 0.600 [0.552, 0.679] | 0.112 [0.084, 0.149] | 0.012 | 0.224 | 0.507 | 3 |
| ng_highway_2 | replay / replay=2 | RandomForest | 0.600 [0.530, 0.684] | 0.121 [0.086, 0.165] | 0.015 | 0.188 | 0.466 | 3 |
| ng_highway_2 | replay / replay=2 | LSTM | 0.758 [0.698, 0.819] | 0.363 [0.241, 0.500] | 0.056 | 0.206 | 0.469 | 3 |
| ng_highway_2 | replay / replay=2 | PAMPOS-style | 0.633 [0.559, 0.715] | 0.052 [0.025, 0.098] | 0.012 | 0.155 | 0.361 | 3 |
| ng_highway_2 | replay / replay=5 | RxWitness | 0.802 [0.729, 0.874] | 0.559 [0.427, 0.695] | 0.012 | 0.547 | 0.818 | 3 |
| ng_highway_2 | replay / replay=5 | RxWitness+GBDT | 0.916 [0.884, 0.941] | 0.672 [0.535, 0.782] | 0.012 | 0.609 | 0.836 | 3 |
| ng_highway_2 | replay / replay=5 | RxW count rule | 0.821 [0.756, 0.883] | 0.472 [0.322, 0.623] | 0.010 | 0.585 | 0.826 | 3 |
| ng_highway_2 | replay / replay=5 | Neighbour vote | 0.825 [0.759, 0.883] | 0.519 [0.350, 0.653] | 0.007 | 0.674 | 0.874 | 3 |
| ng_highway_2 | replay / replay=5 | ART | 0.625 [0.542, 0.732] | 0.227 [0.136, 0.360] | 0.009 | 0.430 | 0.717 | 3 |
| ng_highway_2 | replay / replay=5 | GBDT+rcv-dist | 0.743 [0.692, 0.783] | 0.340 [0.248, 0.471] | 0.015 | 0.397 | 0.687 | 3 |
| ng_highway_2 | replay / replay=5 | CaTCH-style | 0.687 [0.602, 0.780] | 0.189 [0.062, 0.338] | 0.004 | 0.666 | 0.874 | 3 |
| ng_highway_2 | replay / replay=5 | XGBoost | 0.636 [0.567, 0.706] | 0.169 [0.110, 0.252] | 0.011 | 0.260 | 0.573 | 3 |
| ng_highway_2 | replay / replay=5 | LightGBM | 0.638 [0.576, 0.710] | 0.171 [0.112, 0.253] | 0.012 | 0.251 | 0.559 | 3 |
| ng_highway_2 | replay / replay=5 | RandomForest | 0.629 [0.566, 0.696] | 0.175 [0.113, 0.263] | 0.015 | 0.215 | 0.504 | 3 |
| ng_highway_2 | replay / replay=5 | LSTM | 0.781 [0.725, 0.841] | 0.435 [0.281, 0.624] | 0.056 | 0.223 | 0.470 | 3 |
| ng_highway_2 | replay / replay=5 | PAMPOS-style | 0.664 [0.548, 0.777] | 0.104 [0.051, 0.208] | 0.012 | 0.185 | 0.466 | 3 |
| ng_urban_2 | drift / all | RxWitness | 0.810 [0.793, 0.826] | 0.131 [0.066, 0.179] | 0.012 | 0.240 | 0.548 | 3 |
| ng_urban_2 | drift / all | RxWitness+GBDT | 0.877 [0.866, 0.887] | 0.382 [0.315, 0.452] | 0.007 | 0.652 | 0.872 | 3 |
| ng_urban_2 | drift / all | RxW count rule | 0.730 [0.710, 0.756] | 0.101 [0.052, 0.145] | 0.011 | 0.194 | 0.489 | 3 |
| ng_urban_2 | drift / all | Neighbour vote | 0.738 [0.718, 0.763] | 0.122 [0.065, 0.187] | 0.010 | 0.279 | 0.556 | 3 |
| ng_urban_2 | drift / all | ART | 0.524 [0.489, 0.559] | 0.123 [0.106, 0.148] | 0.012 | 0.241 | 0.545 | 3 |
| ng_urban_2 | drift / all | GBDT+rcv-dist | 0.691 [0.671, 0.712] | 0.301 [0.281, 0.325] | 0.013 | 0.438 | 0.731 | 3 |
| ng_urban_2 | drift / all | CaTCH-style | 0.582 [0.557, 0.608] | 0.016 [0.006, 0.027] | 0.015 | 0.037 | 0.131 | 3 |
| ng_urban_2 | drift / all | XGBoost | 0.599 [0.570, 0.633] | 0.210 [0.194, 0.227] | 0.012 | 0.368 | 0.661 | 3 |
| ng_urban_2 | drift / all | LightGBM | 0.603 [0.577, 0.632] | 0.209 [0.192, 0.226] | 0.011 | 0.396 | 0.691 | 3 |
| ng_urban_2 | drift / all | RandomForest | 0.597 [0.566, 0.628] | 0.212 [0.196, 0.228] | 0.014 | 0.338 | 0.633 | 3 |
| ng_urban_2 | drift / all | LSTM | 0.660 [0.644, 0.679] | 0.294 [0.275, 0.317] | 0.019 | 0.346 | 0.641 | 3 |
| ng_urban_2 | drift / all | PAMPOS-style | 0.595 [0.564, 0.620] | 0.012 [0.006, 0.019] | 0.010 | 0.047 | 0.126 | 3 |
| ng_urban_2 | drift / drift=20 | RxWitness | 0.764 [0.745, 0.782] | 0.044 [0.008, 0.087] | 0.012 | 0.091 | 0.280 | 3 |
| ng_urban_2 | drift / drift=20 | RxWitness+GBDT | 0.832 [0.817, 0.846] | 0.260 [0.197, 0.331] | 0.007 | 0.549 | 0.817 | 3 |
| ng_urban_2 | drift / drift=20 | RxW count rule | 0.681 [0.653, 0.712] | 0.039 [0.010, 0.081] | 0.011 | 0.067 | 0.255 | 3 |
| ng_urban_2 | drift / drift=20 | Neighbour vote | 0.686 [0.660, 0.715] | 0.047 [0.013, 0.084] | 0.010 | 0.130 | 0.346 | 3 |
| ng_urban_2 | drift / drift=20 | ART | 0.509 [0.478, 0.541] | 0.077 [0.065, 0.093] | 0.012 | 0.175 | 0.413 | 3 |
| ng_urban_2 | drift / drift=20 | GBDT+rcv-dist | 0.648 [0.616, 0.677] | 0.231 [0.213, 0.248] | 0.013 | 0.356 | 0.669 | 3 |
| ng_urban_2 | drift / drift=20 | CaTCH-style | 0.526 [0.500, 0.554] | 0.016 [0.006, 0.031] | 0.015 | 0.031 | 0.063 | 3 |
| ng_urban_2 | drift / drift=20 | XGBoost | 0.596 [0.555, 0.635] | 0.187 [0.163, 0.210] | 0.012 | 0.309 | 0.632 | 3 |
| ng_urban_2 | drift / drift=20 | LightGBM | 0.596 [0.559, 0.628] | 0.185 [0.160, 0.208] | 0.011 | 0.336 | 0.660 | 3 |
| ng_urban_2 | drift / drift=20 | RandomForest | 0.592 [0.551, 0.631] | 0.189 [0.165, 0.210] | 0.014 | 0.282 | 0.601 | 3 |
| ng_urban_2 | drift / drift=20 | LSTM | 0.653 [0.633, 0.675] | 0.279 [0.253, 0.310] | 0.019 | 0.317 | 0.626 | 3 |
| ng_urban_2 | drift / drift=20 | PAMPOS-style | 0.572 [0.532, 0.616] | 0.013 [0.003, 0.025] | 0.010 | 0.051 | 0.122 | 3 |
| ng_urban_2 | drift / drift=50 | RxWitness | 0.856 [0.838, 0.872] | 0.217 [0.125, 0.281] | 0.012 | 0.393 | 0.680 | 3 |
| ng_urban_2 | drift / drift=50 | RxWitness+GBDT | 0.920 [0.910, 0.932] | 0.503 [0.436, 0.574] | 0.007 | 0.712 | 0.897 | 3 |
| ng_urban_2 | drift / drift=50 | RxW count rule | 0.778 [0.754, 0.806] | 0.162 [0.091, 0.216] | 0.011 | 0.347 | 0.623 | 3 |
| ng_urban_2 | drift / drift=50 | Neighbour vote | 0.789 [0.767, 0.814] | 0.195 [0.117, 0.290] | 0.010 | 0.403 | 0.679 | 3 |
| ng_urban_2 | drift / drift=50 | ART | 0.539 [0.492, 0.587] | 0.169 [0.140, 0.208] | 0.012 | 0.322 | 0.615 | 3 |
| ng_urban_2 | drift / drift=50 | GBDT+rcv-dist | 0.734 [0.714, 0.753] | 0.371 [0.334, 0.412] | 0.013 | 0.487 | 0.770 | 3 |
| ng_urban_2 | drift / drift=50 | CaTCH-style | 0.638 [0.597, 0.670] | 0.015 [0.002, 0.032] | 0.015 | 0.037 | 0.083 | 3 |
| ng_urban_2 | drift / drift=50 | XGBoost | 0.603 [0.573, 0.637] | 0.233 [0.214, 0.253] | 0.012 | 0.374 | 0.688 | 3 |
| ng_urban_2 | drift / drift=50 | LightGBM | 0.610 [0.583, 0.641] | 0.233 [0.212, 0.254] | 0.011 | 0.405 | 0.716 | 3 |
| ng_urban_2 | drift / drift=50 | RandomForest | 0.602 [0.570, 0.633] | 0.236 [0.215, 0.257] | 0.014 | 0.345 | 0.661 | 3 |
| ng_urban_2 | drift / drift=50 | LSTM | 0.668 [0.644, 0.691] | 0.309 [0.283, 0.336] | 0.019 | 0.343 | 0.656 | 3 |
| ng_urban_2 | drift / drift=50 | PAMPOS-style | 0.618 [0.587, 0.653] | 0.011 [0.005, 0.018] | 0.010 | 0.034 | 0.122 | 3 |
| ng_urban_2 | offset / all | RxWitness | 0.822 [0.788, 0.853] | 0.358 [0.266, 0.432] | 0.012 | 0.385 | 0.767 | 3 |
| ng_urban_2 | offset / all | RxWitness+GBDT | 0.820 [0.782, 0.850] | 0.420 [0.333, 0.489] | 0.009 | 0.535 | 0.834 | 3 |
| ng_urban_2 | offset / all | RxW count rule | 0.771 [0.746, 0.799] | 0.315 [0.217, 0.396] | 0.011 | 0.347 | 0.748 | 3 |
| ng_urban_2 | offset / all | Neighbour vote | 0.773 [0.749, 0.801] | 0.364 [0.276, 0.449] | 0.011 | 0.422 | 0.775 | 3 |
| ng_urban_2 | offset / all | ART | 0.610 [0.571, 0.652] | 0.284 [0.241, 0.334] | 0.012 | 0.370 | 0.716 | 3 |
| ng_urban_2 | offset / all | GBDT+rcv-dist | 0.659 [0.627, 0.693] | 0.275 [0.234, 0.323] | 0.011 | 0.387 | 0.740 | 3 |
| ng_urban_2 | offset / all | CaTCH-style | 0.598 [0.570, 0.627] | 0.010 [0.003, 0.017] | 0.008 | 0.045 | 0.148 | 3 |
| ng_urban_2 | offset / all | XGBoost | 0.490 [0.466, 0.519] | 0.011 [0.005, 0.018] | 0.011 | 0.018 | 0.122 | 3 |
| ng_urban_2 | offset / all | LightGBM | 0.491 [0.466, 0.519] | 0.012 [0.005, 0.019] | 0.012 | 0.023 | 0.131 | 3 |
| ng_urban_2 | offset / all | RandomForest | 0.493 [0.461, 0.522] | 0.010 [0.003, 0.019] | 0.010 | 0.010 | 0.149 | 3 |
| ng_urban_2 | offset / all | LSTM | 0.503 [0.474, 0.534] | 0.008 [0.004, 0.011] | 0.007 | 0.025 | 0.107 | 3 |
| ng_urban_2 | offset / all | PAMPOS-style | 0.508 [0.476, 0.537] | 0.011 [0.006, 0.017] | 0.010 | 0.031 | 0.103 | 3 |
| ng_urban_2 | offset / offset=10 | RxWitness | 0.656 [0.597, 0.711] | 0.010 [0.000, 0.027] | 0.012 | 0.015 | 0.092 | 3 |
| ng_urban_2 | offset / offset=10 | RxWitness+GBDT | 0.651 [0.574, 0.718] | 0.042 [0.012, 0.084] | 0.009 | 0.127 | 0.338 | 3 |
| ng_urban_2 | offset / offset=10 | RxW count rule | 0.607 [0.559, 0.658] | 0.016 [0.002, 0.034] | 0.011 | 0.027 | 0.139 | 3 |
| ng_urban_2 | offset / offset=10 | Neighbour vote | 0.608 [0.560, 0.655] | 0.025 [0.002, 0.055] | 0.011 | 0.045 | 0.190 | 3 |
| ng_urban_2 | offset / offset=10 | ART | 0.505 [0.449, 0.561] | 0.040 [0.027, 0.060] | 0.012 | 0.102 | 0.275 | 3 |
| ng_urban_2 | offset / offset=10 | GBDT+rcv-dist | 0.523 [0.438, 0.613] | 0.030 [0.015, 0.062] | 0.011 | 0.107 | 0.244 | 3 |
| ng_urban_2 | offset / offset=10 | CaTCH-style | 0.503 [0.417, 0.578] | 0.007 [0.000, 0.026] | 0.008 | 0.015 | 0.072 | 3 |
| ng_urban_2 | offset / offset=10 | XGBoost | 0.495 [0.410, 0.580] | 0.013 [0.004, 0.046] | 0.011 | 0.058 | 0.138 | 3 |
| ng_urban_2 | offset / offset=10 | LightGBM | 0.497 [0.415, 0.581] | 0.014 [0.004, 0.047] | 0.012 | 0.055 | 0.137 | 3 |
| ng_urban_2 | offset / offset=10 | RandomForest | 0.505 [0.437, 0.585] | 0.012 [0.001, 0.060] | 0.010 | 0.063 | 0.134 | 3 |
| ng_urban_2 | offset / offset=10 | LSTM | 0.505 [0.411, 0.595] | 0.008 [0.002, 0.017] | 0.007 | 0.042 | 0.132 | 3 |
| ng_urban_2 | offset / offset=10 | PAMPOS-style | 0.522 [0.448, 0.586] | 0.010 [0.003, 0.027] | 0.010 | 0.030 | 0.100 | 3 |
| ng_urban_2 | offset / offset=100 | RxWitness | 0.925 [0.903, 0.945] | 0.515 [0.337, 0.649] | 0.012 | 0.596 | 0.856 | 3 |
| ng_urban_2 | offset / offset=100 | RxWitness+GBDT | 0.933 [0.914, 0.950] | 0.607 [0.495, 0.705] | 0.009 | 0.690 | 0.902 | 3 |
| ng_urban_2 | offset / offset=100 | RxW count rule | 0.859 [0.805, 0.896] | 0.419 [0.228, 0.574] | 0.011 | 0.546 | 0.834 | 3 |
| ng_urban_2 | offset / offset=100 | Neighbour vote | 0.862 [0.809, 0.898] | 0.506 [0.345, 0.631] | 0.011 | 0.596 | 0.860 | 3 |
| ng_urban_2 | offset / offset=100 | ART | 0.597 [0.534, 0.654] | 0.328 [0.262, 0.419] | 0.012 | 0.462 | 0.773 | 3 |
| ng_urban_2 | offset / offset=100 | GBDT+rcv-dist | 0.719 [0.677, 0.770] | 0.323 [0.263, 0.408] | 0.011 | 0.497 | 0.790 | 3 |
| ng_urban_2 | offset / offset=100 | CaTCH-style | 0.597 [0.540, 0.653] | 0.011 [0.001, 0.030] | 0.008 | 0.049 | 0.153 | 3 |
| ng_urban_2 | offset / offset=100 | XGBoost | 0.495 [0.436, 0.546] | 0.008 [0.002, 0.020] | 0.011 | 0.024 | 0.077 | 3 |
| ng_urban_2 | offset / offset=100 | LightGBM | 0.496 [0.449, 0.541] | 0.008 [0.002, 0.021] | 0.012 | 0.029 | 0.084 | 3 |
| ng_urban_2 | offset / offset=100 | RandomForest | 0.496 [0.437, 0.546] | 0.007 [0.000, 0.038] | 0.010 | 0.030 | 0.071 | 3 |
| ng_urban_2 | offset / offset=100 | LSTM | 0.506 [0.440, 0.588] | 0.011 [0.003, 0.029] | 0.007 | 0.028 | 0.155 | 3 |
| ng_urban_2 | offset / offset=100 | PAMPOS-style | 0.509 [0.463, 0.558] | 0.011 [0.005, 0.021] | 0.010 | 0.041 | 0.126 | 3 |
| ng_urban_2 | offset / offset=20 | RxWitness | 0.777 [0.727, 0.816] | 0.037 [0.005, 0.086] | 0.012 | 0.075 | 0.258 | 3 |
| ng_urban_2 | offset / offset=20 | RxWitness+GBDT | 0.765 [0.720, 0.808] | 0.129 [0.060, 0.202] | 0.009 | 0.284 | 0.610 | 3 |
| ng_urban_2 | offset / offset=20 | RxW count rule | 0.695 [0.643, 0.761] | 0.036 [0.008, 0.076] | 0.011 | 0.075 | 0.273 | 3 |
| ng_urban_2 | offset / offset=20 | Neighbour vote | 0.697 [0.645, 0.760] | 0.053 [0.011, 0.120] | 0.011 | 0.097 | 0.334 | 3 |
| ng_urban_2 | offset / offset=20 | ART | 0.511 [0.453, 0.562] | 0.072 [0.053, 0.093] | 0.012 | 0.137 | 0.407 | 3 |
| ng_urban_2 | offset / offset=20 | GBDT+rcv-dist | 0.533 [0.491, 0.579] | 0.054 [0.037, 0.073] | 0.011 | 0.122 | 0.362 | 3 |
| ng_urban_2 | offset / offset=20 | CaTCH-style | 0.531 [0.459, 0.598] | 0.012 [0.000, 0.034] | 0.008 | 0.034 | 0.131 | 3 |
| ng_urban_2 | offset / offset=20 | XGBoost | 0.464 [0.413, 0.519] | 0.007 [0.002, 0.024] | 0.011 | 0.019 | 0.073 | 3 |
| ng_urban_2 | offset / offset=20 | LightGBM | 0.468 [0.421, 0.513] | 0.007 [0.002, 0.020] | 0.012 | 0.017 | 0.067 | 3 |
| ng_urban_2 | offset / offset=20 | RandomForest | 0.476 [0.429, 0.526] | 0.004 [0.000, 0.020] | 0.010 | 0.014 | 0.047 | 3 |
| ng_urban_2 | offset / offset=20 | LSTM | 0.513 [0.407, 0.610] | 0.011 [0.001, 0.023] | 0.007 | 0.029 | 0.162 | 3 |
| ng_urban_2 | offset / offset=20 | PAMPOS-style | 0.505 [0.448, 0.552] | 0.013 [0.004, 0.029] | 0.010 | 0.036 | 0.126 | 3 |
| ng_urban_2 | offset / offset=200 | RxWitness | 0.956 [0.938, 0.970] | 0.749 [0.578, 0.853] | 0.012 | 0.699 | 0.895 | 3 |
| ng_urban_2 | offset / offset=200 | RxWitness+GBDT | 0.962 [0.941, 0.976] | 0.799 [0.694, 0.880] | 0.009 | 0.753 | 0.922 | 3 |
| ng_urban_2 | offset / offset=200 | RxW count rule | 0.920 [0.878, 0.952] | 0.668 [0.441, 0.804] | 0.011 | 0.687 | 0.888 | 3 |
| ng_urban_2 | offset / offset=200 | Neighbour vote | 0.924 [0.882, 0.955] | 0.772 [0.644, 0.864] | 0.011 | 0.709 | 0.901 | 3 |
| ng_urban_2 | offset / offset=200 | ART | 0.747 [0.676, 0.798] | 0.561 [0.474, 0.630] | 0.012 | 0.613 | 0.851 | 3 |
| ng_urban_2 | offset / offset=200 | GBDT+rcv-dist | 0.818 [0.787, 0.855] | 0.555 [0.474, 0.624] | 0.011 | 0.646 | 0.864 | 3 |
| ng_urban_2 | offset / offset=200 | CaTCH-style | 0.709 [0.630, 0.763] | 0.010 [0.000, 0.024] | 0.008 | 0.058 | 0.124 | 3 |
| ng_urban_2 | offset / offset=200 | XGBoost | 0.490 [0.438, 0.558] | 0.011 [0.001, 0.047] | 0.011 | 0.047 | 0.106 | 3 |
| ng_urban_2 | offset / offset=200 | LightGBM | 0.491 [0.440, 0.556] | 0.012 [0.001, 0.052] | 0.012 | 0.049 | 0.109 | 3 |
| ng_urban_2 | offset / offset=200 | RandomForest | 0.495 [0.432, 0.561] | 0.010 [0.000, 0.051] | 0.010 | 0.054 | 0.112 | 3 |
| ng_urban_2 | offset / offset=200 | LSTM | 0.536 [0.457, 0.640] | 0.007 [0.001, 0.030] | 0.007 | 0.033 | 0.110 | 3 |
| ng_urban_2 | offset / offset=200 | PAMPOS-style | 0.516 [0.455, 0.576] | 0.008 [0.003, 0.018] | 0.010 | 0.022 | 0.085 | 3 |
| ng_urban_2 | offset / offset=300 | RxWitness | 0.974 [0.959, 0.986] | 0.887 [0.811, 0.943] | 0.012 | 0.719 | 0.912 | 3 |
| ng_urban_2 | offset / offset=300 | RxWitness+GBDT | 0.981 [0.966, 0.990] | 0.920 [0.878, 0.950] | 0.009 | 0.769 | 0.933 | 3 |
| ng_urban_2 | offset / offset=300 | RxW count rule | 0.963 [0.941, 0.978] | 0.828 [0.686, 0.923] | 0.011 | 0.713 | 0.910 | 3 |
| ng_urban_2 | offset / offset=300 | Neighbour vote | 0.966 [0.946, 0.981] | 0.909 [0.852, 0.948] | 0.011 | 0.731 | 0.916 | 3 |
| ng_urban_2 | offset / offset=300 | ART | 0.885 [0.821, 0.935] | 0.766 [0.666, 0.838] | 0.012 | 0.667 | 0.889 | 3 |
| ng_urban_2 | offset / offset=300 | GBDT+rcv-dist | 0.898 [0.855, 0.936] | 0.762 [0.660, 0.835] | 0.011 | 0.697 | 0.899 | 3 |
| ng_urban_2 | offset / offset=300 | CaTCH-style | 0.823 [0.777, 0.858] | 0.006 [0.000, 0.020] | 0.008 | 0.022 | 0.079 | 3 |
| ng_urban_2 | offset / offset=300 | XGBoost | 0.498 [0.440, 0.561] | 0.013 [0.002, 0.034] | 0.011 | 0.041 | 0.128 | 3 |
| ng_urban_2 | offset / offset=300 | LightGBM | 0.503 [0.446, 0.567] | 0.013 [0.004, 0.028] | 0.012 | 0.040 | 0.131 | 3 |
| ng_urban_2 | offset / offset=300 | RandomForest | 0.504 [0.433, 0.578] | 0.013 [0.002, 0.033] | 0.010 | 0.043 | 0.145 | 3 |
| ng_urban_2 | offset / offset=300 | LSTM | 0.480 [0.422, 0.556] | 0.006 [0.000, 0.021] | 0.007 | 0.039 | 0.089 | 3 |
| ng_urban_2 | offset / offset=300 | PAMPOS-style | 0.493 [0.453, 0.540] | 0.009 [0.003, 0.024] | 0.010 | 0.036 | 0.106 | 3 |
| ng_urban_2 | offset / offset=5 | RxWitness | 0.569 [0.477, 0.669] | 0.015 [0.000, 0.057] | 0.012 | 0.025 | 0.107 | 3 |
| ng_urban_2 | offset / offset=5 | RxWitness+GBDT | 0.546 [0.469, 0.635] | 0.019 [0.001, 0.067] | 0.009 | 0.047 | 0.165 | 3 |
| ng_urban_2 | offset / offset=5 | RxW count rule | 0.543 [0.499, 0.586] | 0.015 [0.000, 0.055] | 0.011 | 0.026 | 0.111 | 3 |
| ng_urban_2 | offset / offset=5 | Neighbour vote | 0.543 [0.500, 0.585] | 0.016 [0.000, 0.060] | 0.011 | 0.033 | 0.116 | 3 |
| ng_urban_2 | offset / offset=5 | ART | 0.492 [0.435, 0.548] | 0.021 [0.012, 0.031] | 0.012 | 0.046 | 0.165 | 3 |
| ng_urban_2 | offset / offset=5 | GBDT+rcv-dist | 0.493 [0.419, 0.564] | 0.016 [0.004, 0.031] | 0.011 | 0.037 | 0.140 | 3 |
| ng_urban_2 | offset / offset=5 | CaTCH-style | 0.493 [0.441, 0.552] | 0.013 [0.002, 0.030] | 0.008 | 0.041 | 0.161 | 3 |
| ng_urban_2 | offset / offset=5 | XGBoost | 0.504 [0.459, 0.558] | 0.013 [0.003, 0.039] | 0.011 | 0.029 | 0.117 | 3 |
| ng_urban_2 | offset / offset=5 | LightGBM | 0.497 [0.448, 0.555] | 0.014 [0.003, 0.042] | 0.012 | 0.032 | 0.119 | 3 |
| ng_urban_2 | offset / offset=5 | RandomForest | 0.499 [0.426, 0.584] | 0.012 [0.001, 0.045] | 0.010 | 0.033 | 0.104 | 3 |
| ng_urban_2 | offset / offset=5 | LSTM | 0.493 [0.419, 0.559] | 0.007 [0.000, 0.016] | 0.007 | 0.024 | 0.103 | 3 |
| ng_urban_2 | offset / offset=5 | PAMPOS-style | 0.505 [0.451, 0.576] | 0.012 [0.004, 0.030] | 0.010 | 0.039 | 0.111 | 3 |
| ng_urban_2 | offset / offset=50 | RxWitness | 0.885 [0.855, 0.909] | 0.234 [0.116, 0.364] | 0.012 | 0.432 | 0.685 | 3 |
| ng_urban_2 | offset / offset=50 | RxWitness+GBDT | 0.885 [0.851, 0.911] | 0.367 [0.272, 0.469] | 0.009 | 0.586 | 0.820 | 3 |
| ng_urban_2 | offset / offset=50 | RxW count rule | 0.792 [0.731, 0.850] | 0.171 [0.077, 0.302] | 0.011 | 0.378 | 0.631 | 3 |
| ng_urban_2 | offset / offset=50 | Neighbour vote | 0.796 [0.734, 0.852] | 0.210 [0.114, 0.314] | 0.011 | 0.419 | 0.671 | 3 |
| ng_urban_2 | offset / offset=50 | ART | 0.512 [0.443, 0.584] | 0.156 [0.119, 0.203] | 0.012 | 0.309 | 0.592 | 3 |
| ng_urban_2 | offset / offset=50 | GBDT+rcv-dist | 0.609 [0.550, 0.650] | 0.145 [0.115, 0.178] | 0.011 | 0.334 | 0.602 | 3 |
| ng_urban_2 | offset / offset=50 | CaTCH-style | 0.508 [0.441, 0.568] | 0.007 [0.000, 0.021] | 0.008 | 0.020 | 0.068 | 3 |
| ng_urban_2 | offset / offset=50 | XGBoost | 0.483 [0.419, 0.554] | 0.010 [0.001, 0.038] | 0.011 | 0.028 | 0.084 | 3 |
| ng_urban_2 | offset / offset=50 | LightGBM | 0.484 [0.427, 0.546] | 0.012 [0.003, 0.043] | 0.012 | 0.034 | 0.102 | 3 |
| ng_urban_2 | offset / offset=50 | RandomForest | 0.479 [0.415, 0.544] | 0.009 [0.001, 0.025] | 0.010 | 0.033 | 0.103 | 3 |
| ng_urban_2 | offset / offset=50 | LSTM | 0.490 [0.406, 0.558] | 0.004 [0.000, 0.010] | 0.007 | 0.027 | 0.066 | 3 |
| ng_urban_2 | offset / offset=50 | PAMPOS-style | 0.507 [0.448, 0.579] | 0.012 [0.004, 0.025] | 0.010 | 0.043 | 0.111 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | RxWitness | 0.980 [0.966, 0.990] | 0.778 [0.582, 0.900] | 0.012 | 0.620 | 0.851 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | RxWitness+GBDT | 0.986 [0.975, 0.993] | 0.863 [0.753, 0.949] | 0.010 | 0.682 | 0.882 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | RxW count rule | 0.943 [0.894, 0.976] | 0.728 [0.511, 0.869] | 0.011 | 0.617 | 0.842 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | Neighbour vote | 0.947 [0.898, 0.979] | 0.812 [0.664, 0.907] | 0.011 | 0.642 | 0.854 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | ART | 0.199 [0.170, 0.235] | 0.000 [0.000, 0.000] | 0.012 | 0.000 | 0.000 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | GBDT+rcv-dist | 0.760 [0.702, 0.808] | 0.011 [0.003, 0.019] | 0.005 | 0.047 | 0.160 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | CaTCH-style | 0.226 [0.163, 0.327] | 0.005 [0.000, 0.024] | 0.008 | 0.016 | 0.057 | 3 |
| ng_urban_2 | power / power0.5|offset=100 | LightGBM | 0.491 [0.450, 0.527] | 0.008 [0.002, 0.020] | 0.012 | 0.021 | 0.064 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | RxWitness | 0.979 [0.965, 0.990] | 0.756 [0.617, 0.887] | 0.012 | 0.618 | 0.858 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | RxWitness+GBDT | 0.987 [0.978, 0.994] | 0.875 [0.769, 0.943] | 0.010 | 0.686 | 0.901 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | RxW count rule | 0.935 [0.873, 0.971] | 0.713 [0.564, 0.856] | 0.011 | 0.618 | 0.859 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | Neighbour vote | 0.939 [0.876, 0.973] | 0.805 [0.691, 0.910] | 0.011 | 0.642 | 0.876 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | ART | 0.125 [0.105, 0.154] | 0.000 [0.000, 0.000] | 0.012 | 0.000 | 0.000 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | GBDT+rcv-dist | 0.813 [0.774, 0.852] | 0.016 [0.005, 0.031] | 0.005 | 0.057 | 0.198 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | CaTCH-style | 0.174 [0.110, 0.258] | 0.001 [0.000, 0.008] | 0.008 | 0.004 | 0.013 | 3 |
| ng_urban_2 | power / power0.5|offset=50 | LightGBM | 0.479 [0.419, 0.540] | 0.011 [0.002, 0.038] | 0.012 | 0.024 | 0.074 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | RxWitness | 0.919 [0.885, 0.948] | 0.541 [0.339, 0.708] | 0.012 | 0.580 | 0.827 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | RxWitness+GBDT | 0.930 [0.899, 0.956] | 0.560 [0.388, 0.721] | 0.009 | 0.641 | 0.862 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | RxW count rule | 0.862 [0.809, 0.911] | 0.494 [0.294, 0.677] | 0.011 | 0.571 | 0.817 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | Neighbour vote | 0.865 [0.813, 0.913] | 0.560 [0.399, 0.694] | 0.011 | 0.601 | 0.833 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | ART | 0.354 [0.304, 0.402] | 0.012 [0.007, 0.018] | 0.012 | 0.026 | 0.094 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | GBDT+rcv-dist | 0.649 [0.600, 0.696] | 0.010 [0.004, 0.020] | 0.006 | 0.045 | 0.147 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | CaTCH-style | 0.352 [0.282, 0.421] | 0.006 [0.000, 0.022] | 0.008 | 0.024 | 0.080 | 3 |
| ng_urban_2 | power / power0.75|offset=100 | LightGBM | 0.497 [0.457, 0.544] | 0.008 [0.002, 0.021] | 0.012 | 0.022 | 0.073 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | RxWitness | 0.956 [0.939, 0.973] | 0.535 [0.379, 0.655] | 0.012 | 0.583 | 0.824 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | RxWitness+GBDT | 0.967 [0.952, 0.979] | 0.637 [0.524, 0.736] | 0.009 | 0.677 | 0.878 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | RxW count rule | 0.883 [0.815, 0.931] | 0.501 [0.355, 0.615] | 0.011 | 0.582 | 0.824 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | Neighbour vote | 0.887 [0.819, 0.934] | 0.582 [0.466, 0.710] | 0.011 | 0.613 | 0.845 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | ART | 0.233 [0.203, 0.266] | 0.000 [0.000, 0.000] | 0.012 | 0.000 | 0.000 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | GBDT+rcv-dist | 0.706 [0.666, 0.745] | 0.012 [0.005, 0.024] | 0.006 | 0.053 | 0.171 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | CaTCH-style | 0.251 [0.180, 0.339] | 0.004 [0.000, 0.014] | 0.008 | 0.013 | 0.036 | 3 |
| ng_urban_2 | power / power0.75|offset=50 | LightGBM | 0.484 [0.427, 0.541] | 0.012 [0.003, 0.038] | 0.012 | 0.033 | 0.085 | 3 |
| ng_urban_2 | replay / all | RxWitness | 0.872 [0.858, 0.886] | 0.316 [0.222, 0.382] | 0.011 | 0.421 | 0.755 | 3 |
| ng_urban_2 | replay / all | RxWitness+GBDT | 0.900 [0.889, 0.914] | 0.401 [0.319, 0.469] | 0.007 | 0.605 | 0.861 | 3 |
| ng_urban_2 | replay / all | RxW count rule | 0.800 [0.779, 0.826] | 0.256 [0.180, 0.314] | 0.011 | 0.369 | 0.726 | 3 |
| ng_urban_2 | replay / all | Neighbour vote | 0.810 [0.790, 0.835] | 0.308 [0.224, 0.397] | 0.010 | 0.440 | 0.767 | 3 |
| ng_urban_2 | replay / all | ART | 0.576 [0.536, 0.623] | 0.205 [0.167, 0.258] | 0.019 | 0.244 | 0.544 | 3 |
| ng_urban_2 | replay / all | GBDT+rcv-dist | 0.710 [0.688, 0.730] | 0.262 [0.232, 0.301] | 0.009 | 0.435 | 0.752 | 3 |
| ng_urban_2 | replay / all | CaTCH-style | 0.623 [0.596, 0.651] | 0.073 [0.041, 0.097] | 0.008 | 0.167 | 0.482 | 3 |
| ng_urban_2 | replay / all | XGBoost | 0.539 [0.516, 0.565] | 0.062 [0.050, 0.074] | 0.010 | 0.159 | 0.429 | 3 |
| ng_urban_2 | replay / all | LightGBM | 0.538 [0.514, 0.567] | 0.062 [0.050, 0.075] | 0.009 | 0.180 | 0.452 | 3 |
| ng_urban_2 | replay / all | RandomForest | 0.539 [0.509, 0.570] | 0.060 [0.049, 0.073] | 0.008 | 0.181 | 0.470 | 3 |
| ng_urban_2 | replay / all | LSTM | 0.635 [0.603, 0.658] | 0.145 [0.127, 0.162] | 0.006 | 0.425 | 0.726 | 3 |
| ng_urban_2 | replay / all | PAMPOS-style | 0.581 [0.552, 0.604] | 0.020 [0.009, 0.041] | 0.009 | 0.033 | 0.164 | 3 |
| ng_urban_2 | replay / replay=10 | RxWitness | 0.930 [0.915, 0.943] | 0.583 [0.453, 0.678] | 0.012 | 0.591 | 0.845 | 3 |
| ng_urban_2 | replay / replay=10 | RxWitness+GBDT | 0.949 [0.937, 0.961] | 0.599 [0.477, 0.689] | 0.007 | 0.700 | 0.899 | 3 |
| ng_urban_2 | replay / replay=10 | RxW count rule | 0.872 [0.842, 0.901] | 0.496 [0.378, 0.589] | 0.011 | 0.565 | 0.833 | 3 |
| ng_urban_2 | replay / replay=10 | Neighbour vote | 0.881 [0.852, 0.909] | 0.587 [0.481, 0.674] | 0.010 | 0.619 | 0.860 | 3 |
| ng_urban_2 | replay / replay=10 | ART | 0.659 [0.589, 0.718] | 0.395 [0.316, 0.477] | 0.018 | 0.361 | 0.702 | 3 |
| ng_urban_2 | replay / replay=10 | GBDT+rcv-dist | 0.789 [0.761, 0.811] | 0.426 [0.366, 0.489] | 0.010 | 0.535 | 0.824 | 3 |
| ng_urban_2 | replay / replay=10 | CaTCH-style | 0.690 [0.633, 0.732] | 0.086 [0.040, 0.150] | 0.008 | 0.245 | 0.527 | 3 |
| ng_urban_2 | replay / replay=10 | XGBoost | 0.550 [0.500, 0.614] | 0.076 [0.054, 0.104] | 0.010 | 0.198 | 0.473 | 3 |
| ng_urban_2 | replay / replay=10 | LightGBM | 0.551 [0.498, 0.621] | 0.076 [0.054, 0.104] | 0.009 | 0.215 | 0.495 | 3 |
| ng_urban_2 | replay / replay=10 | RandomForest | 0.554 [0.497, 0.625] | 0.075 [0.053, 0.100] | 0.008 | 0.219 | 0.514 | 3 |
| ng_urban_2 | replay / replay=10 | LSTM | 0.638 [0.592, 0.680] | 0.159 [0.128, 0.207] | 0.006 | 0.442 | 0.740 | 3 |
| ng_urban_2 | replay / replay=10 | PAMPOS-style | 0.574 [0.533, 0.615] | 0.025 [0.006, 0.062] | 0.010 | 0.055 | 0.188 | 3 |
| ng_urban_2 | replay / replay=2 | RxWitness | 0.809 [0.783, 0.835] | 0.089 [0.033, 0.142] | 0.012 | 0.202 | 0.460 | 3 |
| ng_urban_2 | replay / replay=2 | RxWitness+GBDT | 0.841 [0.826, 0.858] | 0.207 [0.144, 0.276] | 0.007 | 0.518 | 0.774 | 3 |
| ng_urban_2 | replay / replay=2 | RxW count rule | 0.727 [0.700, 0.750] | 0.068 [0.026, 0.104] | 0.011 | 0.146 | 0.418 | 3 |
| ng_urban_2 | replay / replay=2 | Neighbour vote | 0.737 [0.711, 0.760] | 0.080 [0.029, 0.148] | 0.010 | 0.185 | 0.444 | 3 |
| ng_urban_2 | replay / replay=2 | ART | 0.521 [0.475, 0.569] | 0.065 [0.035, 0.093] | 0.018 | 0.141 | 0.289 | 3 |
| ng_urban_2 | replay / replay=2 | GBDT+rcv-dist | 0.636 [0.606, 0.662] | 0.133 [0.112, 0.161] | 0.010 | 0.341 | 0.624 | 3 |
| ng_urban_2 | replay / replay=2 | CaTCH-style | 0.574 [0.532, 0.608] | 0.059 [0.024, 0.092] | 0.008 | 0.174 | 0.446 | 3 |
| ng_urban_2 | replay / replay=2 | XGBoost | 0.518 [0.489, 0.550] | 0.046 [0.036, 0.064] | 0.010 | 0.145 | 0.378 | 3 |
| ng_urban_2 | replay / replay=2 | LightGBM | 0.516 [0.484, 0.552] | 0.045 [0.036, 0.061] | 0.009 | 0.158 | 0.397 | 3 |
| ng_urban_2 | replay / replay=2 | RandomForest | 0.520 [0.488, 0.554] | 0.046 [0.035, 0.063] | 0.008 | 0.168 | 0.415 | 3 |
| ng_urban_2 | replay / replay=2 | LSTM | 0.615 [0.570, 0.657] | 0.121 [0.100, 0.150] | 0.006 | 0.415 | 0.708 | 3 |
| ng_urban_2 | replay / replay=2 | PAMPOS-style | 0.572 [0.521, 0.628] | 0.017 [0.004, 0.037] | 0.010 | 0.051 | 0.145 | 3 |
| ng_urban_2 | replay / replay=5 | RxWitness | 0.886 [0.859, 0.910] | 0.308 [0.190, 0.405] | 0.012 | 0.471 | 0.751 | 3 |
| ng_urban_2 | replay / replay=5 | RxWitness+GBDT | 0.916 [0.898, 0.934] | 0.423 [0.344, 0.509] | 0.007 | 0.650 | 0.867 | 3 |
| ng_urban_2 | replay / replay=5 | RxW count rule | 0.809 [0.772, 0.855] | 0.232 [0.138, 0.315] | 0.011 | 0.425 | 0.712 | 3 |
| ng_urban_2 | replay / replay=5 | Neighbour vote | 0.822 [0.787, 0.864] | 0.291 [0.186, 0.393] | 0.010 | 0.464 | 0.756 | 3 |
| ng_urban_2 | replay / replay=5 | ART | 0.558 [0.501, 0.629] | 0.179 [0.120, 0.251] | 0.018 | 0.265 | 0.535 | 3 |
| ng_urban_2 | replay / replay=5 | GBDT+rcv-dist | 0.708 [0.675, 0.736] | 0.248 [0.204, 0.298] | 0.010 | 0.469 | 0.743 | 3 |
| ng_urban_2 | replay / replay=5 | CaTCH-style | 0.612 [0.569, 0.655] | 0.075 [0.042, 0.118] | 0.008 | 0.218 | 0.497 | 3 |
| ng_urban_2 | replay / replay=5 | XGBoost | 0.537 [0.502, 0.576] | 0.065 [0.049, 0.089] | 0.010 | 0.184 | 0.440 | 3 |
| ng_urban_2 | replay / replay=5 | LightGBM | 0.538 [0.498, 0.582] | 0.066 [0.049, 0.092] | 0.009 | 0.199 | 0.461 | 3 |
| ng_urban_2 | replay / replay=5 | RandomForest | 0.535 [0.492, 0.583] | 0.061 [0.045, 0.083] | 0.008 | 0.207 | 0.467 | 3 |
| ng_urban_2 | replay / replay=5 | LSTM | 0.631 [0.574, 0.672] | 0.158 [0.134, 0.192] | 0.006 | 0.467 | 0.741 | 3 |
| ng_urban_2 | replay / replay=5 | PAMPOS-style | 0.580 [0.542, 0.620] | 0.019 [0.008, 0.039] | 0.010 | 0.053 | 0.159 | 3 |

### Table S: channel stress (log-normal shadowing re-draw of receptions)

| scenario | family/subset | method | AUROC [95% CI] | TPR@1%FPR [95% CI] | test FPR | pi3_precision | pi10_precision | seeds |
|---|---|---|---|---|---|---|---|---|
| ng_highway_2 | stress_sigma10 / offset=10 | RxWitness | 0.549 [0.451, 0.628] | 0.022 [0.000, 0.073] | 0.010 | 0.064 | 0.161 | 3 |
| ng_highway_2 | stress_sigma10 / offset=10 | RxW count rule | 0.550 [0.428, 0.638] | 0.081 [0.000, 0.208] | 0.042 | 0.054 | 0.158 | 3 |
| ng_highway_2 | stress_sigma10 / offset=10 | Neighbour vote | 0.547 [0.466, 0.630] | 0.057 [0.000, 0.215] | 0.029 | 0.068 | 0.161 | 3 |
| ng_highway_2 | stress_sigma10 / offset=10 | ART | 0.522 [0.386, 0.678] | 0.004 [0.000, 0.027] | 0.004 | 0.000 | 0.084 | 3 |
| ng_highway_2 | stress_sigma10 / offset=10 | GBDT+rcv-dist | 0.516 [0.410, 0.609] | 0.004 [0.000, 0.016] | 0.005 | 0.029 | 0.104 | 3 |
| ng_highway_2 | stress_sigma10 / offset=100 | RxWitness | 0.601 [0.454, 0.732] | 0.113 [0.013, 0.259] | 0.010 | 0.290 | 0.577 | 3 |
| ng_highway_2 | stress_sigma10 / offset=100 | RxW count rule | 0.528 [0.409, 0.670] | 0.119 [0.001, 0.369] | 0.042 | 0.090 | 0.239 | 3 |
| ng_highway_2 | stress_sigma10 / offset=100 | Neighbour vote | 0.533 [0.424, 0.628] | 0.063 [0.000, 0.194] | 0.029 | 0.070 | 0.208 | 3 |
| ng_highway_2 | stress_sigma10 / offset=100 | ART | 0.571 [0.420, 0.684] | 0.004 [0.000, 0.023] | 0.004 | 0.036 | 0.084 | 3 |
| ng_highway_2 | stress_sigma10 / offset=100 | GBDT+rcv-dist | 0.546 [0.446, 0.637] | 0.009 [0.000, 0.026] | 0.005 | 0.081 | 0.172 | 3 |
| ng_highway_2 | stress_sigma10 / offset=20 | RxWitness | 0.492 [0.414, 0.590] | 0.012 [0.000, 0.054] | 0.010 | 0.016 | 0.097 | 3 |
| ng_highway_2 | stress_sigma10 / offset=20 | RxW count rule | 0.495 [0.412, 0.590] | 0.049 [0.000, 0.178] | 0.042 | 0.025 | 0.103 | 3 |
| ng_highway_2 | stress_sigma10 / offset=20 | Neighbour vote | 0.494 [0.420, 0.563] | 0.026 [0.000, 0.116] | 0.029 | 0.029 | 0.084 | 3 |
| ng_highway_2 | stress_sigma10 / offset=20 | ART | 0.479 [0.329, 0.610] | 0.002 [0.000, 0.015] | 0.004 | 0.015 | 0.063 | 3 |
| ng_highway_2 | stress_sigma10 / offset=20 | GBDT+rcv-dist | 0.492 [0.362, 0.609] | 0.003 [0.000, 0.013] | 0.005 | 0.006 | 0.049 | 3 |
| ng_highway_2 | stress_sigma10 / offset=200 | RxWitness | 0.780 [0.687, 0.884] | 0.258 [0.133, 0.370] | 0.010 | 0.447 | 0.754 | 3 |
| ng_highway_2 | stress_sigma10 / offset=200 | RxW count rule | 0.655 [0.512, 0.773] | 0.274 [0.095, 0.465] | 0.042 | 0.148 | 0.436 | 3 |
| ng_highway_2 | stress_sigma10 / offset=200 | Neighbour vote | 0.650 [0.543, 0.761] | 0.172 [0.045, 0.353] | 0.029 | 0.136 | 0.438 | 3 |
| ng_highway_2 | stress_sigma10 / offset=200 | ART | 0.672 [0.503, 0.791] | 0.020 [0.000, 0.071] | 0.004 | 0.161 | 0.294 | 3 |
| ng_highway_2 | stress_sigma10 / offset=200 | GBDT+rcv-dist | 0.636 [0.518, 0.759] | 0.031 [0.003, 0.094] | 0.005 | 0.232 | 0.415 | 3 |
| ng_highway_2 | stress_sigma10 / offset=300 | RxWitness | 0.924 [0.848, 0.972] | 0.530 [0.217, 0.752] | 0.010 | 0.627 | 0.864 | 3 |
| ng_highway_2 | stress_sigma10 / offset=300 | RxW count rule | 0.564 [0.413, 0.732] | 0.238 [0.060, 0.491] | 0.042 | 0.143 | 0.409 | 3 |
| ng_highway_2 | stress_sigma10 / offset=300 | Neighbour vote | 0.637 [0.497, 0.780] | 0.195 [0.035, 0.498] | 0.029 | 0.114 | 0.465 | 3 |
| ng_highway_2 | stress_sigma10 / offset=300 | ART | 0.819 [0.692, 0.900] | 0.164 [0.022, 0.302] | 0.004 | 0.550 | 0.794 | 3 |
| ng_highway_2 | stress_sigma10 / offset=300 | GBDT+rcv-dist | 0.738 [0.612, 0.818] | 0.041 [0.007, 0.094] | 0.005 | 0.149 | 0.456 | 3 |
| ng_highway_2 | stress_sigma10 / offset=5 | RxWitness | 0.455 [0.367, 0.544] | 0.006 [0.000, 0.037] | 0.010 | 0.032 | 0.055 | 3 |
| ng_highway_2 | stress_sigma10 / offset=5 | RxW count rule | 0.513 [0.386, 0.661] | 0.052 [0.000, 0.139] | 0.042 | 0.034 | 0.129 | 3 |
| ng_highway_2 | stress_sigma10 / offset=5 | Neighbour vote | 0.492 [0.378, 0.619] | 0.010 [0.000, 0.038] | 0.029 | 0.012 | 0.048 | 3 |
| ng_highway_2 | stress_sigma10 / offset=5 | ART | 0.534 [0.416, 0.658] | 0.004 [0.000, 0.014] | 0.004 | 0.034 | 0.080 | 3 |
| ng_highway_2 | stress_sigma10 / offset=5 | GBDT+rcv-dist | 0.529 [0.423, 0.657] | 0.005 [0.000, 0.017] | 0.005 | 0.028 | 0.134 | 3 |
| ng_highway_2 | stress_sigma10 / offset=50 | RxWitness | 0.543 [0.442, 0.633] | 0.030 [0.002, 0.076] | 0.010 | 0.044 | 0.273 | 3 |
| ng_highway_2 | stress_sigma10 / offset=50 | RxW count rule | 0.524 [0.430, 0.631] | 0.046 [0.000, 0.106] | 0.042 | 0.037 | 0.116 | 3 |
| ng_highway_2 | stress_sigma10 / offset=50 | Neighbour vote | 0.539 [0.468, 0.625] | 0.051 [0.000, 0.169] | 0.029 | 0.042 | 0.180 | 3 |
| ng_highway_2 | stress_sigma10 / offset=50 | ART | 0.509 [0.328, 0.656] | 0.006 [0.000, 0.024] | 0.004 | 0.019 | 0.146 | 3 |
| ng_highway_2 | stress_sigma10 / offset=50 | GBDT+rcv-dist | 0.496 [0.401, 0.601] | 0.010 [0.000, 0.045] | 0.005 | 0.055 | 0.188 | 3 |
| ng_highway_2 | stress_sigma2 / offset=10 | RxWitness | 0.465 [0.345, 0.564] | 0.006 [0.000, 0.024] | 0.008 | 0.022 | 0.092 | 3 |
| ng_highway_2 | stress_sigma2 / offset=10 | RxW count rule | 0.488 [0.435, 0.567] | 0.006 [0.000, 0.027] | 0.007 | 0.020 | 0.080 | 3 |
| ng_highway_2 | stress_sigma2 / offset=10 | Neighbour vote | 0.494 [0.468, 0.536] | 0.001 [0.000, 0.008] | 0.002 | 0.029 | 0.061 | 3 |
| ng_highway_2 | stress_sigma2 / offset=10 | ART | 0.527 [0.410, 0.644] | 0.005 [0.000, 0.025] | 0.007 | 0.012 | 0.061 | 3 |
| ng_highway_2 | stress_sigma2 / offset=10 | GBDT+rcv-dist | 0.523 [0.403, 0.608] | 0.015 [0.000, 0.062] | 0.015 | 0.035 | 0.117 | 3 |
| ng_highway_2 | stress_sigma2 / offset=100 | RxWitness | 0.751 [0.641, 0.841] | 0.310 [0.170, 0.449] | 0.008 | 0.532 | 0.796 | 3 |
| ng_highway_2 | stress_sigma2 / offset=100 | RxW count rule | 0.762 [0.663, 0.844] | 0.338 [0.150, 0.553] | 0.007 | 0.557 | 0.829 | 3 |
| ng_highway_2 | stress_sigma2 / offset=100 | Neighbour vote | 0.708 [0.623, 0.791] | 0.132 [0.052, 0.254] | 0.002 | 0.556 | 0.860 | 3 |
| ng_highway_2 | stress_sigma2 / offset=100 | ART | 0.601 [0.434, 0.713] | 0.144 [0.057, 0.246] | 0.007 | 0.343 | 0.669 | 3 |
| ng_highway_2 | stress_sigma2 / offset=100 | GBDT+rcv-dist | 0.582 [0.486, 0.660] | 0.097 [0.047, 0.153] | 0.015 | 0.222 | 0.487 | 3 |
| ng_highway_2 | stress_sigma2 / offset=20 | RxWitness | 0.509 [0.365, 0.626] | 0.015 [0.000, 0.075] | 0.008 | 0.035 | 0.141 | 3 |
| ng_highway_2 | stress_sigma2 / offset=20 | RxW count rule | 0.491 [0.447, 0.543] | 0.011 [0.000, 0.046] | 0.007 | 0.026 | 0.117 | 3 |
| ng_highway_2 | stress_sigma2 / offset=20 | Neighbour vote | 0.497 [0.473, 0.529] | 0.003 [0.000, 0.018] | 0.002 | 0.000 | 0.160 | 3 |
| ng_highway_2 | stress_sigma2 / offset=20 | ART | 0.507 [0.405, 0.584] | 0.010 [0.000, 0.023] | 0.007 | 0.045 | 0.138 | 3 |
| ng_highway_2 | stress_sigma2 / offset=20 | GBDT+rcv-dist | 0.494 [0.372, 0.603] | 0.009 [0.002, 0.022] | 0.015 | 0.011 | 0.090 | 3 |
| ng_highway_2 | stress_sigma2 / offset=200 | RxWitness | 0.910 [0.826, 0.965] | 0.751 [0.569, 0.885] | 0.008 | 0.729 | 0.900 | 3 |
| ng_highway_2 | stress_sigma2 / offset=200 | RxW count rule | 0.902 [0.821, 0.961] | 0.711 [0.584, 0.828] | 0.007 | 0.740 | 0.901 | 3 |
| ng_highway_2 | stress_sigma2 / offset=200 | Neighbour vote | 0.861 [0.785, 0.929] | 0.510 [0.390, 0.662] | 0.002 | 0.875 | 0.956 | 3 |
| ng_highway_2 | stress_sigma2 / offset=200 | ART | 0.765 [0.653, 0.855] | 0.402 [0.255, 0.524] | 0.007 | 0.622 | 0.846 | 3 |
| ng_highway_2 | stress_sigma2 / offset=200 | GBDT+rcv-dist | 0.714 [0.614, 0.802] | 0.301 [0.200, 0.397] | 0.015 | 0.463 | 0.700 | 3 |
| ng_highway_2 | stress_sigma2 / offset=300 | RxWitness | 0.981 [0.942, 0.997] | 0.945 [0.862, 0.988] | 0.008 | 0.769 | 0.923 | 3 |
| ng_highway_2 | stress_sigma2 / offset=300 | RxW count rule | 0.979 [0.949, 0.998] | 0.937 [0.826, 0.989] | 0.007 | 0.795 | 0.929 | 3 |
| ng_highway_2 | stress_sigma2 / offset=300 | Neighbour vote | 0.962 [0.928, 0.989] | 0.838 [0.687, 0.922] | 0.002 | 0.913 | 0.973 | 3 |
| ng_highway_2 | stress_sigma2 / offset=300 | ART | 0.875 [0.769, 0.943] | 0.723 [0.500, 0.856] | 0.007 | 0.733 | 0.909 | 3 |
| ng_highway_2 | stress_sigma2 / offset=300 | GBDT+rcv-dist | 0.862 [0.744, 0.924] | 0.636 [0.418, 0.749] | 0.015 | 0.612 | 0.820 | 3 |
| ng_highway_2 | stress_sigma2 / offset=5 | RxWitness | 0.435 [0.348, 0.520] | 0.007 [0.000, 0.044] | 0.008 | 0.021 | 0.103 | 3 |
| ng_highway_2 | stress_sigma2 / offset=5 | RxW count rule | 0.496 [0.438, 0.558] | 0.005 [0.000, 0.018] | 0.007 | 0.033 | 0.082 | 3 |
| ng_highway_2 | stress_sigma2 / offset=5 | Neighbour vote | 0.496 [0.465, 0.532] | 0.001 [0.000, 0.014] | 0.002 | 0.053 | 0.103 | 3 |
| ng_highway_2 | stress_sigma2 / offset=5 | ART | 0.566 [0.480, 0.654] | 0.010 [0.000, 0.034] | 0.007 | 0.036 | 0.117 | 3 |
| ng_highway_2 | stress_sigma2 / offset=5 | GBDT+rcv-dist | 0.528 [0.431, 0.650] | 0.013 [0.000, 0.036] | 0.015 | 0.041 | 0.130 | 3 |
| ng_highway_2 | stress_sigma2 / offset=50 | RxWitness | 0.582 [0.412, 0.695] | 0.064 [0.005, 0.162] | 0.008 | 0.260 | 0.449 | 3 |
| ng_highway_2 | stress_sigma2 / offset=50 | RxW count rule | 0.587 [0.499, 0.678] | 0.054 [0.000, 0.135] | 0.007 | 0.183 | 0.418 | 3 |
| ng_highway_2 | stress_sigma2 / offset=50 | Neighbour vote | 0.559 [0.506, 0.615] | 0.014 [0.000, 0.054] | 0.002 | 0.210 | 0.425 | 3 |
| ng_highway_2 | stress_sigma2 / offset=50 | ART | 0.490 [0.417, 0.576] | 0.037 [0.004, 0.089] | 0.007 | 0.178 | 0.340 | 3 |
| ng_highway_2 | stress_sigma2 / offset=50 | GBDT+rcv-dist | 0.505 [0.404, 0.611] | 0.029 [0.006, 0.064] | 0.015 | 0.075 | 0.242 | 3 |
| ng_highway_2 | stress_sigma6 / offset=10 | RxWitness | 0.500 [0.400, 0.617] | 0.006 [0.000, 0.016] | 0.004 | 0.106 | 0.249 | 3 |
| ng_highway_2 | stress_sigma6 / offset=10 | RxW count rule | 0.542 [0.451, 0.633] | 0.023 [0.000, 0.074] | 0.012 | 0.063 | 0.193 | 3 |
| ng_highway_2 | stress_sigma6 / offset=10 | Neighbour vote | 0.542 [0.454, 0.624] | 0.009 [0.000, 0.043] | 0.010 | 0.028 | 0.094 | 3 |
| ng_highway_2 | stress_sigma6 / offset=10 | ART | 0.518 [0.411, 0.660] | 0.007 [0.000, 0.024] | 0.005 | 0.047 | 0.187 | 3 |
| ng_highway_2 | stress_sigma6 / offset=10 | GBDT+rcv-dist | 0.517 [0.405, 0.616] | 0.004 [0.000, 0.012] | 0.006 | 0.020 | 0.095 | 3 |
| ng_highway_2 | stress_sigma6 / offset=100 | RxWitness | 0.645 [0.555, 0.740] | 0.064 [0.005, 0.192] | 0.004 | 0.433 | 0.672 | 3 |
| ng_highway_2 | stress_sigma6 / offset=100 | RxW count rule | 0.568 [0.470, 0.682] | 0.092 [0.014, 0.199] | 0.012 | 0.188 | 0.483 | 3 |
| ng_highway_2 | stress_sigma6 / offset=100 | Neighbour vote | 0.579 [0.495, 0.671] | 0.046 [0.002, 0.136] | 0.010 | 0.099 | 0.314 | 3 |
| ng_highway_2 | stress_sigma6 / offset=100 | ART | 0.584 [0.425, 0.684] | 0.021 [0.001, 0.056] | 0.005 | 0.136 | 0.363 | 3 |
| ng_highway_2 | stress_sigma6 / offset=100 | GBDT+rcv-dist | 0.542 [0.454, 0.645] | 0.020 [0.001, 0.055] | 0.006 | 0.100 | 0.232 | 3 |
| ng_highway_2 | stress_sigma6 / offset=20 | RxWitness | 0.493 [0.408, 0.586] | 0.005 [0.000, 0.021] | 0.004 | 0.062 | 0.182 | 3 |
| ng_highway_2 | stress_sigma6 / offset=20 | RxW count rule | 0.482 [0.389, 0.576] | 0.014 [0.000, 0.074] | 0.012 | 0.038 | 0.095 | 3 |
| ng_highway_2 | stress_sigma6 / offset=20 | Neighbour vote | 0.483 [0.394, 0.560] | 0.010 [0.000, 0.040] | 0.010 | 0.006 | 0.083 | 3 |
| ng_highway_2 | stress_sigma6 / offset=20 | ART | 0.498 [0.355, 0.620] | 0.007 [0.000, 0.021] | 0.005 | 0.042 | 0.122 | 3 |
| ng_highway_2 | stress_sigma6 / offset=20 | GBDT+rcv-dist | 0.487 [0.369, 0.606] | 0.003 [0.000, 0.014] | 0.006 | 0.010 | 0.037 | 3 |
| ng_highway_2 | stress_sigma6 / offset=200 | RxWitness | 0.866 [0.783, 0.939] | 0.379 [0.182, 0.559] | 0.004 | 0.792 | 0.936 | 3 |
| ng_highway_2 | stress_sigma6 / offset=200 | RxW count rule | 0.716 [0.583, 0.803] | 0.282 [0.155, 0.462] | 0.012 | 0.430 | 0.722 | 3 |
| ng_highway_2 | stress_sigma6 / offset=200 | Neighbour vote | 0.772 [0.701, 0.843] | 0.220 [0.064, 0.378] | 0.010 | 0.392 | 0.675 | 3 |
| ng_highway_2 | stress_sigma6 / offset=200 | ART | 0.717 [0.578, 0.823] | 0.125 [0.030, 0.241] | 0.005 | 0.441 | 0.727 | 3 |
| ng_highway_2 | stress_sigma6 / offset=200 | GBDT+rcv-dist | 0.643 [0.534, 0.763] | 0.054 [0.012, 0.113] | 0.006 | 0.286 | 0.483 | 3 |
| ng_highway_2 | stress_sigma6 / offset=300 | RxWitness | 0.958 [0.888, 0.990] | 0.704 [0.422, 0.908] | 0.004 | 0.875 | 0.961 | 3 |
| ng_highway_2 | stress_sigma6 / offset=300 | RxW count rule | 0.668 [0.531, 0.813] | 0.279 [0.112, 0.472] | 0.012 | 0.443 | 0.721 | 3 |
| ng_highway_2 | stress_sigma6 / offset=300 | Neighbour vote | 0.820 [0.722, 0.928] | 0.382 [0.210, 0.601] | 0.010 | 0.538 | 0.796 | 3 |
| ng_highway_2 | stress_sigma6 / offset=300 | ART | 0.856 [0.725, 0.922] | 0.392 [0.178, 0.557] | 0.005 | 0.721 | 0.891 | 3 |
| ng_highway_2 | stress_sigma6 / offset=300 | GBDT+rcv-dist | 0.768 [0.626, 0.849] | 0.135 [0.022, 0.249] | 0.006 | 0.391 | 0.689 | 3 |
| ng_highway_2 | stress_sigma6 / offset=5 | RxWitness | 0.441 [0.370, 0.516] | 0.006 [0.000, 0.041] | 0.004 | 0.066 | 0.133 | 3 |
| ng_highway_2 | stress_sigma6 / offset=5 | RxW count rule | 0.538 [0.428, 0.670] | 0.016 [0.000, 0.078] | 0.012 | 0.004 | 0.159 | 3 |
| ng_highway_2 | stress_sigma6 / offset=5 | Neighbour vote | 0.519 [0.426, 0.625] | 0.002 [0.000, 0.011] | 0.010 | 0.006 | 0.029 | 3 |
| ng_highway_2 | stress_sigma6 / offset=5 | ART | 0.540 [0.441, 0.638] | 0.009 [0.000, 0.045] | 0.005 | 0.049 | 0.177 | 3 |
| ng_highway_2 | stress_sigma6 / offset=5 | GBDT+rcv-dist | 0.538 [0.430, 0.675] | 0.004 [0.000, 0.012] | 0.006 | 0.015 | 0.096 | 3 |
| ng_highway_2 | stress_sigma6 / offset=50 | RxWitness | 0.553 [0.411, 0.664] | 0.006 [0.000, 0.029] | 0.004 | 0.023 | 0.245 | 3 |
| ng_highway_2 | stress_sigma6 / offset=50 | RxW count rule | 0.541 [0.432, 0.634] | 0.034 [0.001, 0.100] | 0.012 | 0.057 | 0.265 | 3 |
| ng_highway_2 | stress_sigma6 / offset=50 | Neighbour vote | 0.540 [0.457, 0.613] | 0.016 [0.000, 0.050] | 0.010 | 0.053 | 0.144 | 3 |
| ng_highway_2 | stress_sigma6 / offset=50 | ART | 0.499 [0.356, 0.611] | 0.005 [0.000, 0.023] | 0.005 | 0.033 | 0.097 | 3 |
| ng_highway_2 | stress_sigma6 / offset=50 | GBDT+rcv-dist | 0.500 [0.400, 0.608] | 0.010 [0.000, 0.060] | 0.006 | 0.026 | 0.129 | 3 |
| ng_urban_2 | stress_sigma10 / offset=10 | RxWitness | 0.518 [0.436, 0.598] | 0.011 [0.001, 0.032] | 0.007 | 0.042 | 0.157 | 3 |
| ng_urban_2 | stress_sigma10 / offset=10 | RxW count rule | 0.493 [0.458, 0.543] | 0.011 [0.001, 0.029] | 0.012 | 0.028 | 0.092 | 3 |
| ng_urban_2 | stress_sigma10 / offset=10 | Neighbour vote | 0.492 [0.467, 0.529] | 0.003 [0.000, 0.014] | 0.005 | 0.003 | 0.066 | 3 |
| ng_urban_2 | stress_sigma10 / offset=10 | ART | 0.530 [0.439, 0.641] | 0.011 [0.003, 0.023] | 0.009 | 0.032 | 0.114 | 3 |
| ng_urban_2 | stress_sigma10 / offset=10 | GBDT+rcv-dist | 0.517 [0.429, 0.599] | 0.015 [0.004, 0.054] | 0.011 | 0.063 | 0.139 | 3 |
| ng_urban_2 | stress_sigma10 / offset=100 | RxWitness | 0.624 [0.554, 0.683] | 0.099 [0.044, 0.163] | 0.007 | 0.352 | 0.626 | 3 |
| ng_urban_2 | stress_sigma10 / offset=100 | RxW count rule | 0.664 [0.609, 0.719] | 0.182 [0.075, 0.282] | 0.012 | 0.365 | 0.667 | 3 |
| ng_urban_2 | stress_sigma10 / offset=100 | Neighbour vote | 0.667 [0.615, 0.720] | 0.100 [0.055, 0.151] | 0.005 | 0.462 | 0.699 | 3 |
| ng_urban_2 | stress_sigma10 / offset=100 | ART | 0.576 [0.525, 0.630] | 0.017 [0.005, 0.041] | 0.009 | 0.053 | 0.171 | 3 |
| ng_urban_2 | stress_sigma10 / offset=100 | GBDT+rcv-dist | 0.599 [0.525, 0.664] | 0.041 [0.030, 0.055] | 0.011 | 0.119 | 0.324 | 3 |
| ng_urban_2 | stress_sigma10 / offset=20 | RxWitness | 0.502 [0.410, 0.577] | 0.011 [0.000, 0.024] | 0.007 | 0.070 | 0.180 | 3 |
| ng_urban_2 | stress_sigma10 / offset=20 | RxW count rule | 0.512 [0.463, 0.570] | 0.020 [0.003, 0.046] | 0.012 | 0.043 | 0.154 | 3 |
| ng_urban_2 | stress_sigma10 / offset=20 | Neighbour vote | 0.518 [0.485, 0.558] | 0.009 [0.001, 0.020] | 0.005 | 0.059 | 0.201 | 3 |
| ng_urban_2 | stress_sigma10 / offset=20 | ART | 0.503 [0.411, 0.572] | 0.010 [0.004, 0.022] | 0.009 | 0.046 | 0.113 | 3 |
| ng_urban_2 | stress_sigma10 / offset=20 | GBDT+rcv-dist | 0.510 [0.453, 0.567] | 0.013 [0.005, 0.023] | 0.011 | 0.036 | 0.128 | 3 |
| ng_urban_2 | stress_sigma10 / offset=200 | RxWitness | 0.764 [0.699, 0.814] | 0.321 [0.242, 0.401] | 0.007 | 0.615 | 0.844 | 3 |
| ng_urban_2 | stress_sigma10 / offset=200 | RxW count rule | 0.746 [0.682, 0.793] | 0.355 [0.239, 0.463] | 0.012 | 0.524 | 0.794 | 3 |
| ng_urban_2 | stress_sigma10 / offset=200 | Neighbour vote | 0.734 [0.684, 0.771] | 0.239 [0.183, 0.306] | 0.005 | 0.633 | 0.846 | 3 |
| ng_urban_2 | stress_sigma10 / offset=200 | ART | 0.707 [0.651, 0.754] | 0.037 [0.014, 0.073] | 0.009 | 0.117 | 0.306 | 3 |
| ng_urban_2 | stress_sigma10 / offset=200 | GBDT+rcv-dist | 0.656 [0.599, 0.710] | 0.090 [0.064, 0.147] | 0.011 | 0.237 | 0.504 | 3 |
| ng_urban_2 | stress_sigma10 / offset=300 | RxWitness | 0.883 [0.819, 0.925] | 0.551 [0.464, 0.632] | 0.007 | 0.724 | 0.906 | 3 |
| ng_urban_2 | stress_sigma10 / offset=300 | RxW count rule | 0.750 [0.705, 0.792] | 0.386 [0.254, 0.493] | 0.012 | 0.515 | 0.813 | 3 |
| ng_urban_2 | stress_sigma10 / offset=300 | Neighbour vote | 0.752 [0.711, 0.790] | 0.313 [0.221, 0.392] | 0.005 | 0.694 | 0.879 | 3 |
| ng_urban_2 | stress_sigma10 / offset=300 | ART | 0.840 [0.794, 0.876] | 0.125 [0.060, 0.212] | 0.009 | 0.310 | 0.604 | 3 |
| ng_urban_2 | stress_sigma10 / offset=300 | GBDT+rcv-dist | 0.722 [0.653, 0.774] | 0.144 [0.111, 0.178] | 0.011 | 0.310 | 0.628 | 3 |
| ng_urban_2 | stress_sigma10 / offset=5 | RxWitness | 0.497 [0.425, 0.566] | 0.005 [0.000, 0.017] | 0.007 | 0.022 | 0.082 | 3 |
| ng_urban_2 | stress_sigma10 / offset=5 | RxW count rule | 0.498 [0.469, 0.532] | 0.011 [0.002, 0.025] | 0.012 | 0.012 | 0.098 | 3 |
| ng_urban_2 | stress_sigma10 / offset=5 | Neighbour vote | 0.496 [0.480, 0.518] | 0.005 [0.000, 0.024] | 0.005 | 0.021 | 0.121 | 3 |
| ng_urban_2 | stress_sigma10 / offset=5 | ART | 0.476 [0.400, 0.555] | 0.007 [0.002, 0.018] | 0.009 | 0.024 | 0.078 | 3 |
| ng_urban_2 | stress_sigma10 / offset=5 | GBDT+rcv-dist | 0.486 [0.422, 0.547] | 0.011 [0.004, 0.030] | 0.011 | 0.022 | 0.111 | 3 |
| ng_urban_2 | stress_sigma10 / offset=50 | RxWitness | 0.527 [0.457, 0.596] | 0.022 [0.006, 0.053] | 0.007 | 0.081 | 0.278 | 3 |
| ng_urban_2 | stress_sigma10 / offset=50 | RxW count rule | 0.565 [0.512, 0.622] | 0.052 [0.019, 0.113] | 0.012 | 0.139 | 0.342 | 3 |
| ng_urban_2 | stress_sigma10 / offset=50 | Neighbour vote | 0.572 [0.525, 0.622] | 0.024 [0.007, 0.053] | 0.005 | 0.116 | 0.389 | 3 |
| ng_urban_2 | stress_sigma10 / offset=50 | ART | 0.508 [0.407, 0.608] | 0.010 [0.003, 0.019] | 0.009 | 0.036 | 0.108 | 3 |
| ng_urban_2 | stress_sigma10 / offset=50 | GBDT+rcv-dist | 0.532 [0.462, 0.599] | 0.023 [0.012, 0.038] | 0.011 | 0.067 | 0.205 | 3 |
| ng_urban_2 | stress_sigma2 / offset=10 | RxWitness | 0.495 [0.459, 0.526] | 0.013 [0.003, 0.025] | 0.010 | 0.039 | 0.116 | 3 |
| ng_urban_2 | stress_sigma2 / offset=10 | RxW count rule | 0.500 [0.459, 0.542] | 0.007 [0.001, 0.025] | 0.006 | 0.028 | 0.119 | 3 |
| ng_urban_2 | stress_sigma2 / offset=10 | Neighbour vote | 0.499 [0.459, 0.537] | 0.010 [0.002, 0.020] | 0.008 | 0.038 | 0.120 | 3 |
| ng_urban_2 | stress_sigma2 / offset=10 | ART | 0.506 [0.454, 0.566] | 0.013 [0.006, 0.022] | 0.013 | 0.032 | 0.102 | 3 |
| ng_urban_2 | stress_sigma2 / offset=10 | GBDT+rcv-dist | 0.513 [0.422, 0.600] | 0.016 [0.006, 0.049] | 0.012 | 0.058 | 0.133 | 3 |
| ng_urban_2 | stress_sigma2 / offset=100 | RxWitness | 0.864 [0.810, 0.900] | 0.640 [0.558, 0.715] | 0.010 | 0.678 | 0.886 | 3 |
| ng_urban_2 | stress_sigma2 / offset=100 | RxW count rule | 0.815 [0.750, 0.859] | 0.413 [0.325, 0.502] | 0.006 | 0.700 | 0.894 | 3 |
| ng_urban_2 | stress_sigma2 / offset=100 | Neighbour vote | 0.813 [0.749, 0.853] | 0.371 [0.305, 0.441] | 0.008 | 0.600 | 0.859 | 3 |
| ng_urban_2 | stress_sigma2 / offset=100 | ART | 0.574 [0.523, 0.624] | 0.126 [0.090, 0.171] | 0.013 | 0.243 | 0.531 | 3 |
| ng_urban_2 | stress_sigma2 / offset=100 | GBDT+rcv-dist | 0.635 [0.563, 0.684] | 0.095 [0.063, 0.132] | 0.012 | 0.208 | 0.492 | 3 |
| ng_urban_2 | stress_sigma2 / offset=20 | RxWitness | 0.552 [0.512, 0.587] | 0.041 [0.014, 0.076] | 0.010 | 0.084 | 0.301 | 3 |
| ng_urban_2 | stress_sigma2 / offset=20 | RxW count rule | 0.536 [0.491, 0.580] | 0.019 [0.004, 0.035] | 0.006 | 0.060 | 0.264 | 3 |
| ng_urban_2 | stress_sigma2 / offset=20 | Neighbour vote | 0.535 [0.498, 0.572] | 0.021 [0.005, 0.053] | 0.008 | 0.058 | 0.217 | 3 |
| ng_urban_2 | stress_sigma2 / offset=20 | ART | 0.507 [0.438, 0.566] | 0.015 [0.008, 0.023] | 0.013 | 0.029 | 0.116 | 3 |
| ng_urban_2 | stress_sigma2 / offset=20 | GBDT+rcv-dist | 0.506 [0.453, 0.556] | 0.014 [0.006, 0.026] | 0.012 | 0.030 | 0.117 | 3 |
| ng_urban_2 | stress_sigma2 / offset=200 | RxWitness | 0.925 [0.890, 0.956] | 0.852 [0.794, 0.907] | 0.010 | 0.744 | 0.910 | 3 |
| ng_urban_2 | stress_sigma2 / offset=200 | RxW count rule | 0.912 [0.870, 0.946] | 0.755 [0.674, 0.834] | 0.006 | 0.820 | 0.938 | 3 |
| ng_urban_2 | stress_sigma2 / offset=200 | Neighbour vote | 0.910 [0.865, 0.944] | 0.755 [0.689, 0.826] | 0.008 | 0.768 | 0.924 | 3 |
| ng_urban_2 | stress_sigma2 / offset=200 | ART | 0.753 [0.688, 0.805] | 0.418 [0.340, 0.492] | 0.013 | 0.533 | 0.787 | 3 |
| ng_urban_2 | stress_sigma2 / offset=200 | GBDT+rcv-dist | 0.771 [0.728, 0.812] | 0.387 [0.320, 0.474] | 0.012 | 0.537 | 0.794 | 3 |
| ng_urban_2 | stress_sigma2 / offset=300 | RxWitness | 0.978 [0.934, 0.995] | 0.955 [0.889, 0.986] | 0.010 | 0.755 | 0.921 | 3 |
| ng_urban_2 | stress_sigma2 / offset=300 | RxW count rule | 0.962 [0.921, 0.984] | 0.883 [0.794, 0.935] | 0.006 | 0.832 | 0.948 | 3 |
| ng_urban_2 | stress_sigma2 / offset=300 | Neighbour vote | 0.964 [0.927, 0.985] | 0.895 [0.821, 0.943] | 0.008 | 0.786 | 0.937 | 3 |
| ng_urban_2 | stress_sigma2 / offset=300 | ART | 0.861 [0.784, 0.914] | 0.661 [0.551, 0.746] | 0.013 | 0.617 | 0.857 | 3 |
| ng_urban_2 | stress_sigma2 / offset=300 | GBDT+rcv-dist | 0.889 [0.846, 0.927] | 0.666 [0.565, 0.761] | 0.012 | 0.639 | 0.872 | 3 |
| ng_urban_2 | stress_sigma2 / offset=5 | RxWitness | 0.502 [0.461, 0.532] | 0.008 [0.001, 0.019] | 0.010 | 0.032 | 0.082 | 3 |
| ng_urban_2 | stress_sigma2 / offset=5 | RxW count rule | 0.492 [0.453, 0.537] | 0.004 [0.001, 0.016] | 0.006 | 0.026 | 0.078 | 3 |
| ng_urban_2 | stress_sigma2 / offset=5 | Neighbour vote | 0.490 [0.449, 0.540] | 0.007 [0.001, 0.017] | 0.008 | 0.022 | 0.085 | 3 |
| ng_urban_2 | stress_sigma2 / offset=5 | ART | 0.491 [0.445, 0.535] | 0.013 [0.006, 0.019] | 0.013 | 0.028 | 0.104 | 3 |
| ng_urban_2 | stress_sigma2 / offset=5 | GBDT+rcv-dist | 0.487 [0.422, 0.546] | 0.013 [0.004, 0.022] | 0.012 | 0.029 | 0.108 | 3 |
| ng_urban_2 | stress_sigma2 / offset=50 | RxWitness | 0.693 [0.654, 0.743] | 0.194 [0.143, 0.244] | 0.010 | 0.376 | 0.674 | 3 |
| ng_urban_2 | stress_sigma2 / offset=50 | RxW count rule | 0.621 [0.567, 0.683] | 0.075 [0.042, 0.131] | 0.006 | 0.297 | 0.583 | 3 |
| ng_urban_2 | stress_sigma2 / offset=50 | Neighbour vote | 0.623 [0.561, 0.690] | 0.056 [0.020, 0.100] | 0.008 | 0.167 | 0.428 | 3 |
| ng_urban_2 | stress_sigma2 / offset=50 | ART | 0.508 [0.456, 0.564] | 0.031 [0.021, 0.054] | 0.013 | 0.074 | 0.215 | 3 |
| ng_urban_2 | stress_sigma2 / offset=50 | GBDT+rcv-dist | 0.543 [0.482, 0.604] | 0.022 [0.012, 0.033] | 0.012 | 0.060 | 0.169 | 3 |
| ng_urban_2 | stress_sigma6 / offset=10 | RxWitness | 0.510 [0.455, 0.569] | 0.013 [0.004, 0.028] | 0.009 | 0.039 | 0.144 | 3 |
| ng_urban_2 | stress_sigma6 / offset=10 | RxW count rule | 0.501 [0.478, 0.523] | 0.005 [0.001, 0.013] | 0.005 | 0.022 | 0.126 | 3 |
| ng_urban_2 | stress_sigma6 / offset=10 | Neighbour vote | 0.501 [0.477, 0.524] | 0.004 [0.000, 0.012] | 0.003 | 0.044 | 0.118 | 3 |
| ng_urban_2 | stress_sigma6 / offset=10 | ART | 0.520 [0.457, 0.596] | 0.013 [0.006, 0.021] | 0.009 | 0.043 | 0.144 | 3 |
| ng_urban_2 | stress_sigma6 / offset=10 | GBDT+rcv-dist | 0.519 [0.431, 0.596] | 0.016 [0.006, 0.045] | 0.013 | 0.054 | 0.124 | 3 |
| ng_urban_2 | stress_sigma6 / offset=100 | RxWitness | 0.705 [0.636, 0.756] | 0.154 [0.088, 0.214] | 0.009 | 0.391 | 0.677 | 3 |
| ng_urban_2 | stress_sigma6 / offset=100 | RxW count rule | 0.605 [0.558, 0.661] | 0.057 [0.015, 0.109] | 0.005 | 0.289 | 0.578 | 3 |
| ng_urban_2 | stress_sigma6 / offset=100 | Neighbour vote | 0.604 [0.556, 0.660] | 0.017 [0.004, 0.033] | 0.003 | 0.123 | 0.371 | 3 |
| ng_urban_2 | stress_sigma6 / offset=100 | ART | 0.575 [0.539, 0.609] | 0.016 [0.008, 0.025] | 0.009 | 0.054 | 0.173 | 3 |
| ng_urban_2 | stress_sigma6 / offset=100 | GBDT+rcv-dist | 0.588 [0.508, 0.660] | 0.025 [0.009, 0.042] | 0.013 | 0.058 | 0.188 | 3 |
| ng_urban_2 | stress_sigma6 / offset=20 | RxWitness | 0.517 [0.459, 0.570] | 0.010 [0.003, 0.018] | 0.009 | 0.043 | 0.111 | 3 |
| ng_urban_2 | stress_sigma6 / offset=20 | RxW count rule | 0.490 [0.466, 0.514] | 0.003 [0.000, 0.012] | 0.005 | 0.009 | 0.097 | 3 |
| ng_urban_2 | stress_sigma6 / offset=20 | Neighbour vote | 0.490 [0.465, 0.514] | 0.003 [0.000, 0.012] | 0.003 | 0.014 | 0.085 | 3 |
| ng_urban_2 | stress_sigma6 / offset=20 | ART | 0.511 [0.450, 0.557] | 0.010 [0.004, 0.016] | 0.009 | 0.030 | 0.110 | 3 |
| ng_urban_2 | stress_sigma6 / offset=20 | GBDT+rcv-dist | 0.507 [0.454, 0.564] | 0.012 [0.005, 0.024] | 0.013 | 0.025 | 0.100 | 3 |
| ng_urban_2 | stress_sigma6 / offset=200 | RxWitness | 0.849 [0.800, 0.896] | 0.548 [0.462, 0.630] | 0.009 | 0.683 | 0.881 | 3 |
| ng_urban_2 | stress_sigma6 / offset=200 | RxW count rule | 0.722 [0.655, 0.771] | 0.258 [0.149, 0.371] | 0.005 | 0.657 | 0.860 | 3 |
| ng_urban_2 | stress_sigma6 / offset=200 | Neighbour vote | 0.721 [0.657, 0.770] | 0.136 [0.098, 0.178] | 0.003 | 0.585 | 0.822 | 3 |
| ng_urban_2 | stress_sigma6 / offset=200 | ART | 0.712 [0.669, 0.753] | 0.038 [0.022, 0.057] | 0.009 | 0.116 | 0.335 | 3 |
| ng_urban_2 | stress_sigma6 / offset=200 | GBDT+rcv-dist | 0.659 [0.600, 0.719] | 0.054 [0.023, 0.116] | 0.013 | 0.128 | 0.325 | 3 |
| ng_urban_2 | stress_sigma6 / offset=300 | RxWitness | 0.944 [0.883, 0.976] | 0.794 [0.693, 0.862] | 0.009 | 0.742 | 0.917 | 3 |
| ng_urban_2 | stress_sigma6 / offset=300 | RxW count rule | 0.755 [0.697, 0.807] | 0.364 [0.240, 0.493] | 0.005 | 0.706 | 0.899 | 3 |
| ng_urban_2 | stress_sigma6 / offset=300 | Neighbour vote | 0.755 [0.699, 0.807] | 0.263 [0.191, 0.344] | 0.003 | 0.724 | 0.899 | 3 |
| ng_urban_2 | stress_sigma6 / offset=300 | ART | 0.834 [0.778, 0.867] | 0.128 [0.071, 0.197] | 0.009 | 0.323 | 0.631 | 3 |
| ng_urban_2 | stress_sigma6 / offset=300 | GBDT+rcv-dist | 0.760 [0.682, 0.824] | 0.118 [0.077, 0.179] | 0.013 | 0.234 | 0.529 | 3 |
| ng_urban_2 | stress_sigma6 / offset=5 | RxWitness | 0.502 [0.456, 0.553] | 0.008 [0.002, 0.017] | 0.009 | 0.029 | 0.088 | 3 |
| ng_urban_2 | stress_sigma6 / offset=5 | RxW count rule | 0.491 [0.469, 0.515] | 0.004 [0.000, 0.012] | 0.005 | 0.025 | 0.068 | 3 |
| ng_urban_2 | stress_sigma6 / offset=5 | Neighbour vote | 0.491 [0.468, 0.512] | 0.002 [0.000, 0.008] | 0.003 | 0.005 | 0.073 | 3 |
| ng_urban_2 | stress_sigma6 / offset=5 | ART | 0.480 [0.428, 0.528] | 0.009 [0.004, 0.017] | 0.009 | 0.033 | 0.106 | 3 |
| ng_urban_2 | stress_sigma6 / offset=5 | GBDT+rcv-dist | 0.486 [0.421, 0.545] | 0.015 [0.005, 0.042] | 0.013 | 0.029 | 0.114 | 3 |
| ng_urban_2 | stress_sigma6 / offset=50 | RxWitness | 0.543 [0.493, 0.590] | 0.023 [0.010, 0.040] | 0.009 | 0.068 | 0.223 | 3 |
| ng_urban_2 | stress_sigma6 / offset=50 | RxW count rule | 0.516 [0.479, 0.551] | 0.009 [0.000, 0.022] | 0.005 | 0.052 | 0.169 | 3 |
| ng_urban_2 | stress_sigma6 / offset=50 | Neighbour vote | 0.517 [0.478, 0.551] | 0.006 [0.000, 0.014] | 0.003 | 0.031 | 0.166 | 3 |
| ng_urban_2 | stress_sigma6 / offset=50 | ART | 0.511 [0.446, 0.583] | 0.009 [0.003, 0.017] | 0.009 | 0.036 | 0.105 | 3 |
| ng_urban_2 | stress_sigma6 / offset=50 | GBDT+rcv-dist | 0.526 [0.461, 0.583] | 0.015 [0.005, 0.035] | 0.013 | 0.044 | 0.124 | 3 |

### Table A: inflation, random message split with count/ID features vs leakage-free (AUROC)

| scenario | attack | model | random split, leaky features | leakage-free (vehicle-disjoint, no count/ID) | delta |
|---|---|---|---|---|---|
| ng_highway_2 | constantPositionOffset | lgbm | 1.000 | 0.478 | +0.522 |
| ng_highway_2 | constantPositionOffset | xgb | 0.999 | 0.473 | +0.526 |
| ng_highway_2 | constantSpeedOffset | lgbm | 1.000 | 0.999 | +0.001 |
| ng_highway_2 | constantSpeedOffset | xgb | 1.000 | 0.999 | +0.000 |
| ng_highway_2 | positionMirroring | lgbm | 1.000 | 0.762 | +0.237 |
| ng_highway_2 | positionMirroring | xgb | 0.999 | 0.753 | +0.245 |
| ng_highway_2 | randomPositionOffset | lgbm | 1.000 | 0.999 | +0.000 |
| ng_highway_2 | randomPositionOffset | xgb | 1.000 | 0.999 | +0.000 |
| ng_highway_2 | suddenStop | lgbm | 0.997 | 0.968 | +0.029 |
| ng_highway_2 | suddenStop | xgb | 0.997 | 0.971 | +0.026 |
| ng_urban_2 | constantPositionOffset | lgbm | 1.000 | 0.500 | +0.500 |
| ng_urban_2 | constantPositionOffset | xgb | 1.000 | 0.499 | +0.501 |
| ng_urban_2 | constantSpeedOffset | lgbm | 1.000 | 1.000 | +0.000 |
| ng_urban_2 | constantSpeedOffset | xgb | 1.000 | 1.000 | +0.000 |
| ng_urban_2 | positionMirroring | lgbm | 0.999 | 0.797 | +0.202 |
| ng_urban_2 | positionMirroring | xgb | 1.000 | 0.801 | +0.199 |
| ng_urban_2 | randomPositionOffset | lgbm | 1.000 | 1.000 | -0.000 |
| ng_urban_2 | randomPositionOffset | xgb | 1.000 | 1.000 | -0.000 |
| ng_urban_2 | suddenStop | lgbm | 0.999 | 0.992 | +0.006 |
| ng_urban_2 | suddenStop | xgb | 0.997 | 0.993 | +0.004 |

### DeLong tests, RxWitness vs each method (per seed; max p over seeds shown)

| scenario | family/subset | comparison | AUROC RxW | AUROC other | max p over seeds |
|---|---|---|---|---|---|
| ext | dataset:ConstPosOffset_1416 / all | vs art | 0.595 | 0.730 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs catch | 0.595 | 0.602 | 0.078 |
| ext | dataset:ConstPosOffset_1416 / all | vs count | 0.595 | 0.597 | 0.56 |
| ext | dataset:ConstPosOffset_1416 / all | vs fused | 0.595 | 0.907 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs gbdt_rcv | 0.595 | 0.896 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs lgbm | 0.595 | 0.501 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs lstm | 0.595 | 0.498 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs pampos | 0.595 | 0.491 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs rf | 0.595 | 0.510 | 0 |
| ext | dataset:ConstPosOffset_1416 / all | vs vote | 0.595 | 0.600 | 0.17 |
| ext | dataset:ConstPosOffset_1416 / all | vs xgb | 0.595 | 0.505 | 0 |
| ext | dataset:ConstPos_1416 / all | vs art | 0.956 | 0.981 | 0 |
| ext | dataset:ConstPos_1416 / all | vs catch | 0.956 | 0.958 | 0.53 |
| ext | dataset:ConstPos_1416 / all | vs count | 0.956 | 0.951 | 0.00016 |
| ext | dataset:ConstPos_1416 / all | vs fused | 0.956 | 0.998 | 0 |
| ext | dataset:ConstPos_1416 / all | vs gbdt_rcv | 0.956 | 0.998 | 0 |
| ext | dataset:ConstPos_1416 / all | vs lgbm | 0.956 | 0.998 | 0 |
| ext | dataset:ConstPos_1416 / all | vs lstm | 0.956 | 0.998 | 0 |
| ext | dataset:ConstPos_1416 / all | vs pampos | 0.956 | 0.863 | 0 |
| ext | dataset:ConstPos_1416 / all | vs rf | 0.956 | 0.998 | 0 |
| ext | dataset:ConstPos_1416 / all | vs vote | 0.956 | 0.950 | 5.5e-07 |
| ext | dataset:ConstPos_1416 / all | vs xgb | 0.956 | 0.998 | 0 |
| ext | dataset:DataReplay_1416 / all | vs art | 0.756 | 0.638 | 0 |
| ext | dataset:DataReplay_1416 / all | vs catch | 0.756 | 0.978 | 0 |
| ext | dataset:DataReplay_1416 / all | vs count | 0.756 | 0.797 | 0 |
| ext | dataset:DataReplay_1416 / all | vs fused | 0.756 | 0.991 | 0 |
| ext | dataset:DataReplay_1416 / all | vs gbdt_rcv | 0.756 | 0.987 | 0 |
| ext | dataset:DataReplay_1416 / all | vs lgbm | 0.756 | 0.939 | 0 |
| ext | dataset:DataReplay_1416 / all | vs lstm | 0.756 | 0.997 | 0 |
| ext | dataset:DataReplay_1416 / all | vs pampos | 0.756 | 0.963 | 0 |
| ext | dataset:DataReplay_1416 / all | vs rf | 0.756 | 0.940 | 0 |
| ext | dataset:DataReplay_1416 / all | vs vote | 0.756 | 0.802 | 0 |
| ext | dataset:DataReplay_1416 / all | vs xgb | 0.756 | 0.940 | 0 |
| ext | dataset:EventualStop_1416 / all | vs art | 0.799 | 0.784 | 3.7e-09 |
| ext | dataset:EventualStop_1416 / all | vs catch | 0.799 | 0.753 | 0 |
| ext | dataset:EventualStop_1416 / all | vs count | 0.799 | 0.780 | 3.7e-13 |
| ext | dataset:EventualStop_1416 / all | vs fused | 0.799 | 0.912 | 0 |
| ext | dataset:EventualStop_1416 / all | vs gbdt_rcv | 0.799 | 0.912 | 0 |
| ext | dataset:EventualStop_1416 / all | vs lgbm | 0.799 | 0.916 | 0 |
| ext | dataset:EventualStop_1416 / all | vs lstm | 0.799 | 0.919 | 0 |
| ext | dataset:EventualStop_1416 / all | vs pampos | 0.799 | 0.646 | 0 |
| ext | dataset:EventualStop_1416 / all | vs rf | 0.799 | 0.915 | 0 |
| ext | dataset:EventualStop_1416 / all | vs vote | 0.799 | 0.780 | 3.6e-13 |
| ext | dataset:EventualStop_1416 / all | vs xgb | 0.799 | 0.917 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs art | 0.474 | 0.531 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs catch | 0.474 | 0.990 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs count | 0.474 | 0.549 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs fused | 0.474 | 0.996 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs gbdt_rcv | 0.474 | 0.996 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs lgbm | 0.474 | 0.996 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs lstm | 0.474 | 0.995 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs pampos | 0.474 | 0.976 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs rf | 0.474 | 0.995 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs vote | 0.474 | 0.551 | 0 |
| ext | dataset:RandomPosOffset_1416 / all | vs xgb | 0.474 | 0.996 | 0 |
| ext | dataset:RandomPos_1416 / all | vs art | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs catch | 0.997 | 0.994 | 8.5e-06 |
| ext | dataset:RandomPos_1416 / all | vs count | 0.997 | 0.998 | 0.15 |
| ext | dataset:RandomPos_1416 / all | vs fused | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs gbdt_rcv | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs lgbm | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs lstm | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs pampos | 0.997 | 0.982 | 0 |
| ext | dataset:RandomPos_1416 / all | vs rf | 0.997 | 1.000 | 0 |
| ext | dataset:RandomPos_1416 / all | vs vote | 0.997 | 0.999 | 2.1e-07 |
| ext | dataset:RandomPos_1416 / all | vs xgb | 0.997 | 1.000 | 0 |
| ext | offset / all | vs art | 0.573 | 0.631 | 0 |
| ext | offset / all | vs catch | 0.573 | 0.533 | 0.013 |
| ext | offset / all | vs count | 0.573 | 0.575 | 0.88 |
| ext | offset / all | vs fused | 0.573 | 0.707 | 0 |
| ext | offset / all | vs gbdt_rcv | 0.573 | 0.699 | 0 |
| ext | offset / all | vs lgbm | 0.573 | 0.524 | 1.4e-06 |
| ext | offset / all | vs lstm | 0.573 | 0.509 | 7.4e-05 |
| ext | offset / all | vs pampos | 0.573 | 0.508 | 0.21 |
| ext | offset / all | vs rf | 0.573 | 0.518 | 3.4e-05 |
| ext | offset / all | vs vote | 0.573 | 0.574 | 0.91 |
| ext | offset / all | vs xgb | 0.573 | 0.525 | 4.6e-05 |
| ext | offset / offset=10 | vs art | 0.565 | 0.544 | 0.31 |
| ext | offset / offset=10 | vs catch | 0.565 | 0.507 | 0.64 |
| ext | offset / offset=10 | vs count | 0.565 | 0.496 | 0.078 |
| ext | offset / offset=10 | vs fused | 0.565 | 0.581 | 0.16 |
| ext | offset / offset=10 | vs gbdt_rcv | 0.565 | 0.570 | 0.39 |
| ext | offset / offset=10 | vs lgbm | 0.565 | 0.517 | 0.1 |
| ext | offset / offset=10 | vs lstm | 0.565 | 0.505 | 0.012 |
| ext | offset / offset=10 | vs pampos | 0.565 | 0.522 | 0.69 |
| ext | offset / offset=10 | vs rf | 0.565 | 0.505 | 0.16 |
| ext | offset / offset=10 | vs vote | 0.565 | 0.500 | 0.089 |
| ext | offset / offset=10 | vs xgb | 0.565 | 0.534 | 0.47 |
| ext | offset / offset=100 | vs art | 0.485 | 0.658 | 0 |
| ext | offset / offset=100 | vs catch | 0.485 | 0.458 | 0.33 |
| ext | offset / offset=100 | vs count | 0.485 | 0.589 | 3.1e-09 |
| ext | offset / offset=100 | vs fused | 0.485 | 0.822 | 0 |
| ext | offset / offset=100 | vs gbdt_rcv | 0.485 | 0.820 | 0 |
| ext | offset / offset=100 | vs lgbm | 0.485 | 0.562 | 0.093 |
| ext | offset / offset=100 | vs lstm | 0.485 | 0.528 | 0.088 |
| ext | offset / offset=100 | vs pampos | 0.485 | 0.520 | 0.38 |
| ext | offset / offset=100 | vs rf | 0.485 | 0.559 | 0.3 |
| ext | offset / offset=100 | vs vote | 0.485 | 0.585 | 8.4e-09 |
| ext | offset / offset=100 | vs xgb | 0.485 | 0.598 | 0.00093 |
| ext | offset / offset=20 | vs art | 0.496 | 0.497 | 0.34 |
| ext | offset / offset=20 | vs catch | 0.496 | 0.512 | 0.68 |
| ext | offset / offset=20 | vs count | 0.496 | 0.498 | 0.00019 |
| ext | offset / offset=20 | vs fused | 0.496 | 0.573 | 0.00056 |
| ext | offset / offset=20 | vs gbdt_rcv | 0.496 | 0.561 | 0.011 |
| ext | offset / offset=20 | vs lgbm | 0.496 | 0.557 | 0.0015 |
| ext | offset / offset=20 | vs lstm | 0.496 | 0.478 | 0.00022 |
| ext | offset / offset=20 | vs pampos | 0.496 | 0.509 | 0.2 |
| ext | offset / offset=20 | vs rf | 0.496 | 0.538 | 0.0025 |
| ext | offset / offset=20 | vs vote | 0.496 | 0.499 | 0.00063 |
| ext | offset / offset=20 | vs xgb | 0.496 | 0.560 | 0.052 |
| ext | offset / offset=200 | vs art | 0.754 | 0.888 | 0 |
| ext | offset / offset=200 | vs catch | 0.754 | 0.578 | 0 |
| ext | offset / offset=200 | vs count | 0.754 | 0.604 | 1.1e-15 |
| ext | offset / offset=200 | vs fused | 0.754 | 0.900 | 0 |
| ext | offset / offset=200 | vs gbdt_rcv | 0.754 | 0.892 | 0 |
| ext | offset / offset=200 | vs lgbm | 0.754 | 0.537 | 0 |
| ext | offset / offset=200 | vs lstm | 0.754 | 0.532 | 0 |
| ext | offset / offset=200 | vs pampos | 0.754 | 0.485 | 0 |
| ext | offset / offset=200 | vs rf | 0.754 | 0.529 | 0 |
| ext | offset / offset=200 | vs vote | 0.754 | 0.608 | 0 |
| ext | offset / offset=200 | vs xgb | 0.754 | 0.531 | 0 |
| ext | offset / offset=300 | vs art | 0.866 | 0.951 | 0 |
| ext | offset / offset=300 | vs catch | 0.866 | 0.732 | 0 |
| ext | offset / offset=300 | vs count | 0.866 | 0.769 | 8.6e-13 |
| ext | offset / offset=300 | vs fused | 0.866 | 0.953 | 0 |
| ext | offset / offset=300 | vs gbdt_rcv | 0.866 | 0.948 | 0 |
| ext | offset / offset=300 | vs lgbm | 0.866 | 0.510 | 0 |
| ext | offset / offset=300 | vs lstm | 0.866 | 0.521 | 0 |
| ext | offset / offset=300 | vs pampos | 0.866 | 0.509 | 0 |
| ext | offset / offset=300 | vs rf | 0.866 | 0.498 | 0 |
| ext | offset / offset=300 | vs vote | 0.866 | 0.769 | 5.1e-15 |
| ext | offset / offset=300 | vs xgb | 0.866 | 0.495 | 0 |
| ext | offset / offset=5 | vs art | 0.457 | 0.486 | 0.00082 |
| ext | offset / offset=5 | vs catch | 0.457 | 0.501 | 0.82 |
| ext | offset / offset=5 | vs count | 0.457 | 0.500 | 0.31 |
| ext | offset / offset=5 | vs fused | 0.457 | 0.536 | 0.14 |
| ext | offset / offset=5 | vs gbdt_rcv | 0.457 | 0.534 | 0.69 |
| ext | offset / offset=5 | vs lgbm | 0.457 | 0.502 | 0.14 |
| ext | offset / offset=5 | vs lstm | 0.457 | 0.476 | 0.02 |
| ext | offset / offset=5 | vs pampos | 0.457 | 0.485 | 0.18 |
| ext | offset / offset=5 | vs rf | 0.457 | 0.519 | 0.015 |
| ext | offset / offset=5 | vs vote | 0.457 | 0.497 | 0.14 |
| ext | offset / offset=5 | vs xgb | 0.457 | 0.491 | 0.92 |
| ext | offset / offset=50 | vs art | 0.503 | 0.537 | 0.64 |
| ext | offset / offset=50 | vs catch | 0.503 | 0.478 | 0.057 |
| ext | offset / offset=50 | vs count | 0.503 | 0.591 | 1.1e-06 |
| ext | offset / offset=50 | vs fused | 0.503 | 0.676 | 0 |
| ext | offset / offset=50 | vs gbdt_rcv | 0.503 | 0.660 | 2.2e-16 |
| ext | offset / offset=50 | vs lgbm | 0.503 | 0.495 | 0.12 |
| ext | offset / offset=50 | vs lstm | 0.503 | 0.538 | 0.0016 |
| ext | offset / offset=50 | vs pampos | 0.503 | 0.520 | 0.0052 |
| ext | offset / offset=50 | vs rf | 0.503 | 0.487 | 0.59 |
| ext | offset / offset=50 | vs vote | 0.503 | 0.587 | 2.4e-06 |
| ext | offset / offset=50 | vs xgb | 0.503 | 0.488 | 0.74 |
| ext | power / power0.5|offset=100 | vs art | 0.352 | 0.542 | 0 |
| ext | power / power0.5|offset=100 | vs catch | 0.352 | 0.394 | 0.12 |
| ext | power / power0.5|offset=100 | vs count | 0.352 | 0.578 | 0 |
| ext | power / power0.5|offset=100 | vs fused | 0.352 | 0.813 | 0 |
| ext | power / power0.5|offset=100 | vs gbdt_rcv | 0.352 | 0.791 | 0 |
| ext | power / power0.5|offset=100 | vs lgbm | 0.352 | 0.559 | 0 |
| ext | power / power0.5|offset=100 | vs vote | 0.352 | 0.575 | 0 |
| ext | power / power0.5|offset=50 | vs art | 0.247 | 0.341 | 5.4e-09 |
| ext | power / power0.5|offset=50 | vs catch | 0.247 | 0.407 | 6.8e-14 |
| ext | power / power0.5|offset=50 | vs count | 0.247 | 0.568 | 0 |
| ext | power / power0.5|offset=50 | vs fused | 0.247 | 0.823 | 0 |
| ext | power / power0.5|offset=50 | vs gbdt_rcv | 0.247 | 0.742 | 0 |
| ext | power / power0.5|offset=50 | vs lgbm | 0.247 | 0.493 | 0 |
| ext | power / power0.5|offset=50 | vs vote | 0.247 | 0.564 | 0 |
| ext | power / power0.75|offset=100 | vs art | 0.393 | 0.602 | 0 |
| ext | power / power0.75|offset=100 | vs catch | 0.393 | 0.409 | 0.84 |
| ext | power / power0.75|offset=100 | vs count | 0.393 | 0.568 | 0 |
| ext | power / power0.75|offset=100 | vs fused | 0.393 | 0.812 | 0 |
| ext | power / power0.75|offset=100 | vs gbdt_rcv | 0.393 | 0.803 | 0 |
| ext | power / power0.75|offset=100 | vs lgbm | 0.393 | 0.562 | 9.9e-12 |
| ext | power / power0.75|offset=100 | vs vote | 0.393 | 0.565 | 0 |
| ext | power / power0.75|offset=50 | vs art | 0.342 | 0.447 | 7.8e-15 |
| ext | power / power0.75|offset=50 | vs catch | 0.342 | 0.425 | 0.16 |
| ext | power / power0.75|offset=50 | vs count | 0.342 | 0.563 | 0 |
| ext | power / power0.75|offset=50 | vs fused | 0.342 | 0.718 | 0 |
| ext | power / power0.75|offset=50 | vs gbdt_rcv | 0.342 | 0.673 | 0 |
| ext | power / power0.75|offset=50 | vs lgbm | 0.342 | 0.495 | 2.2e-16 |
| ext | power / power0.75|offset=50 | vs vote | 0.342 | 0.559 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=10 | vs art | 0.549 | 0.522 | 0.63 |
| hw2_stress_v2 | stress_sigma10 / offset=10 | vs count | 0.549 | 0.550 | 0.14 |
| hw2_stress_v2 | stress_sigma10 / offset=10 | vs gbdt_rcv | 0.549 | 0.516 | 0.78 |
| hw2_stress_v2 | stress_sigma10 / offset=10 | vs vote | 0.549 | 0.547 | 0.21 |
| hw2_stress_v2 | stress_sigma10 / offset=100 | vs art | 0.601 | 0.571 | 0.83 |
| hw2_stress_v2 | stress_sigma10 / offset=100 | vs count | 0.601 | 0.528 | 1.1e-07 |
| hw2_stress_v2 | stress_sigma10 / offset=100 | vs gbdt_rcv | 0.601 | 0.546 | 0.83 |
| hw2_stress_v2 | stress_sigma10 / offset=100 | vs vote | 0.601 | 0.533 | 4.1e-09 |
| hw2_stress_v2 | stress_sigma10 / offset=20 | vs art | 0.492 | 0.479 | 0.023 |
| hw2_stress_v2 | stress_sigma10 / offset=20 | vs count | 0.492 | 0.495 | 0.57 |
| hw2_stress_v2 | stress_sigma10 / offset=20 | vs gbdt_rcv | 0.492 | 0.492 | 0.09 |
| hw2_stress_v2 | stress_sigma10 / offset=20 | vs vote | 0.492 | 0.494 | 0.89 |
| hw2_stress_v2 | stress_sigma10 / offset=200 | vs art | 0.780 | 0.672 | 9.4e-06 |
| hw2_stress_v2 | stress_sigma10 / offset=200 | vs count | 0.780 | 0.655 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=200 | vs gbdt_rcv | 0.780 | 0.636 | 1e-10 |
| hw2_stress_v2 | stress_sigma10 / offset=200 | vs vote | 0.780 | 0.650 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=300 | vs art | 0.924 | 0.819 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=300 | vs count | 0.924 | 0.564 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=300 | vs gbdt_rcv | 0.924 | 0.738 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=300 | vs vote | 0.924 | 0.637 | 0 |
| hw2_stress_v2 | stress_sigma10 / offset=5 | vs art | 0.455 | 0.534 | 0.002 |
| hw2_stress_v2 | stress_sigma10 / offset=5 | vs count | 0.455 | 0.513 | 0.0016 |
| hw2_stress_v2 | stress_sigma10 / offset=5 | vs gbdt_rcv | 0.455 | 0.529 | 0.26 |
| hw2_stress_v2 | stress_sigma10 / offset=5 | vs vote | 0.455 | 0.492 | 0.13 |
| hw2_stress_v2 | stress_sigma10 / offset=50 | vs art | 0.543 | 0.509 | 0.047 |
| hw2_stress_v2 | stress_sigma10 / offset=50 | vs count | 0.543 | 0.524 | 0.22 |
| hw2_stress_v2 | stress_sigma10 / offset=50 | vs gbdt_rcv | 0.543 | 0.496 | 0.83 |
| hw2_stress_v2 | stress_sigma10 / offset=50 | vs vote | 0.543 | 0.539 | 0.06 |
| hw2_stress_v2 | stress_sigma2 / offset=10 | vs art | 0.465 | 0.527 | 0.029 |
| hw2_stress_v2 | stress_sigma2 / offset=10 | vs count | 0.465 | 0.488 | 0.083 |
| hw2_stress_v2 | stress_sigma2 / offset=10 | vs gbdt_rcv | 0.465 | 0.523 | 0.9 |
| hw2_stress_v2 | stress_sigma2 / offset=10 | vs vote | 0.465 | 0.494 | 0.12 |
| hw2_stress_v2 | stress_sigma2 / offset=100 | vs art | 0.751 | 0.601 | 1.9e-05 |
| hw2_stress_v2 | stress_sigma2 / offset=100 | vs count | 0.751 | 0.762 | 0.67 |
| hw2_stress_v2 | stress_sigma2 / offset=100 | vs gbdt_rcv | 0.751 | 0.582 | 0 |
| hw2_stress_v2 | stress_sigma2 / offset=100 | vs vote | 0.751 | 0.708 | 0.48 |
| hw2_stress_v2 | stress_sigma2 / offset=20 | vs art | 0.509 | 0.507 | 0.068 |
| hw2_stress_v2 | stress_sigma2 / offset=20 | vs count | 0.509 | 0.491 | 0.0013 |
| hw2_stress_v2 | stress_sigma2 / offset=20 | vs gbdt_rcv | 0.509 | 0.494 | 0.56 |
| hw2_stress_v2 | stress_sigma2 / offset=20 | vs vote | 0.509 | 0.497 | 0.00012 |
| hw2_stress_v2 | stress_sigma2 / offset=200 | vs art | 0.910 | 0.765 | 0 |
| hw2_stress_v2 | stress_sigma2 / offset=200 | vs count | 0.910 | 0.902 | 0.4 |
| hw2_stress_v2 | stress_sigma2 / offset=200 | vs gbdt_rcv | 0.910 | 0.714 | 0 |
| hw2_stress_v2 | stress_sigma2 / offset=200 | vs vote | 0.910 | 0.861 | 6.7e-08 |
| hw2_stress_v2 | stress_sigma2 / offset=300 | vs art | 0.981 | 0.875 | 0 |
| hw2_stress_v2 | stress_sigma2 / offset=300 | vs count | 0.981 | 0.979 | 0.0064 |
| hw2_stress_v2 | stress_sigma2 / offset=300 | vs gbdt_rcv | 0.981 | 0.862 | 0 |
| hw2_stress_v2 | stress_sigma2 / offset=300 | vs vote | 0.981 | 0.962 | 0.1 |
| hw2_stress_v2 | stress_sigma2 / offset=5 | vs art | 0.435 | 0.566 | 6.5e-10 |
| hw2_stress_v2 | stress_sigma2 / offset=5 | vs count | 0.435 | 0.496 | 3e-06 |
| hw2_stress_v2 | stress_sigma2 / offset=5 | vs gbdt_rcv | 0.435 | 0.528 | 0.0013 |
| hw2_stress_v2 | stress_sigma2 / offset=5 | vs vote | 0.435 | 0.496 | 1e-06 |
| hw2_stress_v2 | stress_sigma2 / offset=50 | vs art | 0.582 | 0.490 | 0.79 |
| hw2_stress_v2 | stress_sigma2 / offset=50 | vs count | 0.582 | 0.587 | 0.00099 |
| hw2_stress_v2 | stress_sigma2 / offset=50 | vs gbdt_rcv | 0.582 | 0.505 | 0.54 |
| hw2_stress_v2 | stress_sigma2 / offset=50 | vs vote | 0.582 | 0.559 | 4.1e-07 |
| hw2_stress_v2 | stress_sigma6 / offset=10 | vs art | 0.500 | 0.518 | 0.43 |
| hw2_stress_v2 | stress_sigma6 / offset=10 | vs count | 0.500 | 0.542 | 0.0057 |
| hw2_stress_v2 | stress_sigma6 / offset=10 | vs gbdt_rcv | 0.500 | 0.517 | 0.6 |
| hw2_stress_v2 | stress_sigma6 / offset=10 | vs vote | 0.500 | 0.542 | 0.0008 |
| hw2_stress_v2 | stress_sigma6 / offset=100 | vs art | 0.645 | 0.584 | 0.44 |
| hw2_stress_v2 | stress_sigma6 / offset=100 | vs count | 0.645 | 0.568 | 9.1e-05 |
| hw2_stress_v2 | stress_sigma6 / offset=100 | vs gbdt_rcv | 0.645 | 0.542 | 2.8e-06 |
| hw2_stress_v2 | stress_sigma6 / offset=100 | vs vote | 0.645 | 0.579 | 2e-06 |
| hw2_stress_v2 | stress_sigma6 / offset=20 | vs art | 0.493 | 0.498 | 0.85 |
| hw2_stress_v2 | stress_sigma6 / offset=20 | vs count | 0.493 | 0.482 | 0.18 |
| hw2_stress_v2 | stress_sigma6 / offset=20 | vs gbdt_rcv | 0.493 | 0.487 | 0.002 |
| hw2_stress_v2 | stress_sigma6 / offset=20 | vs vote | 0.493 | 0.483 | 0.5 |
| hw2_stress_v2 | stress_sigma6 / offset=200 | vs art | 0.866 | 0.717 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=200 | vs count | 0.866 | 0.716 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=200 | vs gbdt_rcv | 0.866 | 0.643 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=200 | vs vote | 0.866 | 0.772 | 1.3e-15 |
| hw2_stress_v2 | stress_sigma6 / offset=300 | vs art | 0.958 | 0.856 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=300 | vs count | 0.958 | 0.668 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=300 | vs gbdt_rcv | 0.958 | 0.768 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=300 | vs vote | 0.958 | 0.820 | 0 |
| hw2_stress_v2 | stress_sigma6 / offset=5 | vs art | 0.441 | 0.540 | 1.2e-08 |
| hw2_stress_v2 | stress_sigma6 / offset=5 | vs count | 0.441 | 0.538 | 0.0014 |
| hw2_stress_v2 | stress_sigma6 / offset=5 | vs gbdt_rcv | 0.441 | 0.538 | 1.5e-05 |
| hw2_stress_v2 | stress_sigma6 / offset=5 | vs vote | 0.441 | 0.519 | 0.0057 |
| hw2_stress_v2 | stress_sigma6 / offset=50 | vs art | 0.553 | 0.499 | 0.00021 |
| hw2_stress_v2 | stress_sigma6 / offset=50 | vs count | 0.553 | 0.541 | 0.72 |
| hw2_stress_v2 | stress_sigma6 / offset=50 | vs gbdt_rcv | 0.553 | 0.500 | 0.21 |
| hw2_stress_v2 | stress_sigma6 / offset=50 | vs vote | 0.553 | 0.540 | 0.83 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs art | 0.803 | 0.570 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs catch | 0.803 | 0.563 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs count | 0.803 | 0.746 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs fused | 0.803 | 0.813 | 2.5e-05 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs gbdt_rcv | 0.803 | 0.587 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs lgbm | 0.803 | 0.478 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs lstm | 0.803 | 0.491 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs pampos | 0.803 | 0.512 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs rf | 0.803 | 0.474 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs vote | 0.803 | 0.745 | 0 |
| ng_highway_2_ds | dataset:constantPositionOffset / all | vs xgb | 0.803 | 0.473 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs art | 0.490 | 0.506 | 0.094 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs catch | 0.490 | 0.918 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs count | 0.490 | 0.496 | 0.38 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs fused | 0.490 | 0.999 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs gbdt_rcv | 0.490 | 0.999 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs lgbm | 0.490 | 0.999 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs lstm | 0.490 | 0.997 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs pampos | 0.490 | 0.848 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs rf | 0.490 | 0.999 | 0 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs vote | 0.490 | 0.492 | 0.75 |
| ng_highway_2_ds | dataset:constantSpeedOffset / all | vs xgb | 0.490 | 0.999 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs art | 0.546 | 0.492 | 9.8e-09 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs catch | 0.546 | 0.513 | 0.0001 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs count | 0.546 | 0.519 | 1.1e-05 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs fused | 0.546 | 0.754 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs gbdt_rcv | 0.546 | 0.753 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs lgbm | 0.546 | 0.762 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs lstm | 0.546 | 0.836 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs pampos | 0.546 | 0.682 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs rf | 0.546 | 0.749 | 0 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs vote | 0.546 | 0.515 | 1e-07 |
| ng_highway_2_ds | dataset:positionMirroring / all | vs xgb | 0.546 | 0.753 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs art | 0.853 | 0.546 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs catch | 0.853 | 0.990 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs count | 0.853 | 0.776 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs fused | 0.853 | 1.000 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs gbdt_rcv | 0.853 | 1.000 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs lgbm | 0.853 | 0.999 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs lstm | 0.853 | 0.999 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs pampos | 0.853 | 0.946 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs rf | 0.853 | 0.999 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs vote | 0.853 | 0.795 | 0 |
| ng_highway_2_ds | dataset:randomPositionOffset / all | vs xgb | 0.853 | 0.999 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs art | 0.812 | 0.707 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs catch | 0.812 | 0.920 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs count | 0.812 | 0.801 | 0.093 |
| ng_highway_2_ds | dataset:suddenStop / all | vs fused | 0.812 | 0.969 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs gbdt_rcv | 0.812 | 0.970 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs lgbm | 0.812 | 0.968 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs lstm | 0.812 | 0.949 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs pampos | 0.812 | 0.809 | 0.17 |
| ng_highway_2_ds | dataset:suddenStop / all | vs rf | 0.812 | 0.969 | 0 |
| ng_highway_2_ds | dataset:suddenStop / all | vs vote | 0.812 | 0.799 | 0.021 |
| ng_highway_2_ds | dataset:suddenStop / all | vs xgb | 0.812 | 0.971 | 0 |
| ng_highway_2_v2 | drift / all | vs art | 0.676 | 0.526 | 0 |
| ng_highway_2_v2 | drift / all | vs catch | 0.676 | 0.586 | 0 |
| ng_highway_2_v2 | drift / all | vs count | 0.676 | 0.625 | 0 |
| ng_highway_2_v2 | drift / all | vs fused | 0.676 | 0.883 | 0 |
| ng_highway_2_v2 | drift / all | vs gbdt_rcv | 0.676 | 0.831 | 0 |
| ng_highway_2_v2 | drift / all | vs lgbm | 0.676 | 0.818 | 0 |
| ng_highway_2_v2 | drift / all | vs lstm | 0.676 | 0.866 | 0 |
| ng_highway_2_v2 | drift / all | vs pampos | 0.676 | 0.610 | 8.9e-12 |
| ng_highway_2_v2 | drift / all | vs rf | 0.676 | 0.813 | 0 |
| ng_highway_2_v2 | drift / all | vs vote | 0.676 | 0.625 | 0 |
| ng_highway_2_v2 | drift / all | vs xgb | 0.676 | 0.817 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs art | 0.634 | 0.509 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs catch | 0.634 | 0.508 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs count | 0.634 | 0.582 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs fused | 0.634 | 0.839 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs gbdt_rcv | 0.634 | 0.799 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs lgbm | 0.634 | 0.797 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs lstm | 0.634 | 0.842 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs pampos | 0.634 | 0.572 | 0.08 |
| ng_highway_2_v2 | drift / drift=20 | vs rf | 0.634 | 0.791 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs vote | 0.634 | 0.582 | 0 |
| ng_highway_2_v2 | drift / drift=20 | vs xgb | 0.634 | 0.797 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs art | 0.721 | 0.541 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs catch | 0.721 | 0.668 | 1.6e-08 |
| ng_highway_2_v2 | drift / drift=50 | vs count | 0.721 | 0.670 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs fused | 0.721 | 0.931 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs gbdt_rcv | 0.721 | 0.866 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs lgbm | 0.721 | 0.841 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs lstm | 0.721 | 0.892 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs pampos | 0.721 | 0.653 | 1.3e-06 |
| ng_highway_2_v2 | drift / drift=50 | vs rf | 0.721 | 0.838 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs vote | 0.721 | 0.670 | 0 |
| ng_highway_2_v2 | drift / drift=50 | vs xgb | 0.721 | 0.840 | 0 |
| ng_highway_2_v2 | offset / all | vs art | 0.772 | 0.595 | 0 |
| ng_highway_2_v2 | offset / all | vs catch | 0.772 | 0.588 | 0 |
| ng_highway_2_v2 | offset / all | vs count | 0.772 | 0.724 | 0 |
| ng_highway_2_v2 | offset / all | vs fused | 0.772 | 0.769 | 0.99 |
| ng_highway_2_v2 | offset / all | vs gbdt_rcv | 0.772 | 0.622 | 0 |
| ng_highway_2_v2 | offset / all | vs lgbm | 0.772 | 0.504 | 0 |
| ng_highway_2_v2 | offset / all | vs lstm | 0.772 | 0.501 | 0 |
| ng_highway_2_v2 | offset / all | vs pampos | 0.772 | 0.494 | 0 |
| ng_highway_2_v2 | offset / all | vs rf | 0.772 | 0.499 | 0 |
| ng_highway_2_v2 | offset / all | vs vote | 0.772 | 0.725 | 0 |
| ng_highway_2_v2 | offset / all | vs xgb | 0.772 | 0.506 | 0 |
| ng_highway_2_v2 | offset / offset=10 | vs art | 0.608 | 0.521 | 0.027 |
| ng_highway_2_v2 | offset / offset=10 | vs catch | 0.608 | 0.535 | 0.022 |
| ng_highway_2_v2 | offset / offset=10 | vs count | 0.608 | 0.566 | 3.9e-05 |
| ng_highway_2_v2 | offset / offset=10 | vs fused | 0.608 | 0.590 | 9e-06 |
| ng_highway_2_v2 | offset / offset=10 | vs gbdt_rcv | 0.608 | 0.517 | 8.5e-05 |
| ng_highway_2_v2 | offset / offset=10 | vs lgbm | 0.608 | 0.518 | 1.2e-08 |
| ng_highway_2_v2 | offset / offset=10 | vs lstm | 0.608 | 0.518 | 1.1e-06 |
| ng_highway_2_v2 | offset / offset=10 | vs pampos | 0.608 | 0.530 | 0.00021 |
| ng_highway_2_v2 | offset / offset=10 | vs rf | 0.608 | 0.522 | 3.5e-08 |
| ng_highway_2_v2 | offset / offset=10 | vs vote | 0.608 | 0.566 | 3.8e-05 |
| ng_highway_2_v2 | offset / offset=10 | vs xgb | 0.608 | 0.519 | 1.5e-06 |
| ng_highway_2_v2 | offset / offset=100 | vs art | 0.863 | 0.576 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs catch | 0.863 | 0.569 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs count | 0.863 | 0.799 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs fused | 0.863 | 0.868 | 0.52 |
| ng_highway_2_v2 | offset / offset=100 | vs gbdt_rcv | 0.863 | 0.637 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs lgbm | 0.863 | 0.487 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs lstm | 0.863 | 0.456 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs pampos | 0.863 | 0.497 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs rf | 0.863 | 0.475 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs vote | 0.863 | 0.801 | 0 |
| ng_highway_2_v2 | offset / offset=100 | vs xgb | 0.863 | 0.487 | 0 |
| ng_highway_2_v2 | offset / offset=20 | vs art | 0.712 | 0.494 | 5.2e-14 |
| ng_highway_2_v2 | offset / offset=20 | vs catch | 0.712 | 0.488 | 1.6e-06 |
| ng_highway_2_v2 | offset / offset=20 | vs count | 0.712 | 0.629 | 2.8e-11 |
| ng_highway_2_v2 | offset / offset=20 | vs fused | 0.712 | 0.692 | 0.49 |
| ng_highway_2_v2 | offset / offset=20 | vs gbdt_rcv | 0.712 | 0.517 | 0 |
| ng_highway_2_v2 | offset / offset=20 | vs lgbm | 0.712 | 0.480 | 0 |
| ng_highway_2_v2 | offset / offset=20 | vs lstm | 0.712 | 0.485 | 0 |
| ng_highway_2_v2 | offset / offset=20 | vs pampos | 0.712 | 0.516 | 6.2e-09 |
| ng_highway_2_v2 | offset / offset=20 | vs rf | 0.712 | 0.469 | 0 |
| ng_highway_2_v2 | offset / offset=20 | vs vote | 0.712 | 0.630 | 2.8e-11 |
| ng_highway_2_v2 | offset / offset=20 | vs xgb | 0.712 | 0.485 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs art | 0.910 | 0.684 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs catch | 0.910 | 0.669 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs count | 0.910 | 0.877 | 1.1e-08 |
| ng_highway_2_v2 | offset / offset=200 | vs fused | 0.910 | 0.928 | 0.012 |
| ng_highway_2_v2 | offset / offset=200 | vs gbdt_rcv | 0.910 | 0.740 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs lgbm | 0.910 | 0.529 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs lstm | 0.910 | 0.513 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs pampos | 0.910 | 0.470 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs rf | 0.910 | 0.528 | 0 |
| ng_highway_2_v2 | offset / offset=200 | vs vote | 0.910 | 0.878 | 2.5e-07 |
| ng_highway_2_v2 | offset / offset=200 | vs xgb | 0.910 | 0.532 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs art | 0.963 | 0.875 | 1.8e-14 |
| ng_highway_2_v2 | offset / offset=300 | vs catch | 0.963 | 0.857 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs count | 0.963 | 0.956 | 0.03 |
| ng_highway_2_v2 | offset / offset=300 | vs fused | 0.963 | 0.968 | 0.048 |
| ng_highway_2_v2 | offset / offset=300 | vs gbdt_rcv | 0.963 | 0.849 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs lgbm | 0.963 | 0.493 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs lstm | 0.963 | 0.506 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs pampos | 0.963 | 0.485 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs rf | 0.963 | 0.487 | 0 |
| ng_highway_2_v2 | offset / offset=300 | vs vote | 0.963 | 0.958 | 0.0074 |
| ng_highway_2_v2 | offset / offset=300 | vs xgb | 0.963 | 0.481 | 0 |
| ng_highway_2_v2 | offset / offset=5 | vs art | 0.522 | 0.533 | 0.31 |
| ng_highway_2_v2 | offset / offset=5 | vs catch | 0.522 | 0.505 | 0.46 |
| ng_highway_2_v2 | offset / offset=5 | vs count | 0.522 | 0.518 | 0.5 |
| ng_highway_2_v2 | offset / offset=5 | vs fused | 0.522 | 0.535 | 0.95 |
| ng_highway_2_v2 | offset / offset=5 | vs gbdt_rcv | 0.522 | 0.533 | 0.86 |
| ng_highway_2_v2 | offset / offset=5 | vs lgbm | 0.522 | 0.541 | 0.57 |
| ng_highway_2_v2 | offset / offset=5 | vs lstm | 0.522 | 0.539 | 0.89 |
| ng_highway_2_v2 | offset / offset=5 | vs pampos | 0.522 | 0.501 | 0.88 |
| ng_highway_2_v2 | offset / offset=5 | vs rf | 0.522 | 0.529 | 0.98 |
| ng_highway_2_v2 | offset / offset=5 | vs vote | 0.522 | 0.517 | 0.51 |
| ng_highway_2_v2 | offset / offset=5 | vs xgb | 0.522 | 0.543 | 0.67 |
| ng_highway_2_v2 | offset / offset=50 | vs art | 0.829 | 0.497 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs catch | 0.829 | 0.514 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs count | 0.829 | 0.730 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs fused | 0.829 | 0.812 | 0.58 |
| ng_highway_2_v2 | offset / offset=50 | vs gbdt_rcv | 0.829 | 0.571 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs lgbm | 0.829 | 0.475 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs lstm | 0.829 | 0.481 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs pampos | 0.829 | 0.469 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs rf | 0.829 | 0.475 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs vote | 0.829 | 0.731 | 0 |
| ng_highway_2_v2 | offset / offset=50 | vs xgb | 0.829 | 0.484 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs art | 0.947 | 0.282 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs catch | 0.947 | 0.335 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs count | 0.947 | 0.896 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs fused | 0.947 | 0.963 | 0.039 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs gbdt_rcv | 0.947 | 0.713 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs lgbm | 0.947 | 0.494 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=100 | vs vote | 0.947 | 0.897 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs art | 0.969 | 0.180 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs catch | 0.969 | 0.292 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs count | 0.969 | 0.902 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs fused | 0.969 | 0.982 | 2.1e-07 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs gbdt_rcv | 0.969 | 0.806 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs lgbm | 0.969 | 0.464 | 0 |
| ng_highway_2_v2 | power / power0.5|offset=50 | vs vote | 0.969 | 0.903 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs art | 0.887 | 0.407 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs catch | 0.887 | 0.416 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs count | 0.887 | 0.830 | 5.5e-10 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs fused | 0.887 | 0.900 | 0.43 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs gbdt_rcv | 0.887 | 0.621 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs lgbm | 0.887 | 0.490 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=100 | vs vote | 0.887 | 0.832 | 2.4e-09 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs art | 0.936 | 0.301 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs catch | 0.936 | 0.362 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs count | 0.936 | 0.852 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs fused | 0.936 | 0.944 | 0.43 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs gbdt_rcv | 0.936 | 0.688 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs lgbm | 0.936 | 0.472 | 0 |
| ng_highway_2_v2 | power / power0.75|offset=50 | vs vote | 0.936 | 0.854 | 0 |
| ng_highway_2_v2 | replay / all | vs art | 0.788 | 0.607 | 0 |
| ng_highway_2_v2 | replay / all | vs catch | 0.788 | 0.680 | 0 |
| ng_highway_2_v2 | replay / all | vs count | 0.788 | 0.789 | 0.89 |
| ng_highway_2_v2 | replay / all | vs fused | 0.788 | 0.901 | 0 |
| ng_highway_2_v2 | replay / all | vs gbdt_rcv | 0.788 | 0.746 | 1.3e-07 |
| ng_highway_2_v2 | replay / all | vs lgbm | 0.788 | 0.630 | 0 |
| ng_highway_2_v2 | replay / all | vs lstm | 0.788 | 0.786 | 0.41 |
| ng_highway_2_v2 | replay / all | vs pampos | 0.788 | 0.655 | 0 |
| ng_highway_2_v2 | replay / all | vs rf | 0.788 | 0.630 | 0 |
| ng_highway_2_v2 | replay / all | vs vote | 0.788 | 0.794 | 0.56 |
| ng_highway_2_v2 | replay / all | vs xgb | 0.788 | 0.638 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs art | 0.856 | 0.671 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs catch | 0.856 | 0.747 | 4.2e-15 |
| ng_highway_2_v2 | replay / replay=10 | vs count | 0.856 | 0.832 | 0.11 |
| ng_highway_2_v2 | replay / replay=10 | vs fused | 0.856 | 0.942 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs gbdt_rcv | 0.856 | 0.822 | 0.8 |
| ng_highway_2_v2 | replay / replay=10 | vs lgbm | 0.856 | 0.625 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs lstm | 0.856 | 0.786 | 2.5e-06 |
| ng_highway_2_v2 | replay / replay=10 | vs pampos | 0.856 | 0.643 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs rf | 0.856 | 0.634 | 0 |
| ng_highway_2_v2 | replay / replay=10 | vs vote | 0.856 | 0.840 | 0.92 |
| ng_highway_2_v2 | replay / replay=10 | vs xgb | 0.856 | 0.642 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs art | 0.723 | 0.545 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs catch | 0.723 | 0.621 | 3.3e-09 |
| ng_highway_2_v2 | replay / replay=2 | vs count | 0.723 | 0.726 | 0.58 |
| ng_highway_2_v2 | replay / replay=2 | vs fused | 0.723 | 0.846 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs gbdt_rcv | 0.723 | 0.661 | 3.6e-05 |
| ng_highway_2_v2 | replay / replay=2 | vs lgbm | 0.723 | 0.600 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs lstm | 0.723 | 0.758 | 0.32 |
| ng_highway_2_v2 | replay / replay=2 | vs pampos | 0.723 | 0.633 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs rf | 0.723 | 0.600 | 0 |
| ng_highway_2_v2 | replay / replay=2 | vs vote | 0.723 | 0.730 | 0.83 |
| ng_highway_2_v2 | replay / replay=2 | vs xgb | 0.723 | 0.610 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs art | 0.802 | 0.625 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs catch | 0.802 | 0.687 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs count | 0.802 | 0.821 | 0.18 |
| ng_highway_2_v2 | replay / replay=5 | vs fused | 0.802 | 0.916 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs gbdt_rcv | 0.802 | 0.743 | 2.8e-05 |
| ng_highway_2_v2 | replay / replay=5 | vs lgbm | 0.802 | 0.638 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs lstm | 0.802 | 0.781 | 0.56 |
| ng_highway_2_v2 | replay / replay=5 | vs pampos | 0.802 | 0.664 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs rf | 0.802 | 0.629 | 0 |
| ng_highway_2_v2 | replay / replay=5 | vs vote | 0.802 | 0.825 | 0.011 |
| ng_highway_2_v2 | replay / replay=5 | vs xgb | 0.802 | 0.636 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs art | 0.874 | 0.559 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs catch | 0.874 | 0.558 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs count | 0.874 | 0.796 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs fused | 0.874 | 0.910 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs gbdt_rcv | 0.874 | 0.764 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs lgbm | 0.874 | 0.500 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs lstm | 0.874 | 0.496 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs pampos | 0.874 | 0.495 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs rf | 0.874 | 0.502 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs vote | 0.874 | 0.808 | 0 |
| ng_urban_2_ds | dataset:constantPositionOffset / all | vs xgb | 0.874 | 0.499 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs art | 0.515 | 0.499 | 3.7e-07 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs catch | 0.515 | 0.968 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs count | 0.515 | 0.505 | 0.00081 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs fused | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs gbdt_rcv | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs lgbm | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs lstm | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs pampos | 0.515 | 0.941 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs rf | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs vote | 0.515 | 0.507 | 0.003 |
| ng_urban_2_ds | dataset:constantSpeedOffset / all | vs xgb | 0.515 | 1.000 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs art | 0.577 | 0.485 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs catch | 0.577 | 0.628 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs count | 0.577 | 0.535 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs fused | 0.577 | 0.805 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs gbdt_rcv | 0.577 | 0.802 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs lgbm | 0.577 | 0.797 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs lstm | 0.577 | 0.954 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs pampos | 0.577 | 0.744 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs rf | 0.577 | 0.771 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs vote | 0.577 | 0.535 | 0 |
| ng_urban_2_ds | dataset:positionMirroring / all | vs xgb | 0.577 | 0.801 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs art | 0.919 | 0.542 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs catch | 0.919 | 0.996 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs count | 0.919 | 0.845 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs fused | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs gbdt_rcv | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs lgbm | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs lstm | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs pampos | 0.919 | 0.981 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs rf | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs vote | 0.919 | 0.857 | 0 |
| ng_urban_2_ds | dataset:randomPositionOffset / all | vs xgb | 0.919 | 1.000 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs art | 0.938 | 0.848 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs catch | 0.938 | 0.947 | 2.4e-05 |
| ng_urban_2_ds | dataset:suddenStop / all | vs count | 0.938 | 0.917 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs fused | 0.938 | 0.993 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs gbdt_rcv | 0.938 | 0.994 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs lgbm | 0.938 | 0.992 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs lstm | 0.938 | 0.993 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs pampos | 0.938 | 0.907 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs rf | 0.938 | 0.993 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs vote | 0.938 | 0.922 | 0 |
| ng_urban_2_ds | dataset:suddenStop / all | vs xgb | 0.938 | 0.993 | 0 |
| ng_urban_2_v2 | drift / all | vs art | 0.810 | 0.524 | 0 |
| ng_urban_2_v2 | drift / all | vs catch | 0.810 | 0.582 | 0 |
| ng_urban_2_v2 | drift / all | vs count | 0.810 | 0.730 | 0 |
| ng_urban_2_v2 | drift / all | vs fused | 0.810 | 0.877 | 0 |
| ng_urban_2_v2 | drift / all | vs gbdt_rcv | 0.810 | 0.691 | 0 |
| ng_urban_2_v2 | drift / all | vs lgbm | 0.810 | 0.603 | 0 |
| ng_urban_2_v2 | drift / all | vs lstm | 0.810 | 0.660 | 0 |
| ng_urban_2_v2 | drift / all | vs pampos | 0.810 | 0.595 | 0 |
| ng_urban_2_v2 | drift / all | vs rf | 0.810 | 0.597 | 0 |
| ng_urban_2_v2 | drift / all | vs vote | 0.810 | 0.738 | 0 |
| ng_urban_2_v2 | drift / all | vs xgb | 0.810 | 0.599 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs art | 0.764 | 0.509 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs catch | 0.764 | 0.526 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs count | 0.764 | 0.681 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs fused | 0.764 | 0.832 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs gbdt_rcv | 0.764 | 0.648 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs lgbm | 0.764 | 0.596 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs lstm | 0.764 | 0.653 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs pampos | 0.764 | 0.572 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs rf | 0.764 | 0.592 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs vote | 0.764 | 0.686 | 0 |
| ng_urban_2_v2 | drift / drift=20 | vs xgb | 0.764 | 0.596 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs art | 0.856 | 0.539 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs catch | 0.856 | 0.638 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs count | 0.856 | 0.778 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs fused | 0.856 | 0.920 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs gbdt_rcv | 0.856 | 0.734 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs lgbm | 0.856 | 0.610 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs lstm | 0.856 | 0.668 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs pampos | 0.856 | 0.618 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs rf | 0.856 | 0.602 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs vote | 0.856 | 0.789 | 0 |
| ng_urban_2_v2 | drift / drift=50 | vs xgb | 0.856 | 0.603 | 0 |
| ng_urban_2_v2 | offset / all | vs art | 0.822 | 0.610 | 0 |
| ng_urban_2_v2 | offset / all | vs catch | 0.822 | 0.598 | 0 |
| ng_urban_2_v2 | offset / all | vs count | 0.822 | 0.771 | 0 |
| ng_urban_2_v2 | offset / all | vs fused | 0.822 | 0.820 | 0.00031 |
| ng_urban_2_v2 | offset / all | vs gbdt_rcv | 0.822 | 0.659 | 0 |
| ng_urban_2_v2 | offset / all | vs lgbm | 0.822 | 0.491 | 0 |
| ng_urban_2_v2 | offset / all | vs lstm | 0.822 | 0.503 | 0 |
| ng_urban_2_v2 | offset / all | vs pampos | 0.822 | 0.508 | 0 |
| ng_urban_2_v2 | offset / all | vs rf | 0.822 | 0.493 | 0 |
| ng_urban_2_v2 | offset / all | vs vote | 0.822 | 0.773 | 0 |
| ng_urban_2_v2 | offset / all | vs xgb | 0.822 | 0.490 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs art | 0.656 | 0.505 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs catch | 0.656 | 0.503 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs count | 0.656 | 0.607 | 0.00027 |
| ng_urban_2_v2 | offset / offset=10 | vs fused | 0.656 | 0.651 | 8.4e-05 |
| ng_urban_2_v2 | offset / offset=10 | vs gbdt_rcv | 0.656 | 0.523 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs lgbm | 0.656 | 0.497 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs lstm | 0.656 | 0.505 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs pampos | 0.656 | 0.522 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs rf | 0.656 | 0.505 | 0 |
| ng_urban_2_v2 | offset / offset=10 | vs vote | 0.656 | 0.608 | 3.1e-05 |
| ng_urban_2_v2 | offset / offset=10 | vs xgb | 0.656 | 0.495 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs art | 0.925 | 0.597 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs catch | 0.925 | 0.597 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs count | 0.925 | 0.859 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs fused | 0.925 | 0.933 | 6.4e-11 |
| ng_urban_2_v2 | offset / offset=100 | vs gbdt_rcv | 0.925 | 0.719 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs lgbm | 0.925 | 0.496 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs lstm | 0.925 | 0.506 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs pampos | 0.925 | 0.509 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs rf | 0.925 | 0.496 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs vote | 0.925 | 0.862 | 0 |
| ng_urban_2_v2 | offset / offset=100 | vs xgb | 0.925 | 0.495 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs art | 0.777 | 0.511 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs catch | 0.777 | 0.531 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs count | 0.777 | 0.695 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs fused | 0.777 | 0.765 | 0.0026 |
| ng_urban_2_v2 | offset / offset=20 | vs gbdt_rcv | 0.777 | 0.533 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs lgbm | 0.777 | 0.468 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs lstm | 0.777 | 0.513 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs pampos | 0.777 | 0.505 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs rf | 0.777 | 0.476 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs vote | 0.777 | 0.697 | 0 |
| ng_urban_2_v2 | offset / offset=20 | vs xgb | 0.777 | 0.464 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs art | 0.956 | 0.747 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs catch | 0.956 | 0.709 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs count | 0.956 | 0.920 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs fused | 0.956 | 0.962 | 3.5e-07 |
| ng_urban_2_v2 | offset / offset=200 | vs gbdt_rcv | 0.956 | 0.818 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs lgbm | 0.956 | 0.491 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs lstm | 0.956 | 0.536 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs pampos | 0.956 | 0.516 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs rf | 0.956 | 0.495 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs vote | 0.956 | 0.924 | 0 |
| ng_urban_2_v2 | offset / offset=200 | vs xgb | 0.956 | 0.490 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs art | 0.974 | 0.885 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs catch | 0.974 | 0.823 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs count | 0.974 | 0.963 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs fused | 0.974 | 0.981 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs gbdt_rcv | 0.974 | 0.898 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs lgbm | 0.974 | 0.503 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs lstm | 0.974 | 0.480 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs pampos | 0.974 | 0.493 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs rf | 0.974 | 0.504 | 0 |
| ng_urban_2_v2 | offset / offset=300 | vs vote | 0.974 | 0.966 | 1.2e-10 |
| ng_urban_2_v2 | offset / offset=300 | vs xgb | 0.974 | 0.498 | 0 |
| ng_urban_2_v2 | offset / offset=5 | vs art | 0.569 | 0.492 | 0.014 |
| ng_urban_2_v2 | offset / offset=5 | vs catch | 0.569 | 0.493 | 1.3e-05 |
| ng_urban_2_v2 | offset / offset=5 | vs count | 0.569 | 0.543 | 0.44 |
| ng_urban_2_v2 | offset / offset=5 | vs fused | 0.569 | 0.546 | 0.0023 |
| ng_urban_2_v2 | offset / offset=5 | vs gbdt_rcv | 0.569 | 0.493 | 3.3e-06 |
| ng_urban_2_v2 | offset / offset=5 | vs lgbm | 0.569 | 0.497 | 1.3e-09 |
| ng_urban_2_v2 | offset / offset=5 | vs lstm | 0.569 | 0.493 | 9.1e-08 |
| ng_urban_2_v2 | offset / offset=5 | vs pampos | 0.569 | 0.505 | 3.5e-11 |
| ng_urban_2_v2 | offset / offset=5 | vs rf | 0.569 | 0.499 | 0 |
| ng_urban_2_v2 | offset / offset=5 | vs vote | 0.569 | 0.543 | 0.4 |
| ng_urban_2_v2 | offset / offset=5 | vs xgb | 0.569 | 0.504 | 6.7e-05 |
| ng_urban_2_v2 | offset / offset=50 | vs art | 0.885 | 0.512 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs catch | 0.885 | 0.508 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs count | 0.885 | 0.792 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs fused | 0.885 | 0.885 | 0.89 |
| ng_urban_2_v2 | offset / offset=50 | vs gbdt_rcv | 0.885 | 0.609 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs lgbm | 0.885 | 0.484 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs lstm | 0.885 | 0.490 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs pampos | 0.885 | 0.507 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs rf | 0.885 | 0.479 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs vote | 0.885 | 0.796 | 0 |
| ng_urban_2_v2 | offset / offset=50 | vs xgb | 0.885 | 0.483 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs art | 0.980 | 0.199 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs catch | 0.980 | 0.226 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs count | 0.980 | 0.943 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs fused | 0.980 | 0.986 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs gbdt_rcv | 0.980 | 0.760 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs lgbm | 0.980 | 0.491 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=100 | vs vote | 0.980 | 0.947 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs art | 0.979 | 0.125 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs catch | 0.979 | 0.174 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs count | 0.979 | 0.935 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs fused | 0.979 | 0.987 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs gbdt_rcv | 0.979 | 0.813 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs lgbm | 0.979 | 0.479 | 0 |
| ng_urban_2_v2 | power / power0.5|offset=50 | vs vote | 0.979 | 0.939 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs art | 0.919 | 0.354 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs catch | 0.919 | 0.352 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs count | 0.919 | 0.862 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs fused | 0.919 | 0.930 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs gbdt_rcv | 0.919 | 0.649 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs lgbm | 0.919 | 0.497 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=100 | vs vote | 0.919 | 0.865 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs art | 0.956 | 0.233 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs catch | 0.956 | 0.251 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs count | 0.956 | 0.883 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs fused | 0.956 | 0.967 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs gbdt_rcv | 0.956 | 0.706 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs lgbm | 0.956 | 0.484 | 0 |
| ng_urban_2_v2 | power / power0.75|offset=50 | vs vote | 0.956 | 0.887 | 0 |
| ng_urban_2_v2 | replay / all | vs art | 0.872 | 0.576 | 0 |
| ng_urban_2_v2 | replay / all | vs catch | 0.872 | 0.623 | 0 |
| ng_urban_2_v2 | replay / all | vs count | 0.872 | 0.800 | 0 |
| ng_urban_2_v2 | replay / all | vs fused | 0.872 | 0.900 | 0 |
| ng_urban_2_v2 | replay / all | vs gbdt_rcv | 0.872 | 0.710 | 0 |
| ng_urban_2_v2 | replay / all | vs lgbm | 0.872 | 0.538 | 0 |
| ng_urban_2_v2 | replay / all | vs lstm | 0.872 | 0.635 | 0 |
| ng_urban_2_v2 | replay / all | vs pampos | 0.872 | 0.581 | 0 |
| ng_urban_2_v2 | replay / all | vs rf | 0.872 | 0.539 | 0 |
| ng_urban_2_v2 | replay / all | vs vote | 0.872 | 0.810 | 0 |
| ng_urban_2_v2 | replay / all | vs xgb | 0.872 | 0.539 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs art | 0.930 | 0.659 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs catch | 0.930 | 0.690 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs count | 0.930 | 0.872 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs fused | 0.930 | 0.949 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs gbdt_rcv | 0.930 | 0.789 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs lgbm | 0.930 | 0.551 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs lstm | 0.930 | 0.638 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs pampos | 0.930 | 0.574 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs rf | 0.930 | 0.554 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs vote | 0.930 | 0.881 | 0 |
| ng_urban_2_v2 | replay / replay=10 | vs xgb | 0.930 | 0.550 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs art | 0.809 | 0.521 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs catch | 0.809 | 0.574 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs count | 0.809 | 0.727 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs fused | 0.809 | 0.841 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs gbdt_rcv | 0.809 | 0.636 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs lgbm | 0.809 | 0.516 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs lstm | 0.809 | 0.615 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs pampos | 0.809 | 0.572 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs rf | 0.809 | 0.520 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs vote | 0.809 | 0.737 | 0 |
| ng_urban_2_v2 | replay / replay=2 | vs xgb | 0.809 | 0.518 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs art | 0.886 | 0.558 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs catch | 0.886 | 0.612 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs count | 0.886 | 0.809 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs fused | 0.886 | 0.916 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs gbdt_rcv | 0.886 | 0.708 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs lgbm | 0.886 | 0.538 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs lstm | 0.886 | 0.631 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs pampos | 0.886 | 0.580 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs rf | 0.886 | 0.535 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs vote | 0.886 | 0.822 | 0 |
| ng_urban_2_v2 | replay / replay=5 | vs xgb | 0.886 | 0.537 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=10 | vs art | 0.518 | 0.530 | 8.4e-06 |
| ub2_stress_v2 | stress_sigma10 / offset=10 | vs count | 0.518 | 0.493 | 0.49 |
| ub2_stress_v2 | stress_sigma10 / offset=10 | vs gbdt_rcv | 0.518 | 0.517 | 1.3e-07 |
| ub2_stress_v2 | stress_sigma10 / offset=10 | vs vote | 0.518 | 0.492 | 0.027 |
| ub2_stress_v2 | stress_sigma10 / offset=100 | vs art | 0.624 | 0.576 | 3.2e-13 |
| ub2_stress_v2 | stress_sigma10 / offset=100 | vs count | 0.624 | 0.664 | 1.8e-13 |
| ub2_stress_v2 | stress_sigma10 / offset=100 | vs gbdt_rcv | 0.624 | 0.599 | 0.0099 |
| ub2_stress_v2 | stress_sigma10 / offset=100 | vs vote | 0.624 | 0.667 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=20 | vs art | 0.502 | 0.503 | 0.34 |
| ub2_stress_v2 | stress_sigma10 / offset=20 | vs count | 0.502 | 0.512 | 0.036 |
| ub2_stress_v2 | stress_sigma10 / offset=20 | vs gbdt_rcv | 0.502 | 0.510 | 0.025 |
| ub2_stress_v2 | stress_sigma10 / offset=20 | vs vote | 0.502 | 0.518 | 0.78 |
| ub2_stress_v2 | stress_sigma10 / offset=200 | vs art | 0.764 | 0.707 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=200 | vs count | 0.764 | 0.746 | 0.26 |
| ub2_stress_v2 | stress_sigma10 / offset=200 | vs gbdt_rcv | 0.764 | 0.656 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=200 | vs vote | 0.764 | 0.734 | 2.4e-10 |
| ub2_stress_v2 | stress_sigma10 / offset=300 | vs art | 0.883 | 0.840 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=300 | vs count | 0.883 | 0.750 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=300 | vs gbdt_rcv | 0.883 | 0.722 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=300 | vs vote | 0.883 | 0.752 | 0 |
| ub2_stress_v2 | stress_sigma10 / offset=5 | vs art | 0.497 | 0.476 | 0.44 |
| ub2_stress_v2 | stress_sigma10 / offset=5 | vs count | 0.497 | 0.498 | 0.61 |
| ub2_stress_v2 | stress_sigma10 / offset=5 | vs gbdt_rcv | 0.497 | 0.486 | 0.23 |
| ub2_stress_v2 | stress_sigma10 / offset=5 | vs vote | 0.497 | 0.496 | 0.16 |
| ub2_stress_v2 | stress_sigma10 / offset=50 | vs art | 0.527 | 0.508 | 0.23 |
| ub2_stress_v2 | stress_sigma10 / offset=50 | vs count | 0.527 | 0.565 | 2.8e-13 |
| ub2_stress_v2 | stress_sigma10 / offset=50 | vs gbdt_rcv | 0.527 | 0.532 | 0.68 |
| ub2_stress_v2 | stress_sigma10 / offset=50 | vs vote | 0.527 | 0.572 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=10 | vs art | 0.495 | 0.506 | 0.45 |
| ub2_stress_v2 | stress_sigma2 / offset=10 | vs count | 0.495 | 0.500 | 0.00051 |
| ub2_stress_v2 | stress_sigma2 / offset=10 | vs gbdt_rcv | 0.495 | 0.513 | 0.00011 |
| ub2_stress_v2 | stress_sigma2 / offset=10 | vs vote | 0.495 | 0.499 | 0.015 |
| ub2_stress_v2 | stress_sigma2 / offset=100 | vs art | 0.864 | 0.574 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=100 | vs count | 0.864 | 0.815 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=100 | vs gbdt_rcv | 0.864 | 0.635 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=100 | vs vote | 0.864 | 0.813 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=20 | vs art | 0.552 | 0.507 | 0.00044 |
| ub2_stress_v2 | stress_sigma2 / offset=20 | vs count | 0.552 | 0.536 | 0.25 |
| ub2_stress_v2 | stress_sigma2 / offset=20 | vs gbdt_rcv | 0.552 | 0.506 | 5.9e-09 |
| ub2_stress_v2 | stress_sigma2 / offset=20 | vs vote | 0.552 | 0.535 | 1.4e-05 |
| ub2_stress_v2 | stress_sigma2 / offset=200 | vs art | 0.925 | 0.753 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=200 | vs count | 0.925 | 0.912 | 5.3e-07 |
| ub2_stress_v2 | stress_sigma2 / offset=200 | vs gbdt_rcv | 0.925 | 0.771 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=200 | vs vote | 0.925 | 0.910 | 3e-14 |
| ub2_stress_v2 | stress_sigma2 / offset=300 | vs art | 0.978 | 0.861 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=300 | vs count | 0.978 | 0.962 | 2.4e-15 |
| ub2_stress_v2 | stress_sigma2 / offset=300 | vs gbdt_rcv | 0.978 | 0.889 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=300 | vs vote | 0.978 | 0.964 | 7.8e-10 |
| ub2_stress_v2 | stress_sigma2 / offset=5 | vs art | 0.502 | 0.491 | 0.41 |
| ub2_stress_v2 | stress_sigma2 / offset=5 | vs count | 0.502 | 0.492 | 0.055 |
| ub2_stress_v2 | stress_sigma2 / offset=5 | vs gbdt_rcv | 0.502 | 0.487 | 0.94 |
| ub2_stress_v2 | stress_sigma2 / offset=5 | vs vote | 0.502 | 0.490 | 0.56 |
| ub2_stress_v2 | stress_sigma2 / offset=50 | vs art | 0.693 | 0.508 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=50 | vs count | 0.693 | 0.621 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=50 | vs gbdt_rcv | 0.693 | 0.543 | 0 |
| ub2_stress_v2 | stress_sigma2 / offset=50 | vs vote | 0.693 | 0.623 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=10 | vs art | 0.510 | 0.520 | 0.018 |
| ub2_stress_v2 | stress_sigma6 / offset=10 | vs count | 0.510 | 0.501 | 0.0077 |
| ub2_stress_v2 | stress_sigma6 / offset=10 | vs gbdt_rcv | 0.510 | 0.519 | 0.079 |
| ub2_stress_v2 | stress_sigma6 / offset=10 | vs vote | 0.510 | 0.501 | 0.0017 |
| ub2_stress_v2 | stress_sigma6 / offset=100 | vs art | 0.705 | 0.575 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=100 | vs count | 0.705 | 0.605 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=100 | vs gbdt_rcv | 0.705 | 0.588 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=100 | vs vote | 0.705 | 0.604 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=20 | vs art | 0.517 | 0.511 | 0.55 |
| ub2_stress_v2 | stress_sigma6 / offset=20 | vs count | 0.517 | 0.490 | 0.00019 |
| ub2_stress_v2 | stress_sigma6 / offset=20 | vs gbdt_rcv | 0.517 | 0.507 | 0.56 |
| ub2_stress_v2 | stress_sigma6 / offset=20 | vs vote | 0.517 | 0.490 | 0.0012 |
| ub2_stress_v2 | stress_sigma6 / offset=200 | vs art | 0.849 | 0.712 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=200 | vs count | 0.849 | 0.722 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=200 | vs gbdt_rcv | 0.849 | 0.659 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=200 | vs vote | 0.849 | 0.721 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=300 | vs art | 0.944 | 0.834 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=300 | vs count | 0.944 | 0.755 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=300 | vs gbdt_rcv | 0.944 | 0.760 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=300 | vs vote | 0.944 | 0.755 | 0 |
| ub2_stress_v2 | stress_sigma6 / offset=5 | vs art | 0.502 | 0.480 | 0.3 |
| ub2_stress_v2 | stress_sigma6 / offset=5 | vs count | 0.502 | 0.491 | 0.36 |
| ub2_stress_v2 | stress_sigma6 / offset=5 | vs gbdt_rcv | 0.502 | 0.486 | 0.088 |
| ub2_stress_v2 | stress_sigma6 / offset=5 | vs vote | 0.502 | 0.491 | 0.63 |
| ub2_stress_v2 | stress_sigma6 / offset=50 | vs art | 0.543 | 0.511 | 0.058 |
| ub2_stress_v2 | stress_sigma6 / offset=50 | vs count | 0.543 | 0.516 | 0.019 |
| ub2_stress_v2 | stress_sigma6 / offset=50 | vs gbdt_rcv | 0.543 | 0.526 | 0.92 |
| ub2_stress_v2 | stress_sigma6 / offset=50 | vs vote | 0.543 | 0.517 | 0.13 |