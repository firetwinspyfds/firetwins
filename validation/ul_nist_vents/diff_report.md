# UL_NIST_Vents: FireTwins-generated vs firemodels/fds Validation input files

## UL_NIST_Vents_Test_1.fds  -  152 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=61,54,40 ours=78,53,36
    REAL    differs           MESH#1                                     XB: ref=0,6.1,-1.1,4.3,0,4 ours=-0.3,7.5,-0.5,4.8,0,3.6
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=3
    REAL    differs           TIME                                       T_END: ref=4500 ours=4284
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    differs           SURF BURNER                                HRRPUA: ref=1562.5 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER RAMP ours=HRR
    REAL    only in reference OBST BURNER XB 0,0.8,3.5,4.3,0,0.4         
    REAL    only in reference VENT CONCRETE FLOOR MB ZMIN                
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,0,0,2.4    
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,4.3,2.4,2.5 
    REAL    only in reference HOLE  XB 1.8,4.2,1.5,2.7,2.3,2.6           
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,1.8,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 4.2,4.3,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,1.4,1.5,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,2.7,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,3,1.4,2.8,3,3.1   
    REAL    only in reference OBST GYPSUM BOARD XB 3,4.3,1.4,2.8,3,3.1   
    REAL    only in reference DEVC CLOCK                                 
    REAL    only in reference CTRL VENT 1 CONTROL                        
    REAL    only in reference CTRL VENT 2 CONTROL                        
    REAL    only in reference HOLE  XB 4.3,5.2,-0.2,0.1,0,2.1            
    REAL    only in reference SLCF PBY=2.1 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=4.7 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC T1-TC1                                
    REAL    only in reference DEVC T1-TC2                                
    REAL    only in reference DEVC T1-TC3                                
    REAL    only in reference DEVC T1-TC4                                
    REAL    only in reference DEVC T1-TC5                                
    REAL    only in reference DEVC T1-TC6                                
    REAL    only in reference DEVC T1-TC7                                
    REAL    only in reference DEVC T1-TC8                                
    REAL    only in reference DEVC T2-TC1                                
    REAL    only in reference DEVC T2-TC2                                
    REAL    only in reference DEVC T2-TC3                                
    REAL    only in reference DEVC T2-TC4                                
    REAL    only in reference DEVC T2-TC5                                
    REAL    only in reference DEVC T2-TC6                                
    REAL    only in reference DEVC T2-TC7                                
    REAL    only in reference DEVC T2-TC8                                
    REAL    only in reference DEVC D-V1                                  
    REAL    only in reference DEVC D-V2                                  
    REAL    only in reference DEVC D-V3                                  
    REAL    only in reference DEVC D-V4                                  
    REAL    only in reference DEVC D-V5                                  
    REAL    only in reference DEVC D-V6                                  
    REAL    only in reference DEVC D-V7                                  
    REAL    only in reference DEVC D-V8                                  
    REAL    only in reference DEVC D-V9                                  
    REAL    only in reference DEVC D-V10                                 
    REAL    only in reference DEVC D-TC1                                 
    REAL    only in reference DEVC D-TC2                                 
    REAL    only in reference DEVC D-TC3                                 
    REAL    only in reference DEVC D-TC4                                 
    REAL    only in reference DEVC D-TC5                                 
    REAL    only in reference DEVC D-TC6                                 
    REAL    only in reference DEVC D-TC7                                 
    REAL    only in reference DEVC D-TC8                                 
    REAL    only in reference DEVC D-TC9                                 
    REAL    only in reference DEVC D-TC10                                
    REAL    only in reference DEVC V-V1                                  
    REAL    only in reference DEVC V-V2                                  
    REAL    only in reference DEVC V-V3                                  
    REAL    only in reference DEVC V-V4                                  
    REAL    only in reference DEVC V-V5                                  
    REAL    only in reference DEVC V-V6                                  
    REAL    only in reference DEVC V-V7                                  
    REAL    only in reference DEVC V-V8                                  
    REAL    only in reference DEVC V-V9                                  
    REAL    only in reference DEVC V-V10                                 
    REAL    only in reference DEVC V-TC1                                 
    REAL    only in reference DEVC V-TC2                                 
    REAL    only in reference DEVC V-TC3                                 
    REAL    only in reference DEVC V-TC4                                 
    REAL    only in reference DEVC V-TC5                                 
    REAL    only in reference DEVC V-TC6                                 
    REAL    only in reference DEVC V-TC7                                 
    REAL    only in reference DEVC V-TC8                                 
    REAL    only in reference DEVC V-TC9                                 
    REAL    only in reference DEVC V-TC10                                
    REAL    only in reference RAMP BURNER RAMP                           
    REAL    only in reference RAMP VENT 1 OPENER                         
    REAL    only in reference RAMP VENT 2 OPENER                         
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,0,0               
    REAL    only in ours      OBST WALL XB 0,6.1,0,0,0,2.4               
    REAL    only in ours      OBST WALL XB 0,6.1,4.3,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,0,0,4.3,0,2.4               
    REAL    only in ours      OBST WALL XB 6.1,6.1,0,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,2.4,2.4           
    REAL    only in ours      OBST BURNER XB 0,0.76,0.76,1.52,0,0.39     
    REAL    only in ours      OBST WALL XB 1.7,3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,1.7,1.5,2.8,2.4,2.95      
    REAL    only in ours      OBST WALL XB 3,3,1.5,2.8,2.4,2.95          
    REAL    only in ours      OBST WALL XB 3,4.3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 3,4.3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 4.3,4.3,1.5,2.8,2.4,2.95      
    REAL    only in ours      HOLE  XB 6.09,6.11,0.9,1.8,0,2.1           
    REAL    only in ours      HOLE  XB 1.7,3,1.5,2.8,2.39,2.41           
    REAL    only in ours      HOLE  XB 3,4.3,1.5,2.8,2.39,2.41           
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC AFTER_1_0                             
    REAL    only in ours      DEVC BEFORE_1_0                            
    REAL    only in ours      DEVC AFTER_1_1                             
    REAL    only in ours      DEVC BEFORE_1_1                            
    REAL    only in ours      DEVC AFTER_1_2                             
    REAL    only in ours      DEVC BEFORE_1_2                            
    REAL    only in ours      DEVC AFTER_2_0                             
    REAL    only in ours      DEVC BEFORE_2_0                            
    REAL    only in ours      DEVC AFTER_2_1                             
    REAL    only in ours      DEVC BEFORE_2_1                            
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      CTRL OPEN_1_0                              
    REAL    only in ours      CTRL OPEN_1_1                              
    REAL    only in ours      CTRL OPEN_1_2                              
    REAL    only in ours      CTRL OPEN_1                                
    REAL    only in ours      CTRL OPEN_2_0                              
    REAL    only in ours      CTRL OPEN_2_1                              
    REAL    only in ours      CTRL OPEN_2                                
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## UL_NIST_Vents_Test_2.fds  -  143 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=61,54,40 ours=78,53,36
    REAL    differs           MESH#1                                     XB: ref=0,6.1,-1.1,4.3,0,4 ours=-0.3,7.5,-0.5,4.8,0,3.6
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=3
    REAL    differs           TIME                                       T_END: ref=1800 ours=931
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    differs           SURF BURNER                                HRRPUA: ref=1562.5 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER RAMP ours=HRR
    REAL    only in reference OBST BURNER XB 0,0.8,3.5,4.3,0,0.4         
    REAL    only in reference VENT CONCRETE FLOOR MB ZMIN                
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,0,0,2.4    
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,4.3,2.4,2.5 
    REAL    only in reference HOLE  XB 1.8,4.2,1.5,2.7,2.3,2.6           
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,1.8,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 4.2,4.3,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,1.4,1.5,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,2.7,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,3,1.4,2.8,3,3.1   
    REAL    only in reference OBST GYPSUM BOARD XB 3,4.3,1.4,2.8,3,3.1   
    REAL    only in reference DEVC CLOCK                                 
    REAL    only in reference CTRL VENT 1 CONTROL                        
    REAL    only in reference CTRL VENT 2 CONTROL                        
    REAL    only in reference HOLE  XB 4.3,5.2,-0.2,0.1,0,2.1            
    REAL    only in reference SLCF PBY=2.1 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=4.7 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC T1-TC1                                
    REAL    only in reference DEVC T1-TC2                                
    REAL    only in reference DEVC T1-TC3                                
    REAL    only in reference DEVC T1-TC4                                
    REAL    only in reference DEVC T1-TC5                                
    REAL    only in reference DEVC T1-TC6                                
    REAL    only in reference DEVC T1-TC7                                
    REAL    only in reference DEVC T1-TC8                                
    REAL    only in reference DEVC T2-TC1                                
    REAL    only in reference DEVC T2-TC2                                
    REAL    only in reference DEVC T2-TC3                                
    REAL    only in reference DEVC T2-TC4                                
    REAL    only in reference DEVC T2-TC5                                
    REAL    only in reference DEVC T2-TC6                                
    REAL    only in reference DEVC T2-TC7                                
    REAL    only in reference DEVC T2-TC8                                
    REAL    only in reference DEVC D-V1                                  
    REAL    only in reference DEVC D-V2                                  
    REAL    only in reference DEVC D-V3                                  
    REAL    only in reference DEVC D-V4                                  
    REAL    only in reference DEVC D-V5                                  
    REAL    only in reference DEVC D-V6                                  
    REAL    only in reference DEVC D-V7                                  
    REAL    only in reference DEVC D-V8                                  
    REAL    only in reference DEVC D-V9                                  
    REAL    only in reference DEVC D-V10                                 
    REAL    only in reference DEVC D-TC1                                 
    REAL    only in reference DEVC D-TC2                                 
    REAL    only in reference DEVC D-TC3                                 
    REAL    only in reference DEVC D-TC4                                 
    REAL    only in reference DEVC D-TC5                                 
    REAL    only in reference DEVC D-TC6                                 
    REAL    only in reference DEVC D-TC7                                 
    REAL    only in reference DEVC D-TC8                                 
    REAL    only in reference DEVC D-TC9                                 
    REAL    only in reference DEVC D-TC10                                
    REAL    only in reference DEVC V-V1                                  
    REAL    only in reference DEVC V-V2                                  
    REAL    only in reference DEVC V-V3                                  
    REAL    only in reference DEVC V-V4                                  
    REAL    only in reference DEVC V-V5                                  
    REAL    only in reference DEVC V-V6                                  
    REAL    only in reference DEVC V-V7                                  
    REAL    only in reference DEVC V-V8                                  
    REAL    only in reference DEVC V-V9                                  
    REAL    only in reference DEVC V-V10                                 
    REAL    only in reference DEVC V-TC1                                 
    REAL    only in reference DEVC V-TC2                                 
    REAL    only in reference DEVC V-TC3                                 
    REAL    only in reference DEVC V-TC4                                 
    REAL    only in reference DEVC V-TC5                                 
    REAL    only in reference DEVC V-TC6                                 
    REAL    only in reference DEVC V-TC7                                 
    REAL    only in reference DEVC V-TC8                                 
    REAL    only in reference DEVC V-TC9                                 
    REAL    only in reference DEVC V-TC10                                
    REAL    only in reference RAMP BURNER RAMP                           
    REAL    only in reference RAMP VENT 1 OPENER                         
    REAL    only in reference RAMP VENT 2 OPENER                         
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,0,0               
    REAL    only in ours      OBST WALL XB 0,6.1,0,0,0,2.4               
    REAL    only in ours      OBST WALL XB 0,6.1,4.3,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,0,0,4.3,0,2.4               
    REAL    only in ours      OBST WALL XB 6.1,6.1,0,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,2.4,2.4           
    REAL    only in ours      OBST BURNER XB 0,0.76,0.76,1.52,0,0.39     
    REAL    only in ours      OBST WALL XB 1.7,3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,1.7,1.5,2.8,2.4,2.95      
    REAL    only in ours      OBST WALL XB 3,3,1.5,2.8,2.4,2.95          
    REAL    only in ours      OBST WALL XB 3,4.3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 3,4.3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 4.3,4.3,1.5,2.8,2.4,2.95      
    REAL    only in ours      HOLE  XB 6.09,6.11,0.9,1.8,0,2.1           
    REAL    only in ours      HOLE  XB 1.7,3,1.5,2.8,2.39,2.41           
    REAL    only in ours      HOLE  XB 3,4.3,1.5,2.8,2.39,2.41           
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC AFTER_1_0                             
    REAL    only in ours      DEVC BEFORE_1_0                            
    REAL    only in ours      DEVC AFTER_2_0                             
    REAL    only in ours      DEVC BEFORE_2_0                            
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      CTRL OPEN_1_0                              
    REAL    only in ours      CTRL OPEN_1                                
    REAL    only in ours      CTRL OPEN_2_0                              
    REAL    only in ours      CTRL OPEN_2                                
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## UL_NIST_Vents_Test_3.fds  -  149 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=61,54,40 ours=78,53,36
    REAL    differs           MESH#1                                     XB: ref=0,6.1,-1.1,4.3,0,4 ours=-0.3,7.5,-0.5,4.8,0,3.6
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=3
    REAL    differs           TIME                                       T_END: ref=2400 ours=2233
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    differs           SURF BURNER                                HRRPUA: ref=1562.5 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER RAMP ours=HRR
    REAL    only in reference OBST BURNER XB 0,0.8,3.5,4.3,0,0.4         
    REAL    only in reference VENT CONCRETE FLOOR MB ZMIN                
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,0,0,2.4    
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,4.3,2.4,2.5 
    REAL    only in reference HOLE  XB 1.8,4.2,1.5,2.7,2.3,2.6           
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,1.8,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 4.2,4.3,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,1.4,1.5,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,2.7,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,3,1.4,2.8,3,3.1   
    REAL    only in reference OBST GYPSUM BOARD XB 3,4.3,1.4,2.8,3,3.1   
    REAL    only in reference DEVC CLOCK                                 
    REAL    only in reference CTRL VENT 1 CONTROL                        
    REAL    only in reference CTRL VENT 2 CONTROL                        
    REAL    only in reference HOLE  XB 4.3,5.2,-0.2,0.1,0,2.1            
    REAL    only in reference SLCF PBY=2.1 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=4.7 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC T1-TC1                                
    REAL    only in reference DEVC T1-TC2                                
    REAL    only in reference DEVC T1-TC3                                
    REAL    only in reference DEVC T1-TC4                                
    REAL    only in reference DEVC T1-TC5                                
    REAL    only in reference DEVC T1-TC6                                
    REAL    only in reference DEVC T1-TC7                                
    REAL    only in reference DEVC T1-TC8                                
    REAL    only in reference DEVC T2-TC1                                
    REAL    only in reference DEVC T2-TC2                                
    REAL    only in reference DEVC T2-TC3                                
    REAL    only in reference DEVC T2-TC4                                
    REAL    only in reference DEVC T2-TC5                                
    REAL    only in reference DEVC T2-TC6                                
    REAL    only in reference DEVC T2-TC7                                
    REAL    only in reference DEVC T2-TC8                                
    REAL    only in reference DEVC D-V1                                  
    REAL    only in reference DEVC D-V2                                  
    REAL    only in reference DEVC D-V3                                  
    REAL    only in reference DEVC D-V4                                  
    REAL    only in reference DEVC D-V5                                  
    REAL    only in reference DEVC D-V6                                  
    REAL    only in reference DEVC D-V7                                  
    REAL    only in reference DEVC D-V8                                  
    REAL    only in reference DEVC D-V9                                  
    REAL    only in reference DEVC D-V10                                 
    REAL    only in reference DEVC D-TC1                                 
    REAL    only in reference DEVC D-TC2                                 
    REAL    only in reference DEVC D-TC3                                 
    REAL    only in reference DEVC D-TC4                                 
    REAL    only in reference DEVC D-TC5                                 
    REAL    only in reference DEVC D-TC6                                 
    REAL    only in reference DEVC D-TC7                                 
    REAL    only in reference DEVC D-TC8                                 
    REAL    only in reference DEVC D-TC9                                 
    REAL    only in reference DEVC D-TC10                                
    REAL    only in reference DEVC V-V1                                  
    REAL    only in reference DEVC V-V2                                  
    REAL    only in reference DEVC V-V3                                  
    REAL    only in reference DEVC V-V4                                  
    REAL    only in reference DEVC V-V5                                  
    REAL    only in reference DEVC V-V6                                  
    REAL    only in reference DEVC V-V7                                  
    REAL    only in reference DEVC V-V8                                  
    REAL    only in reference DEVC V-V9                                  
    REAL    only in reference DEVC V-V10                                 
    REAL    only in reference DEVC V-TC1                                 
    REAL    only in reference DEVC V-TC2                                 
    REAL    only in reference DEVC V-TC3                                 
    REAL    only in reference DEVC V-TC4                                 
    REAL    only in reference DEVC V-TC5                                 
    REAL    only in reference DEVC V-TC6                                 
    REAL    only in reference DEVC V-TC7                                 
    REAL    only in reference DEVC V-TC8                                 
    REAL    only in reference DEVC V-TC9                                 
    REAL    only in reference DEVC V-TC10                                
    REAL    only in reference RAMP BURNER RAMP                           
    REAL    only in reference RAMP VENT 1 OPENER                         
    REAL    only in reference RAMP VENT 2 OPENER                         
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,0,0               
    REAL    only in ours      OBST WALL XB 0,6.1,0,0,0,2.4               
    REAL    only in ours      OBST WALL XB 0,6.1,4.3,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,0,0,4.3,0,2.4               
    REAL    only in ours      OBST WALL XB 6.1,6.1,0,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,2.4,2.4           
    REAL    only in ours      OBST BURNER XB 0,0.76,0.76,1.52,0,0.39     
    REAL    only in ours      OBST WALL XB 1.7,3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,1.7,1.5,2.8,2.4,2.95      
    REAL    only in ours      OBST WALL XB 3,3,1.5,2.8,2.4,2.95          
    REAL    only in ours      OBST WALL XB 3,4.3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 3,4.3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 4.3,4.3,1.5,2.8,2.4,2.95      
    REAL    only in ours      HOLE  XB 6.09,6.11,0.9,1.8,0,2.1           
    REAL    only in ours      HOLE  XB 1.7,3,1.5,2.8,2.39,2.41           
    REAL    only in ours      HOLE  XB 3,4.3,1.5,2.8,2.39,2.41           
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC AFTER_1_0                             
    REAL    only in ours      DEVC BEFORE_1_0                            
    REAL    only in ours      DEVC AFTER_1_1                             
    REAL    only in ours      DEVC BEFORE_1_1                            
    REAL    only in ours      DEVC AFTER_2_0                             
    REAL    only in ours      DEVC BEFORE_2_0                            
    REAL    only in ours      DEVC AFTER_2_1                             
    REAL    only in ours      DEVC BEFORE_2_1                            
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      CTRL OPEN_1_0                              
    REAL    only in ours      CTRL OPEN_1_1                              
    REAL    only in ours      CTRL OPEN_1                                
    REAL    only in ours      CTRL OPEN_2_0                              
    REAL    only in ours      CTRL OPEN_2_1                              
    REAL    only in ours      CTRL OPEN_2                                
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## UL_NIST_Vents_Test_4.fds  -  155 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=61,54,40 ours=78,53,36
    REAL    differs           MESH#1                                     XB: ref=0,6.1,-1.1,4.3,0,4 ours=-0.3,7.5,-0.5,4.8,0,3.6
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=3
    REAL    differs           TIME                                       T_END: ref=4800 ours=4035
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference MATL GYPSUM                                
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    differs           SURF BURNER                                HRRPUA: ref=1562.5 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER RAMP ours=HRR
    REAL    only in reference OBST BURNER XB 0,0.8,3.5,4.3,0,0.4         
    REAL    only in reference VENT CONCRETE FLOOR MB ZMIN                
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,0,0,2.4    
    REAL    only in reference OBST GYPSUM BOARD XB 0,6.1,-0.1,4.3,2.4,2.5 
    REAL    only in reference HOLE  XB 1.8,4.2,1.5,2.7,2.3,2.6           
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,1.8,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 4.2,4.3,1.4,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,1.4,1.5,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.8,4.2,2.7,2.8,2.5,3 
    REAL    only in reference OBST GYPSUM BOARD XB 1.7,3,1.4,2.8,3,3.1   
    REAL    only in reference OBST GYPSUM BOARD XB 3,4.3,1.4,2.8,3,3.1   
    REAL    only in reference DEVC CLOCK                                 
    REAL    only in reference CTRL VENT 1 CONTROL                        
    REAL    only in reference CTRL VENT 2 CONTROL                        
    REAL    only in reference HOLE  XB 4.3,5.2,-0.2,0.1,0,2.1            
    REAL    only in reference SLCF PBY=2.1 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=4.7 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC T1-TC1                                
    REAL    only in reference DEVC T1-TC2                                
    REAL    only in reference DEVC T1-TC3                                
    REAL    only in reference DEVC T1-TC4                                
    REAL    only in reference DEVC T1-TC5                                
    REAL    only in reference DEVC T1-TC6                                
    REAL    only in reference DEVC T1-TC7                                
    REAL    only in reference DEVC T1-TC8                                
    REAL    only in reference DEVC T2-TC1                                
    REAL    only in reference DEVC T2-TC2                                
    REAL    only in reference DEVC T2-TC3                                
    REAL    only in reference DEVC T2-TC4                                
    REAL    only in reference DEVC T2-TC5                                
    REAL    only in reference DEVC T2-TC6                                
    REAL    only in reference DEVC T2-TC7                                
    REAL    only in reference DEVC T2-TC8                                
    REAL    only in reference DEVC D-V1                                  
    REAL    only in reference DEVC D-V2                                  
    REAL    only in reference DEVC D-V3                                  
    REAL    only in reference DEVC D-V4                                  
    REAL    only in reference DEVC D-V5                                  
    REAL    only in reference DEVC D-V6                                  
    REAL    only in reference DEVC D-V7                                  
    REAL    only in reference DEVC D-V8                                  
    REAL    only in reference DEVC D-V9                                  
    REAL    only in reference DEVC D-V10                                 
    REAL    only in reference DEVC D-TC1                                 
    REAL    only in reference DEVC D-TC2                                 
    REAL    only in reference DEVC D-TC3                                 
    REAL    only in reference DEVC D-TC4                                 
    REAL    only in reference DEVC D-TC5                                 
    REAL    only in reference DEVC D-TC6                                 
    REAL    only in reference DEVC D-TC7                                 
    REAL    only in reference DEVC D-TC8                                 
    REAL    only in reference DEVC D-TC9                                 
    REAL    only in reference DEVC D-TC10                                
    REAL    only in reference DEVC V-V1                                  
    REAL    only in reference DEVC V-V2                                  
    REAL    only in reference DEVC V-V3                                  
    REAL    only in reference DEVC V-V4                                  
    REAL    only in reference DEVC V-V5                                  
    REAL    only in reference DEVC V-V6                                  
    REAL    only in reference DEVC V-V7                                  
    REAL    only in reference DEVC V-V8                                  
    REAL    only in reference DEVC V-V9                                  
    REAL    only in reference DEVC V-V10                                 
    REAL    only in reference DEVC V-TC1                                 
    REAL    only in reference DEVC V-TC2                                 
    REAL    only in reference DEVC V-TC3                                 
    REAL    only in reference DEVC V-TC4                                 
    REAL    only in reference DEVC V-TC5                                 
    REAL    only in reference DEVC V-TC6                                 
    REAL    only in reference DEVC V-TC7                                 
    REAL    only in reference DEVC V-TC8                                 
    REAL    only in reference DEVC V-TC9                                 
    REAL    only in reference DEVC V-TC10                                
    REAL    only in reference RAMP BURNER RAMP                           
    REAL    only in reference RAMP VENT 1 OPENER                         
    REAL    only in reference RAMP VENT 2 OPENER                         
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,0,0               
    REAL    only in ours      OBST WALL XB 0,6.1,0,0,0,2.4               
    REAL    only in ours      OBST WALL XB 0,6.1,4.3,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,0,0,4.3,0,2.4               
    REAL    only in ours      OBST WALL XB 6.1,6.1,0,4.3,0,2.4           
    REAL    only in ours      OBST WALL XB 0,6.1,0,4.3,2.4,2.4           
    REAL    only in ours      OBST BURNER XB 0,0.76,0.76,1.52,0,0.39     
    REAL    only in ours      OBST WALL XB 1.7,3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 1.7,1.7,1.5,2.8,2.4,2.95      
    REAL    only in ours      OBST WALL XB 3,3,1.5,2.8,2.4,2.95          
    REAL    only in ours      OBST WALL XB 3,4.3,1.5,1.5,2.4,2.95        
    REAL    only in ours      OBST WALL XB 3,4.3,2.8,2.8,2.4,2.95        
    REAL    only in ours      OBST WALL XB 4.3,4.3,1.5,2.8,2.4,2.95      
    REAL    only in ours      HOLE  XB 6.09,6.11,0.9,1.8,0,2.1           
    REAL    only in ours      HOLE  XB 1.7,3,1.5,2.8,2.39,2.41           
    REAL    only in ours      HOLE  XB 3,4.3,1.5,2.8,2.39,2.41           
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      DEVC AFTER_1_0                             
    REAL    only in ours      DEVC BEFORE_1_0                            
    REAL    only in ours      DEVC AFTER_1_1                             
    REAL    only in ours      DEVC BEFORE_1_1                            
    REAL    only in ours      DEVC AFTER_1_2                             
    REAL    only in ours      DEVC BEFORE_1_2                            
    REAL    only in ours      DEVC AFTER_2_0                             
    REAL    only in ours      DEVC BEFORE_2_0                            
    REAL    only in ours      DEVC AFTER_2_1                             
    REAL    only in ours      DEVC BEFORE_2_1                            
    REAL    only in ours      DEVC AFTER_2_2                             
    REAL    only in ours      DEVC BEFORE_2_2                            
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      CTRL OPEN_1_0                              
    REAL    only in ours      CTRL OPEN_1_1                              
    REAL    only in ours      CTRL OPEN_1_2                              
    REAL    only in ours      CTRL OPEN_1                                
    REAL    only in ours      CTRL OPEN_2_0                              
    REAL    only in ours      CTRL OPEN_2_1                              
    REAL    only in ours      CTRL OPEN_2_2                              
    REAL    only in ours      CTRL OPEN_2                                
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
