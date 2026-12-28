# Backward_Facing_Step: FireTwins-generated vs firemodels/fds Validation input files

## backward_facing_step.fds  -  292 real, 8 benign

    REAL    differs           HEAD                                       CHID: ref=BACKWARD_FACING_STEP_10 ours=BACKWARD_FACING_STEP
    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=40,40,30 ours=240,40,60
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.0392,0,-0.0196,0.0196,0,0.0294 ours=-0.0392,0.196,-0.0196,0.0196,0,0.0588
    REAL    differs           TIME                                       T_END: ref=10 ours=0.5
    REAL    reference only    MISC                                       CONSTANT_SPECIFIC_HEAT_RATIO=True
    REAL    only in reference WIND#1                                     
    REAL    only in reference SURF WALL                                  
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC AIR                                   
    REAL    only in reference SURF INLET_TOP                             
    REAL    only in reference SURF INLET_MID                             
    REAL    only in reference SURF INLET_BOT                             
    REAL    only in reference VENT INLET_TOP XB -0.0392,-0.0392,-0.0196,0.0196,0.0196,0.0588 
    REAL    only in reference VENT INLET_MID XB -0.0392,-0.0392,-0.0196,0.0196,0.0147,0.0196 
    REAL    only in reference VENT INLET_BOT XB -0.0392,-0.0392,-0.0196,0.0196,0.0098,0.0147 
    REAL    only in reference VENT OPEN                                  
    REAL    only in reference VENT PERIODIC                              
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference OBST WALL XB -0.0392,0,-0.0196,0.0196,0,0.0098 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF PBX=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference DEVC U-VEL -3                              
    REAL    only in reference DEVC U-VEL 4                               
    REAL    only in reference DEVC U-VEL 6                               
    REAL    only in reference DEVC U-VEL 10                              
    REAL    only in reference DEVC U-VEL 19                              
    REAL    only in reference DEVC W-VEL -3                              
    REAL    only in reference DEVC W-VEL 4                               
    REAL    only in reference DEVC W-VEL 6                               
    REAL    only in reference DEVC W-VEL 10                              
    REAL    only in reference DEVC W-VEL 19                              
    REAL    only in reference DEVC UU -3                                 
    REAL    only in reference DEVC UU 4                                  
    REAL    only in reference DEVC UU 6                                  
    REAL    only in reference DEVC UU 10                                 
    REAL    only in reference DEVC UU 19                                 
    REAL    only in reference DEVC WW -3                                 
    REAL    only in reference DEVC WW 4                                  
    REAL    only in reference DEVC WW 6                                  
    REAL    only in reference DEVC WW 10                                 
    REAL    only in reference DEVC WW 19                                 
    REAL    only in reference DEVC UW -3                                 
    REAL    only in reference DEVC UW 4                                  
    REAL    only in reference DEVC UW 6                                  
    REAL    only in reference DEVC UW 10                                 
    REAL    only in reference DEVC UW 19                                 
    REAL    only in reference DEVC RHO                                   
    REAL    only in reference DEVC U_DZ/2                                
    REAL    only in reference DEVC U_3DZ/2                               
    REAL    only in reference DEVC U_5DZ/2                               
    REAL    only in reference DEVC NU_T                                  
    REAL    reference only    DEVC U_WALL                                STATISTICS_START=5
    REAL    differs           DEVC U_WALL                                XB: ref=0.00049,0.19551,0,0,0.00049,0.00049 ours=0,0.196,0,0,0.00049,0.00049
    REAL    only in reference DEVC U_TAU                                 
    REAL    only in reference DEVC CP                                    
    REAL    only in reference DEVC CP TEST                               
    REAL    only in reference DEVC YP                                    
    REAL    only in reference DEVC U -3                                  
    REAL    only in reference DEVC U 4                                   
    REAL    only in reference DEVC U 6                                   
    REAL    only in reference DEVC U 10                                  
    REAL    only in reference DEVC YPLUS 4                               
    REAL    only in reference DEVC YPLUS 6                               
    REAL    only in reference DEVC YPLUS 10                              
    REAL    only in reference RAMP U_PROF                                
    REAL    only in ours      DUMP                                       
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      OBST INERT XB -0.0392,0,-0.0196,0.0196,0,0.0098 
    REAL    only in ours      VENT INLET XB -0.0392,-0.0392,-0.0196,0.0196,0.0098,0.0196 
    REAL    only in ours      VENT INLET XB -0.0392,-0.0392,-0.0196,0.0196,0.0196,0.0294 
    REAL    only in ours      VENT INLET XB -0.0392,-0.0392,-0.0196,0.0196,0.0294,0.0588 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT INERT MB ZMIN                         
    REAL    only in ours      VENT MIRROR MB ZMAX                        
    REAL    only in ours      VENT PERIODIC MB YMIN                      
    REAL    only in ours      VENT PERIODIC MB YMAX                      
    REAL    only in ours      DEVC U_M3                                  
    REAL    only in ours      DEVC U_P4                                  
    REAL    only in ours      DEVC U_P6                                  
    REAL    only in ours      DEVC U_P10                                 
    REAL    only in ours      DEVC V_M3                                  
    REAL    only in ours      DEVC V_P4                                  
    REAL    only in ours      DEVC V_P6                                  
    REAL    only in ours      DEVC V_P10                                 
    REAL    only in ours      DEVC V_WALL                                
    REAL    only in ours      DEVC W_M3                                  
    REAL    only in ours      DEVC W_P4                                  
    REAL    only in ours      DEVC W_P6                                  
    REAL    only in ours      DEVC W_P10                                 
    REAL    only in ours      DEVC W_WALL                                
    REAL    only in ours      DEVC U_TAU_001                             
    REAL    only in ours      DEVC U_TAU_002                             
    REAL    only in ours      DEVC U_TAU_003                             
    REAL    only in ours      DEVC U_TAU_004                             
    REAL    only in ours      DEVC U_TAU_005                             
    REAL    only in ours      DEVC U_TAU_006                             
    REAL    only in ours      DEVC U_TAU_007                             
    REAL    only in ours      DEVC U_TAU_008                             
    REAL    only in ours      DEVC U_TAU_009                             
    REAL    only in ours      DEVC U_TAU_010                             
    REAL    only in ours      DEVC U_TAU_011                             
    REAL    only in ours      DEVC U_TAU_012                             
    REAL    only in ours      DEVC U_TAU_013                             
    REAL    only in ours      DEVC U_TAU_014                             
    REAL    only in ours      DEVC U_TAU_015                             
    REAL    only in ours      DEVC U_TAU_016                             
    REAL    only in ours      DEVC U_TAU_017                             
    REAL    only in ours      DEVC U_TAU_018                             
    REAL    only in ours      DEVC U_TAU_019                             
    REAL    only in ours      DEVC U_TAU_020                             
    REAL    only in ours      DEVC U_TAU_021                             
    REAL    only in ours      DEVC U_TAU_022                             
    REAL    only in ours      DEVC U_TAU_023                             
    REAL    only in ours      DEVC U_TAU_024                             
    REAL    only in ours      DEVC U_TAU_025                             
    REAL    only in ours      DEVC U_TAU_026                             
    REAL    only in ours      DEVC U_TAU_027                             
    REAL    only in ours      DEVC U_TAU_028                             
    REAL    only in ours      DEVC U_TAU_029                             
    REAL    only in ours      DEVC U_TAU_030                             
    REAL    only in ours      DEVC U_TAU_031                             
    REAL    only in ours      DEVC U_TAU_032                             
    REAL    only in ours      DEVC U_TAU_033                             
    REAL    only in ours      DEVC U_TAU_034                             
    REAL    only in ours      DEVC U_TAU_035                             
    REAL    only in ours      DEVC U_TAU_036                             
    REAL    only in ours      DEVC U_TAU_037                             
    REAL    only in ours      DEVC U_TAU_038                             
    REAL    only in ours      DEVC U_TAU_039                             
    REAL    only in ours      DEVC U_TAU_040                             
    REAL    only in ours      DEVC U_TAU_041                             
    REAL    only in ours      DEVC U_TAU_042                             
    REAL    only in ours      DEVC U_TAU_043                             
    REAL    only in ours      DEVC U_TAU_044                             
    REAL    only in ours      DEVC U_TAU_045                             
    REAL    only in ours      DEVC U_TAU_046                             
    REAL    only in ours      DEVC U_TAU_047                             
    REAL    only in ours      DEVC U_TAU_048                             
    REAL    only in ours      DEVC U_TAU_049                             
    REAL    only in ours      DEVC U_TAU_050                             
    REAL    only in ours      DEVC U_TAU_051                             
    REAL    only in ours      DEVC U_TAU_052                             
    REAL    only in ours      DEVC U_TAU_053                             
    REAL    only in ours      DEVC U_TAU_054                             
    REAL    only in ours      DEVC U_TAU_055                             
    REAL    only in ours      DEVC U_TAU_056                             
    REAL    only in ours      DEVC U_TAU_057                             
    REAL    only in ours      DEVC U_TAU_058                             
    REAL    only in ours      DEVC U_TAU_059                             
    REAL    only in ours      DEVC U_TAU_060                             
    REAL    only in ours      DEVC U_TAU_061                             
    REAL    only in ours      DEVC U_TAU_062                             
    REAL    only in ours      DEVC U_TAU_063                             
    REAL    only in ours      DEVC U_TAU_064                             
    REAL    only in ours      DEVC U_TAU_065                             
    REAL    only in ours      DEVC U_TAU_066                             
    REAL    only in ours      DEVC U_TAU_067                             
    REAL    only in ours      DEVC U_TAU_068                             
    REAL    only in ours      DEVC U_TAU_069                             
    REAL    only in ours      DEVC U_TAU_070                             
    REAL    only in ours      DEVC U_TAU_071                             
    REAL    only in ours      DEVC U_TAU_072                             
    REAL    only in ours      DEVC U_TAU_073                             
    REAL    only in ours      DEVC U_TAU_074                             
    REAL    only in ours      DEVC U_TAU_075                             
    REAL    only in ours      DEVC U_TAU_076                             
    REAL    only in ours      DEVC U_TAU_077                             
    REAL    only in ours      DEVC U_TAU_078                             
    REAL    only in ours      DEVC U_TAU_079                             
    REAL    only in ours      DEVC U_TAU_080                             
    REAL    only in ours      DEVC U_TAU_081                             
    REAL    only in ours      DEVC U_TAU_082                             
    REAL    only in ours      DEVC U_TAU_083                             
    REAL    only in ours      DEVC U_TAU_084                             
    REAL    only in ours      DEVC U_TAU_085                             
    REAL    only in ours      DEVC U_TAU_086                             
    REAL    only in ours      DEVC U_TAU_087                             
    REAL    only in ours      DEVC U_TAU_088                             
    REAL    only in ours      DEVC U_TAU_089                             
    REAL    only in ours      DEVC U_TAU_090                             
    REAL    only in ours      DEVC U_TAU_091                             
    REAL    only in ours      DEVC U_TAU_092                             
    REAL    only in ours      DEVC U_TAU_093                             
    REAL    only in ours      DEVC U_TAU_094                             
    REAL    only in ours      DEVC U_TAU_095                             
    REAL    only in ours      DEVC U_TAU_096                             
    REAL    only in ours      DEVC U_TAU_097                             
    REAL    only in ours      DEVC U_TAU_098                             
    REAL    only in ours      DEVC U_TAU_099                             
    REAL    only in ours      DEVC U_TAU_100                             
    REAL    only in ours      DEVC U_TAU_101                             
    REAL    only in ours      DEVC U_TAU_102                             
    REAL    only in ours      DEVC U_TAU_103                             
    REAL    only in ours      DEVC U_TAU_104                             
    REAL    only in ours      DEVC U_TAU_105                             
    REAL    only in ours      DEVC U_TAU_106                             
    REAL    only in ours      DEVC U_TAU_107                             
    REAL    only in ours      DEVC U_TAU_108                             
    REAL    only in ours      DEVC U_TAU_109                             
    REAL    only in ours      DEVC U_TAU_110                             
    REAL    only in ours      DEVC U_TAU_111                             
    REAL    only in ours      DEVC U_TAU_112                             
    REAL    only in ours      DEVC U_TAU_113                             
    REAL    only in ours      DEVC U_TAU_114                             
    REAL    only in ours      DEVC U_TAU_115                             
    REAL    only in ours      DEVC U_TAU_116                             
    REAL    only in ours      DEVC U_TAU_117                             
    REAL    only in ours      DEVC U_TAU_118                             
    REAL    only in ours      DEVC U_TAU_119                             
    REAL    only in ours      DEVC U_TAU_120                             
    REAL    only in ours      DEVC U_TAU_121                             
    REAL    only in ours      DEVC U_TAU_122                             
    REAL    only in ours      DEVC U_TAU_123                             
    REAL    only in ours      DEVC U_TAU_124                             
    REAL    only in ours      DEVC U_TAU_125                             
    REAL    only in ours      DEVC U_TAU_126                             
    REAL    only in ours      DEVC U_TAU_127                             
    REAL    only in ours      DEVC U_TAU_128                             
    REAL    only in ours      DEVC U_TAU_129                             
    REAL    only in ours      DEVC U_TAU_130                             
    REAL    only in ours      DEVC U_TAU_131                             
    REAL    only in ours      DEVC U_TAU_132                             
    REAL    only in ours      DEVC U_TAU_133                             
    REAL    only in ours      DEVC U_TAU_134                             
    REAL    only in ours      DEVC U_TAU_135                             
    REAL    only in ours      DEVC U_TAU_136                             
    REAL    only in ours      DEVC U_TAU_137                             
    REAL    only in ours      DEVC U_TAU_138                             
    REAL    only in ours      DEVC U_TAU_139                             
    REAL    only in ours      DEVC U_TAU_140                             
    REAL    only in ours      DEVC U_TAU_141                             
    REAL    only in ours      DEVC U_TAU_142                             
    REAL    only in ours      DEVC U_TAU_143                             
    REAL    only in ours      DEVC U_TAU_144                             
    REAL    only in ours      DEVC U_TAU_145                             
    REAL    only in ours      DEVC U_TAU_146                             
    REAL    only in ours      DEVC U_TAU_147                             
    REAL    only in ours      DEVC U_TAU_148                             
    REAL    only in ours      DEVC U_TAU_149                             
    REAL    only in ours      DEVC U_TAU_150                             
    REAL    only in ours      DEVC U_TAU_151                             
    REAL    only in ours      DEVC U_TAU_152                             
    REAL    only in ours      DEVC U_TAU_153                             
    REAL    only in ours      DEVC U_TAU_154                             
    REAL    only in ours      DEVC U_TAU_155                             
    REAL    only in ours      DEVC U_TAU_156                             
    REAL    only in ours      DEVC U_TAU_157                             
    REAL    only in ours      DEVC U_TAU_158                             
    REAL    only in ours      DEVC U_TAU_159                             
    REAL    only in ours      DEVC U_TAU_160                             
    REAL    only in ours      DEVC U_TAU_161                             
    REAL    only in ours      DEVC U_TAU_162                             
    REAL    only in ours      DEVC U_TAU_163                             
    REAL    only in ours      DEVC U_TAU_164                             
    REAL    only in ours      DEVC U_TAU_165                             
    REAL    only in ours      DEVC U_TAU_166                             
    REAL    only in ours      DEVC U_TAU_167                             
    REAL    only in ours      DEVC U_TAU_168                             
    REAL    only in ours      DEVC U_TAU_169                             
    REAL    only in ours      DEVC U_TAU_170                             
    REAL    only in ours      DEVC U_TAU_171                             
    REAL    only in ours      DEVC U_TAU_172                             
    REAL    only in ours      DEVC U_TAU_173                             
    REAL    only in ours      DEVC U_TAU_174                             
    REAL    only in ours      DEVC U_TAU_175                             
    REAL    only in ours      DEVC U_TAU_176                             
    REAL    only in ours      DEVC U_TAU_177                             
    REAL    only in ours      DEVC U_TAU_178                             
    REAL    only in ours      DEVC U_TAU_179                             
    REAL    only in ours      DEVC U_TAU_180                             
    REAL    only in ours      DEVC U_TAU_181                             
    REAL    only in ours      DEVC U_TAU_182                             
    REAL    only in ours      DEVC U_TAU_183                             
    REAL    only in ours      DEVC U_TAU_184                             
    REAL    only in ours      DEVC U_TAU_185                             
    REAL    only in ours      DEVC U_TAU_186                             
    REAL    only in ours      DEVC U_TAU_187                             
    REAL    only in ours      DEVC U_TAU_188                             
    REAL    only in ours      DEVC U_TAU_189                             
    REAL    only in ours      DEVC U_TAU_190                             
    REAL    only in ours      DEVC U_TAU_191                             
    REAL    only in ours      DEVC U_TAU_192                             
    REAL    only in ours      DEVC U_TAU_193                             
    REAL    only in ours      DEVC U_TAU_194                             
    REAL    only in ours      DEVC U_TAU_195                             
    REAL    only in ours      DEVC U_TAU_196                             
    REAL    only in ours      DEVC U_TAU_197                             
    REAL    only in ours      DEVC U_TAU_198                             
    REAL    only in ours      DEVC U_TAU_199                             
    REAL    only in ours      DEVC U_TAU_200                             
    benign  ours only         MESH#1                                     ID=CHANNEL
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
