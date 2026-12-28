# SP_AST: FireTwins-generated vs firemodels/fds Validation input files

## SP_Room_A1.fds  -  139 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=4200 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST LIGHT CONCRETE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST LIGHT CONCRETE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.89,-0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,0.4,0.5 
    REAL    only in reference SURF LIGHT CONCRETE                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    only in reference MATL SIPOREX                               
    REAL    only in reference MATL WATER                                 
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC TC-RW-25-U                            
    REAL    only in reference DEVC TC-RW-50-U                            
    REAL    only in reference DEVC TC-RW-75-U                            
    REAL    only in reference DEVC TC-RW-25-L                            
    REAL    only in reference DEVC TC-RW-50-L                            
    REAL    only in reference DEVC TC-RW-75-L                            
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-BA-L                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-LW-FR-L                            
    REAL    only in reference DEVC PT-LW-CE                              
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-L                             
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-L                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-RI-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference DEVC PT-FW-RI-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-400                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_A2.fds  -  138 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=4200 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST LIGHT CONCRETE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST LIGHT CONCRETE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.89,-0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,0.4,0.5 
    REAL    only in reference SURF LIGHT CONCRETE                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    only in reference MATL SIPOREX                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC TC-RW-25-U                            
    REAL    only in reference DEVC TC-RW-50-U                            
    REAL    only in reference DEVC TC-RW-75-U                            
    REAL    only in reference DEVC TC-RW-25-L                            
    REAL    only in reference DEVC TC-RW-50-L                            
    REAL    only in reference DEVC TC-RW-75-L                            
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-BA-L                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-LW-FR-L                            
    REAL    only in reference DEVC PT-LW-CE                              
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-L                             
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-L                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-RI-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference DEVC PT-FW-RI-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-400                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_A3.fds  -  138 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=2160 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 0,0.3,-0.15,0.15,0,0.2      
    REAL    only in reference OBST STEEL PLATE XB 0,0,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 0.3,0.3,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 0,0.3,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 0,0.3,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST LIGHT CONCRETE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST LIGHT CONCRETE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.89,-0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,0.4,0.5 
    REAL    only in reference SURF LIGHT CONCRETE                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    only in reference MATL SIPOREX                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC TC-RW-25-U                            
    REAL    only in reference DEVC TC-RW-50-U                            
    REAL    only in reference DEVC TC-RW-75-U                            
    REAL    only in reference DEVC TC-RW-25-L                            
    REAL    only in reference DEVC TC-RW-50-L                            
    REAL    only in reference DEVC TC-RW-75-L                            
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-BA-L                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-LW-FR-L                            
    REAL    only in reference DEVC PT-LW-CE                              
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-L                             
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-L                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-RI-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference DEVC PT-FW-RI-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-400                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 2.4,2.7,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 2.4,2.7,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_A4.fds  -  138 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=4800 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST LIGHT CONCRETE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST LIGHT CONCRETE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.89,-0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,0.4,0.5 
    REAL    only in reference SURF LIGHT CONCRETE                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    only in reference MATL SIPOREX                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC TC-RW-25-U                            
    REAL    only in reference DEVC TC-RW-50-U                            
    REAL    only in reference DEVC TC-RW-75-U                            
    REAL    only in reference DEVC TC-RW-25-L                            
    REAL    only in reference DEVC TC-RW-50-L                            
    REAL    only in reference DEVC TC-RW-75-L                            
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-BA-L                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-LW-FR-L                            
    REAL    only in reference DEVC PT-LW-CE                              
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-L                             
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-L                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-RI-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference DEVC PT-FW-RI-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-400                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_A5.fds  -  138 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=4200 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST LIGHT CONCRETE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST LIGHT CONCRETE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.89,-0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,0.4,0.5,0.4,0.5 
    REAL    only in reference SURF LIGHT CONCRETE                        
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    only in reference MATL SIPOREX                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC TC-RW-25-U                            
    REAL    only in reference DEVC TC-RW-50-U                            
    REAL    only in reference DEVC TC-RW-75-U                            
    REAL    only in reference DEVC TC-RW-25-L                            
    REAL    only in reference DEVC TC-RW-50-L                            
    REAL    only in reference DEVC TC-RW-75-L                            
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-BA-L                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-LW-FR-L                            
    REAL    only in reference DEVC PT-LW-CE                              
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-L                             
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-L                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-RI-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference DEVC PT-FW-RI-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-400                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_B1.fds  -  137 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1600 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST INSULATION-STEEL XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF INSULATION-STEEL                      
    REAL    only in reference SURF STEEL-INSULATION                      
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_B2.fds  -  137 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=900 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST INSULATION-STEEL XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF INSULATION-STEEL                      
    REAL    only in reference SURF STEEL-INSULATION                      
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_C1.fds  -  135 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_C2.fds  -  135 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_C3.fds  -  135 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=2000 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_D1.fds  -  137 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=2200 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL-INSULATION XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF INSULATION-STEEL                      
    REAL    only in reference SURF STEEL-INSULATION                      
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## SP_Room_D2.fds  -  137 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=72,36,40 ours=53,38,28
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-0.9,0.9,0,2 ours=-1.5,3.8,-1,2.8,0,2.8
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=3000 ours=1200
    REAL    differs           REAC#1 PROPANE                             SOOT_YIELD: ref=0.015 ours=0
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FIRE ours=HRR
    REAL    reference only    SURF BURNER                                TMP_FRONT=300
    REAL    only in reference OBST BURNER XB 1.2,1.5,-0.15,0.15,0,0.2    
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.2,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.5,1.5,-0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,-0.15,-0.15,0.2,0.4 
    REAL    only in reference OBST STEEL PLATE XB 1.2,1.5,0.15,0.15,0.2,0.4 
    REAL    only in reference OBST STEEL-INSULATION XB 2.7,2.8,-0.9,0.9,0,1.8 
    REAL    only in reference HOLE  XB 2.69,2.81,-0.3,0.3,0,1.5          
    REAL    only in reference OBST STEEL PLATE XB 0,2.8,-0.9,0.9,1.8,1.9 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.89,0.89,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,0.89,0.89,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.89,-0.89,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,-0.5,-0.4,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 1.3,1.4,-0.05,0.05,1.79,1.79 
    REAL    only in reference OBST PLATE FRONT XB 0.6,0.7,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 2,2.1,0.4,0.5,0.01,0.01 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,-0.05,0.05,0.85,0.95 
    REAL    only in reference OBST PLATE FRONT XB 0.01,0.01,0.4,0.5,0.4,0.5 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,1.3,1.4 
    REAL    only in reference OBST PLATE FRONT XB 2.69,2.69,-0.5,-0.4,0.4,0.5 
    REAL    only in reference SURF STEEL PLATE                           
    REAL    only in reference SURF INSULATION-STEEL                      
    REAL    only in reference SURF STEEL-INSULATION                      
    REAL    only in reference SURF PLATE FRONT                           
    REAL    only in reference SURF PLATE BACK                            
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN XB 2.8,3.6,-0.9,-0.9,0,2         
    REAL    only in reference VENT OPEN XB 2.8,3.6,0.9,0.9,0,2           
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    only in reference MATL STONE WOOL                            
    REAL    only in reference MATL INCONEL                               
    REAL    differs           MATL INSULATION                            CONDUCTIVITY: ref=0.1 ours=0.05
    REAL    differs           MATL INSULATION                            DENSITY: ref=280 ours=128
    REAL    differs           MATL INSULATION                            SPECIFIC_HEAT: ref=1 ours=0.9
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC PT-RW-BA-U                            
    REAL    only in reference DEVC PT-RW-BA-L                            
    REAL    only in reference DEVC PT-RW-FR-U                            
    REAL    only in reference DEVC PT-RW-FR-L                            
    REAL    only in reference DEVC PT-RW-CE                              
    REAL    only in reference DEVC TC-RW-BA-U                            
    REAL    only in reference DEVC TC-RW-BA-L                            
    REAL    only in reference DEVC TC-RW-FR-U                            
    REAL    only in reference DEVC TC-RW-FR-L                            
    REAL    only in reference DEVC TC-RW-CE                              
    REAL    only in reference DEVC PT-LW-BA-U                            
    REAL    only in reference DEVC PT-LW-FR-U                            
    REAL    only in reference DEVC PT-C-BA-L                             
    REAL    only in reference DEVC PT-C-BA-R                             
    REAL    only in reference DEVC PT-C-FR-L                             
    REAL    only in reference DEVC PT-C-FR-R                             
    REAL    only in reference DEVC PT-C-CE                               
    REAL    only in reference DEVC PT-F-BA-R                             
    REAL    only in reference DEVC PT-F-FR-R                             
    REAL    only in reference DEVC PT-BW-U                               
    REAL    only in reference DEVC PT-BW-M                               
    REAL    only in reference DEVC PT-BW-L                               
    REAL    only in reference DEVC PT-FW-LE-U                            
    REAL    only in reference DEVC PT-FW-LE-L                            
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC TC-DOOR-1490                          
    REAL    only in reference DEVC TC-DOOR-1350                          
    REAL    only in reference DEVC TC-DOOR-1200                          
    REAL    only in reference DEVC TC-DOOR-1050                          
    REAL    only in reference DEVC TC-DOOR-0900                          
    REAL    only in reference DEVC TC-DOOR-0600                          
    REAL    only in reference DEVC TC-DOOR-0300                          
    REAL    only in reference DEVC TC-DOOR-0010                          
    REAL    only in reference DEVC TC-FRONT-0010                         
    REAL    only in reference DEVC TC-FRONT-0300                         
    REAL    only in reference DEVC TC-FRONT-0600                         
    REAL    only in reference DEVC TC-FRONT-0900                         
    REAL    only in reference DEVC TC-FRONT-1200                         
    REAL    only in reference DEVC TC-FRONT-1500                         
    REAL    only in reference DEVC TC-FRONT-1790                         
    REAL    only in reference DEVC TC-BACK-0010                          
    REAL    only in reference DEVC TC-BACK-0300                          
    REAL    only in reference DEVC TC-BACK-0600                          
    REAL    only in reference DEVC TC-BACK-0900                          
    REAL    only in reference DEVC TC-BACK-1200                          
    REAL    only in reference DEVC TC-BACK-1500                          
    REAL    only in reference DEVC TC-BACK-1790                          
    REAL    only in reference DEVC O2-DOOR-100                           
    REAL    only in reference DEVC O2-DOOR-200                           
    REAL    only in reference DEVC O2-DOOR-800                           
    REAL    only in reference DEVC CO2-DOOR-100                          
    REAL    only in reference DEVC CO2-DOOR-200                          
    REAL    only in reference DEVC CO2-DOOR-800                          
    REAL    only in reference DEVC CO-DOOR-100                           
    REAL    only in reference DEVC CO-DOOR-200                           
    REAL    only in reference DEVC CO-DOOR-800                           
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference RAMP FIRE                                  
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in ours      MATL CONCRETE                              
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      OBST LINING XB 0,2.7,0,1.8,1.8,1.9         
    REAL    only in ours      OBST LINING XB 2.7,2.8,0,1.8,0,1.9         
    REAL    only in ours      OBST LINING XB 0,2.7,-0.1,0,0,1.9          
    REAL    only in ours      OBST LINING XB 0,2.7,1.8,1.9,0,1.9         
    REAL    only in ours      OBST LINING XB -0.1,0,0,0.6,0,1.9          
    REAL    only in ours      OBST LINING XB -0.1,0,1.2,1.8,0,1.9        
    REAL    only in ours      OBST LINING XB -0.1,0,0.6,1.2,1.5,1.9      
    REAL    only in ours      OBST INERT XB 1.2,1.5,0.75,1.05,0,0.3      
    REAL    only in ours      VENT BURNER XB 1.2,1.5,0.75,1.05,0.3,0.3   
    REAL    only in ours      DEVC PT_BACK                               
    REAL    only in ours      DEVC PT_SIDE                               
    REAL    only in ours      DEVC PT_CEILING                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 PROPANE                             CO_YIELD=0
    benign  ours only         REAC#1 PROPANE                             EPUMO2=13100
    benign  ours only         REAC#1 PROPANE                             ID=PROPANE
    benign  ours only         REAC#1 PROPANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL INSULATION                            EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
