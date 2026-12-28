# Lattimer_Corridor_Ceiling: FireTwins-generated vs firemodels/fds Validation input files

## lattimer_test1_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test1_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test1_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test2_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test2_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test2_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test3_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test3_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test3_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test4_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test4_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test4_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,0.85,1     
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,0.85    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,0.99,1     
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,0.99    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test5_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test5_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test5_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test6_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test6_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test6_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test7_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test7_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test7_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test8_012mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=60,26,45 ours=288,224,184
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-2.95,-2.2,-0.65,-0.325,0,0.5625 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.0125,-0.6125,0.6125,2.1,2.1125 
    REAL    only in reference OBST WALL XB 0,0.0125,-0.6125,0.6125,0.9,2.1 
    REAL    only in reference OBST WALL XB -2.4,0,-0.6125,-0.6,1.5,2.1   
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.6125,1.5,2.1     
    REAL    only in reference OBST WALL XB -1.2,0,-0.6125,-0.6,0.9,1.5   
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.6125,0.9,1.5     
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test8_025mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=35,36,48 ours=144,112,92
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.325,-0.8875,0.0125,0,1.2 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.025,-0.625,0.625,2.1,2.125 
    REAL    only in reference OBST WALL XB 0,0.025,-0.625,0.625,0.9,2.1  
    REAL    only in reference OBST WALL XB -2.4,0,-0.625,-0.6,1.5,2.1    
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.625,1.5,2.1      
    REAL    only in reference OBST WALL XB -1.2,0,-0.625,-0.6,0.9,1.5    
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.625,0.9,1.5      
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       

## lattimer_test8_050mm.fds  -  61 real, 15 benign

    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=200 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=10,36,48 ours=72,56,46
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-3.2,-2.7,-0.875,0.925,0,2.4 ours=-0.6,3,-0.8,2,0,2.3
    REAL    only in reference MULT MESH                                  
    REAL    differs           REAC#1 PROPANE                             CO_YIELD: ref=0.005 ours=0
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.024 ours=0
    REAL    reference only    RADI                                       C_MIN=1
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference MATL CERAMIC-FIBER                         
    REAL    only in reference SURF CEILING                               
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 40 ours=GRAY
    REAL    reference only    SURF WALL                                  EMISSIVITY=0.8
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=CERAMIC-FIBER ours=CEILING BOARD
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.0254 ours=0.025
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST WALL XB -2.4,0.05,-0.65,0.65,2.1,2.15 
    REAL    only in reference OBST WALL XB 0,0.05,-0.65,0.65,0.9,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,-0.65,-0.6,1.5,2.1     
    REAL    only in reference OBST WALL XB -2.4,0,0.6,0.65,1.5,2.1       
    REAL    only in reference OBST WALL XB -1.2,0,-0.65,-0.6,0.9,1.5     
    REAL    only in reference OBST WALL XB -1.2,0,0.6,0.65,0.9,1.5       
    REAL    only in reference OBST FIRE XB -0.45,0,-0.55,0.55,1.35,1.5   
    REAL    only in reference OBST FLOOR XB -0.45,0,-0.55,0.55,0,1.35    
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference DEVC GHF_PROFILE                           
    REAL    only in reference DEVC HTC_PROFILE                           
    REAL    only in reference DEVC CHF_PROFILE                           
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in ours      MATL CEILING BOARD                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,2.4,0,1.2,2.1,2.12          
    REAL    only in ours      OBST WALL XB -0.02,0,0,1.2,0.9,2.12        
    REAL    only in ours      OBST WALL XB 0,1.2,-0.02,0,0.9,2.1         
    REAL    only in ours      OBST WALL XB 1.2,2.4,-0.02,0,1.5,2.1       
    REAL    only in ours      OBST WALL XB 0,1.2,1.2,1.22,0.9,2.1        
    REAL    only in ours      OBST WALL XB 1.2,2.4,1.2,1.22,1.5,2.1      
    REAL    only in ours      OBST WALL XB 0,0.46,0.025,1.175,1.49,1.5   
    REAL    only in ours      OBST WALL XB 0.05,0.35,0.45,0.75,0,1.49    
    REAL    only in ours      DEVC HF_0.3                                
    REAL    only in ours      DEVC TC_0.3                                
    REAL    only in ours      DEVC HF_0.9                                
    REAL    only in ours      DEVC TC_0.9                                
    REAL    only in ours      DEVC HF_1.5                                
    REAL    only in ours      DEVC TC_1.5                                
    REAL    only in ours      DEVC HF_2.1                                
    REAL    only in ours      DEVC TC_2.1                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
