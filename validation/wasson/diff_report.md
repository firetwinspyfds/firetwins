# Wasson_Impinging_Plumes: FireTwins-generated vs firemodels/fds Validation input files

## wasson_test1_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,118
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,1.42
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,1.12,1.16 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,1.12,1.145 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test2_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,91
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,1.09
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,0.79,0.85 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,0.79,0.815 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test3_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,78
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,0.94
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,0.64,0.7  
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,0.64,0.665 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test3_25mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=15,15,16 ours=72,72,38
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,0.94
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.61,0.61,-0.61,0.61,0.64,0.7 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,0.64,0.665 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test3_50mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=12,12,16 ours=36,36,19
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.3,-0.9,-0.3,0,0.8 ours=-0.9,0.9,-0.9,0.9,0,0.94
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.61,0.61,-0.61,0.61,0.64,0.7 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,0.64,0.665 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test4_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,144
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,1.73
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,1.43,1.48 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,1.43,1.455 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test5_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,108
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,1.3
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,1,1.05    
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,1,1.025    
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       

## wasson_test6_12mm.fds  -  35 real, 13 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=500 ours=60
    REAL    differs           MESH#1                                     IJK: ref=30,30,32 ours=150,150,91
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.9,-0.54,-0.9,-0.54,0,0.4 ours=-0.9,0.9,-0.9,0.9,0,1.09
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL GYPSUM                                
    REAL    differs           REAC#1 PROPANE                             RADIATIVE_FRACTION: ref=0.29 ours=0.35
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference SURF GYPSUM                                
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST GYPSUM XB -0.6,0.6,-0.6,0.6,0.79,0.84 
    REAL    only in reference OBST FIRE XB -0.15,0.15,-0.15,0.15,0,0.15  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      MATL CEILING_BOARD                         
    REAL    only in ours      SURF CEILING                               
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST BURNER XB -0.15,0.15,-0.15,0.15,0,0.15 
    REAL    only in ours      OBST INERT XB -0.6,0.6,-0.6,0.6,0.79,0.815 
    REAL    only in ours      DEVC HEAT_FLUX                             
    REAL    only in ours      DEVC GAS_TEMP                              
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
