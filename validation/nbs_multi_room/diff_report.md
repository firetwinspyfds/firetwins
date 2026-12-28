# NBS_Multi-Room: FireTwins-generated vs firemodels/fds Validation input files

## NBS_100A.fds  -  167 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,34,22 ours=136,63,27
    REAL    differs           MESH#1                                     XB: ref=9.8,12.2,0,3.4,0,2.2 ours=-1,12.6,-3.6,2.7,0,2.7
    REAL    only in reference MESH#2                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.2
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.005 ours=0
    REAL    reference only    SURF BURNER                                RAMP_Q=BURNER_RAMP
    REAL    differs           MATL GYPSUM                                CONDUCTIVITY: ref=0.17 ours=0.16
    REAL    differs           MATL GYPSUM                                DENSITY: ref=930 ours=800
    REAL    reference only    MATL GYPSUM                                FYI=NBSIR 88-3752
    REAL    differs           MATL GYPSUM                                SPECIFIC_HEAT: ref=1.09 ours=1.1
    REAL    only in reference MATL CALCIUM SILICATE                      
    REAL    only in reference MATL CERAMIC FIBER                         
    REAL    only in reference MATL FIRE BRICK                            
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF HALLWAY                               
    REAL    only in reference SURF INSULATION                            
    REAL    only in reference SURF FIRE BRICK                            
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST BURNER XB 10.9,11.2,0,0.3,0.4,0.5     
    REAL    only in reference OBST INSULATION XB 9.8,11.1,2.3,3.4,0,2.2  
    REAL    only in reference OBST INSULATION XB 11.1,12.2,2.3,3.4,2,2.2 
    REAL    only in reference OBST INSULATION XB 11.1,11.2,3.3,3.4,0,2.2 
    REAL    only in reference OBST INSULATION XB 12,12.2,3.3,3.4,0,2.2   
    REAL    only in reference OBST INSULATION XB 11.2,12,3.3,3.4,1.6,2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,2.3,2.2,2.2  
    REAL    only in reference VENT INSULATION XB 9.8,9.8,0,3.4,0,2.2     
    REAL    only in reference VENT INSULATION XB 12.2,12.2,0,3.4,0,2.2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,0,0,2.2      
    REAL    only in reference VENT FIRE BRICK XB 9.8,12.2,0,3.4,0,0      
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,3.4,0,2.4       
    REAL    only in reference VENT HALLWAY MB YMAX                       
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,5.8,2.4,2.4     
    REAL    only in reference VENT OPEN XB 0,0,4.2,5,0,2                 
    REAL    only in reference OBST GYPSUM BOARD XB 3.2,4.6,2.2,3.4,0,2.4 
    REAL    only in reference OBST GYPSUM BOARD XB 2.4,3.2,3.3,3.4,2,2.4 
    REAL    only in reference VENT CONCRETE FLOOR XB 2.4,4.6,0,3.4,0,0   
    REAL    only in reference SLCF PBZ=2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC 1-1                                
    REAL    only in reference DEVC TC 1-2                                
    REAL    only in reference DEVC TC 1-3                                
    REAL    only in reference DEVC TC 1-4                                
    REAL    only in reference DEVC TC 1-5                                
    REAL    only in reference DEVC TC 1-6                                
    REAL    only in reference DEVC TC 1-7                                
    REAL    only in reference DEVC TC 1-8                                
    REAL    only in reference DEVC TC 1-9                                
    REAL    only in reference DEVC TC 2-1                                
    REAL    only in reference DEVC TC 2-2                                
    REAL    only in reference DEVC TC 2-3                                
    REAL    only in reference DEVC TC 2-4                                
    REAL    only in reference DEVC TC 2-5                                
    REAL    only in reference DEVC TC 2-6                                
    REAL    only in reference DEVC TC 3-1                                
    REAL    only in reference DEVC TC 3-2                                
    REAL    only in reference DEVC TC 3-3                                
    REAL    only in reference DEVC TC 3-4                                
    REAL    only in reference DEVC TC 3-5                                
    REAL    only in reference DEVC TC 3-6                                
    REAL    only in reference DEVC TC 3-7                                
    REAL    only in reference DEVC TC 3-8                                
    REAL    only in reference DEVC TC 3-9                                
    REAL    only in reference DEVC TC 3-10                               
    REAL    only in reference DEVC TC 4-1                                
    REAL    only in reference DEVC TC 4-2                                
    REAL    only in reference DEVC TC 4-3                                
    REAL    only in reference DEVC TC 4-4                                
    REAL    only in reference DEVC TC 4-5                                
    REAL    only in reference DEVC TC 4-6                                
    REAL    only in reference DEVC TC 4-7                                
    REAL    only in reference DEVC TC 4-8                                
    REAL    only in reference DEVC TC 4-9                                
    REAL    only in reference DEVC TC 4-10                               
    REAL    only in reference DEVC TC 5-1                                
    REAL    only in reference DEVC TC 5-2                                
    REAL    only in reference DEVC TC 5-3                                
    REAL    only in reference DEVC TC 5-4                                
    REAL    only in reference DEVC TC 5-5                                
    REAL    only in reference DEVC TC 5-6                                
    REAL    only in reference DEVC TC 5-7                                
    REAL    only in reference DEVC TC 5-8                                
    REAL    only in reference DEVC TC 5-9                                
    REAL    only in reference DEVC TC 5-10                               
    REAL    only in reference DEVC TC 6-1                                
    REAL    only in reference DEVC TC 6-2                                
    REAL    only in reference DEVC TC 6-3                                
    REAL    only in reference DEVC TC 6-4                                
    REAL    only in reference DEVC TC 6-5                                
    REAL    only in reference DEVC TC 6-6                                
    REAL    only in reference DEVC TC 6-7                                
    REAL    only in reference DEVC TC 6-8                                
    REAL    only in reference DEVC LAYER HEIGHT 1                        
    REAL    only in reference DEVC LAYER TEMP 1                          
    REAL    only in reference DEVC LAYER HEIGHT 2                        
    REAL    only in reference DEVC LAYER TEMP 2                          
    REAL    only in reference DEVC LAYER HEIGHT 3                        
    REAL    only in reference DEVC LAYER TEMP 3                          
    REAL    only in reference DEVC LAYER HEIGHT 4                        
    REAL    only in reference DEVC LAYER TEMP 4                          
    REAL    only in reference DEVC LAYER HEIGHT 5                        
    REAL    only in reference DEVC LAYER TEMP 5                          
    REAL    only in reference DEVC LAYER HEIGHT 6                        
    REAL    only in reference DEVC LAYER TEMP 6                          
    REAL    only in reference RAMP BURNER_RAMP                           
    REAL    only in reference RAMP C_CAL                                 
    REAL    only in reference RAMP K_FIBER                               
    REAL    only in reference RAMP K_BRICK                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,12.2,0,2.4,-0.1,0           
    REAL    only in ours      OBST WALL XB -0.1,12.3,-0.1,2.5,2.4,2.5    
    REAL    only in ours      OBST WALL XB -0.1,12.3,2.4,2.5,0,2.5       
    REAL    only in ours      OBST WALL XB -0.1,0,-0.1,2.5,0,2.5         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-0.1,2.5,0,2.5      
    REAL    only in ours      OBST WALL XB 0,12.2,-0.1,0,0,2.5           
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-0.9,2.4,2.5     
    REAL    only in ours      OBST WALL XB 2.5,2.6,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 4.8,4.9,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-3.1,0,2.5       
    REAL    only in ours      OBST WALL XB 2.6,4.8,-0.9,0,0,2.5          
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-1,2.2,2.3      
    REAL    only in ours      OBST WALL XB 9.8,9.9,-3.4,-1,0,2.3         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-3.4,-1,0,2.3       
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-3.3,0,2.3      
    REAL    only in ours      OBST WALL XB 9.9,12.2,-1,0,0,2.3           
    REAL    only in ours      OBST WALL XB 10.9,11.2,-3.3,-3,0.45,0.5    
    REAL    only in ours      HOLE  XB 2.6,3.4,-0.95,0.05,0,2            
    REAL    only in ours      HOLE  XB 11.2,12.2,-1.05,0.05,0,2          
    REAL    only in ours      HOLE  XB -0.15,0.05,0.8,1.6,0,2            
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      DEVC TC_RIGHT_1                            
    REAL    only in ours      DEVC TC_RIGHT_2                            
    REAL    only in ours      DEVC TC_RIGHT_3                            
    REAL    only in ours      DEVC TC_RIGHT_4                            
    REAL    only in ours      DEVC TC_RIGHT_5                            
    REAL    only in ours      DEVC TC_RIGHT_6                            
    REAL    only in ours      DEVC TC_RIGHT_7                            
    REAL    only in ours      DEVC TC_RIGHT_8                            
    REAL    only in ours      DEVC TC_LEFT_1                             
    REAL    only in ours      DEVC TC_LEFT_2                             
    REAL    only in ours      DEVC TC_LEFT_3                             
    REAL    only in ours      DEVC TC_LEFT_4                             
    REAL    only in ours      DEVC TC_LEFT_5                             
    REAL    only in ours      DEVC TC_LEFT_6                             
    REAL    only in ours      DEVC TC_LEFT_7                             
    REAL    only in ours      DEVC TC_LEFT_8                             
    REAL    only in ours      DEVC TC_CORR_1                             
    REAL    only in ours      DEVC TC_CORR_2                             
    REAL    only in ours      DEVC TC_CORR_3                             
    REAL    only in ours      DEVC TC_CORR_4                             
    REAL    only in ours      DEVC TC_CORR_5                             
    REAL    only in ours      DEVC TC_CORR_6                             
    REAL    only in ours      DEVC TC_CORR_7                             
    REAL    only in ours      DEVC TC_CORR_8                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL GYPSUM                                EMISSIVITY=0.9
    benign  only in ours      RADI                                       

## NBS_100O.fds  -  165 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,34,22 ours=136,63,27
    REAL    differs           MESH#1                                     XB: ref=9.8,12.2,0,3.4,0,2.2 ours=-1,12.6,-3.6,2.7,0,2.7
    REAL    only in reference MESH#2                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=21 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.01 ours=0
    REAL    reference only    SURF BURNER                                RAMP_Q=BURNER_RAMP
    REAL    differs           MATL GYPSUM                                CONDUCTIVITY: ref=0.17 ours=0.16
    REAL    differs           MATL GYPSUM                                DENSITY: ref=930 ours=800
    REAL    reference only    MATL GYPSUM                                FYI=NBSIR 88-3752
    REAL    differs           MATL GYPSUM                                SPECIFIC_HEAT: ref=1.09 ours=1.1
    REAL    only in reference MATL CALCIUM SILICATE                      
    REAL    only in reference MATL CERAMIC FIBER                         
    REAL    only in reference MATL FIRE BRICK                            
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF HALLWAY                               
    REAL    only in reference SURF INSULATION                            
    REAL    only in reference SURF FIRE BRICK                            
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST BURNER XB 10.9,11.2,0,0.3,0.4,0.5     
    REAL    only in reference OBST INSULATION XB 9.8,11.1,2.3,3.4,0,2.2  
    REAL    only in reference OBST INSULATION XB 11.1,12.2,2.3,3.4,2,2.2 
    REAL    only in reference OBST INSULATION XB 11.1,11.2,3.3,3.4,0,2.2 
    REAL    only in reference OBST INSULATION XB 12,12.2,3.3,3.4,0,2.2   
    REAL    only in reference OBST INSULATION XB 11.2,12,3.3,3.4,1.6,2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,2.3,2.2,2.2  
    REAL    only in reference VENT INSULATION XB 9.8,9.8,0,3.4,0,2.2     
    REAL    only in reference VENT INSULATION XB 12.2,12.2,0,3.4,0,2.2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,0,0,2.2      
    REAL    only in reference VENT FIRE BRICK XB 9.8,12.2,0,3.4,0,0      
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,3.4,0,2.4       
    REAL    only in reference VENT HALLWAY MB YMAX                       
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,5.8,2.4,2.4     
    REAL    only in reference VENT OPEN XB 0,0,4.2,5,0,0.1               
    REAL    only in reference OBST GYPSUM BOARD XB 3.2,4.6,2.2,3.4,0,2.4 
    REAL    only in reference OBST GYPSUM BOARD XB 2.4,3.2,3.3,3.4,2,2.4 
    REAL    only in reference VENT CONCRETE FLOOR XB 2.4,4.6,0,3.4,0,0   
    REAL    only in reference SLCF PBZ=2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC 1-1                                
    REAL    only in reference DEVC TC 1-2                                
    REAL    only in reference DEVC TC 1-3                                
    REAL    only in reference DEVC TC 1-4                                
    REAL    only in reference DEVC TC 1-5                                
    REAL    only in reference DEVC TC 1-6                                
    REAL    only in reference DEVC TC 1-7                                
    REAL    only in reference DEVC TC 1-8                                
    REAL    only in reference DEVC TC 1-9                                
    REAL    only in reference DEVC TC 2-1                                
    REAL    only in reference DEVC TC 2-2                                
    REAL    only in reference DEVC TC 2-3                                
    REAL    only in reference DEVC TC 2-4                                
    REAL    only in reference DEVC TC 2-5                                
    REAL    only in reference DEVC TC 2-6                                
    REAL    only in reference DEVC TC 3-1                                
    REAL    only in reference DEVC TC 3-2                                
    REAL    only in reference DEVC TC 3-3                                
    REAL    only in reference DEVC TC 3-4                                
    REAL    only in reference DEVC TC 3-5                                
    REAL    only in reference DEVC TC 3-6                                
    REAL    only in reference DEVC TC 3-7                                
    REAL    only in reference DEVC TC 3-8                                
    REAL    only in reference DEVC TC 3-9                                
    REAL    only in reference DEVC TC 3-10                               
    REAL    only in reference DEVC TC 4-1                                
    REAL    only in reference DEVC TC 4-2                                
    REAL    only in reference DEVC TC 4-3                                
    REAL    only in reference DEVC TC 4-4                                
    REAL    only in reference DEVC TC 4-5                                
    REAL    only in reference DEVC TC 4-6                                
    REAL    only in reference DEVC TC 4-7                                
    REAL    only in reference DEVC TC 4-8                                
    REAL    only in reference DEVC TC 4-9                                
    REAL    only in reference DEVC TC 4-10                               
    REAL    only in reference DEVC TC 5-1                                
    REAL    only in reference DEVC TC 5-2                                
    REAL    only in reference DEVC TC 5-3                                
    REAL    only in reference DEVC TC 5-4                                
    REAL    only in reference DEVC TC 5-5                                
    REAL    only in reference DEVC TC 5-6                                
    REAL    only in reference DEVC TC 5-7                                
    REAL    only in reference DEVC TC 5-8                                
    REAL    only in reference DEVC TC 5-9                                
    REAL    only in reference DEVC TC 5-10                               
    REAL    only in reference DEVC TC 6-1                                
    REAL    only in reference DEVC TC 6-2                                
    REAL    only in reference DEVC TC 6-3                                
    REAL    only in reference DEVC TC 6-4                                
    REAL    only in reference DEVC TC 6-5                                
    REAL    only in reference DEVC TC 6-6                                
    REAL    only in reference DEVC TC 6-7                                
    REAL    only in reference DEVC TC 6-8                                
    REAL    only in reference DEVC LAYER HEIGHT 1                        
    REAL    only in reference DEVC LAYER TEMP 1                          
    REAL    only in reference DEVC LAYER HEIGHT 2                        
    REAL    only in reference DEVC LAYER TEMP 2                          
    REAL    only in reference DEVC LAYER HEIGHT 3                        
    REAL    only in reference DEVC LAYER TEMP 3                          
    REAL    only in reference DEVC LAYER HEIGHT 4                        
    REAL    only in reference DEVC LAYER TEMP 4                          
    REAL    only in reference DEVC LAYER HEIGHT 5                        
    REAL    only in reference DEVC LAYER TEMP 5                          
    REAL    only in reference DEVC LAYER HEIGHT 6                        
    REAL    only in reference DEVC LAYER TEMP 6                          
    REAL    only in reference RAMP BURNER_RAMP                           
    REAL    only in reference RAMP C_CAL                                 
    REAL    only in reference RAMP K_FIBER                               
    REAL    only in reference RAMP K_BRICK                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,12.2,0,2.4,-0.1,0           
    REAL    only in ours      OBST WALL XB -0.1,12.3,-0.1,2.5,2.4,2.5    
    REAL    only in ours      OBST WALL XB -0.1,12.3,2.4,2.5,0,2.5       
    REAL    only in ours      OBST WALL XB -0.1,0,-0.1,2.5,0,2.5         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-0.1,2.5,0,2.5      
    REAL    only in ours      OBST WALL XB 0,12.2,-0.1,0,0,2.5           
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-0.9,2.4,2.5     
    REAL    only in ours      OBST WALL XB 2.5,2.6,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 4.8,4.9,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-3.1,0,2.5       
    REAL    only in ours      OBST WALL XB 2.6,4.8,-0.9,0,0,2.5          
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-1,2.2,2.3      
    REAL    only in ours      OBST WALL XB 9.8,9.9,-3.4,-1,0,2.3         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-3.4,-1,0,2.3       
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-3.3,0,2.3      
    REAL    only in ours      OBST WALL XB 9.9,12.2,-1,0,0,2.3           
    REAL    only in ours      OBST WALL XB 10.9,11.2,-3.3,-3,0.45,0.5    
    REAL    only in ours      HOLE  XB 2.6,3.4,-0.95,0.05,0,2            
    REAL    only in ours      HOLE  XB 11.2,12.2,-1.05,0.05,0,2          
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      DEVC TC_RIGHT_1                            
    REAL    only in ours      DEVC TC_RIGHT_2                            
    REAL    only in ours      DEVC TC_RIGHT_3                            
    REAL    only in ours      DEVC TC_RIGHT_4                            
    REAL    only in ours      DEVC TC_RIGHT_5                            
    REAL    only in ours      DEVC TC_RIGHT_6                            
    REAL    only in ours      DEVC TC_RIGHT_7                            
    REAL    only in ours      DEVC TC_RIGHT_8                            
    REAL    only in ours      DEVC TC_LEFT_1                             
    REAL    only in ours      DEVC TC_LEFT_2                             
    REAL    only in ours      DEVC TC_LEFT_3                             
    REAL    only in ours      DEVC TC_LEFT_4                             
    REAL    only in ours      DEVC TC_LEFT_5                             
    REAL    only in ours      DEVC TC_LEFT_6                             
    REAL    only in ours      DEVC TC_LEFT_7                             
    REAL    only in ours      DEVC TC_LEFT_8                             
    REAL    only in ours      DEVC TC_CORR_1                             
    REAL    only in ours      DEVC TC_CORR_2                             
    REAL    only in ours      DEVC TC_CORR_3                             
    REAL    only in ours      DEVC TC_CORR_4                             
    REAL    only in ours      DEVC TC_CORR_5                             
    REAL    only in ours      DEVC TC_CORR_6                             
    REAL    only in ours      DEVC TC_CORR_7                             
    REAL    only in ours      DEVC TC_CORR_8                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL GYPSUM                                EMISSIVITY=0.9
    benign  only in ours      RADI                                       

## NBS_100Z.fds  -  189 real, 13 benign

    REAL    differs           MESH#1                                     IJK: ref=24,34,22 ours=136,63,27
    REAL    differs           MESH#1                                     XB: ref=9.8,12.2,0,3.4,0,2.2 ours=-1,12.6,-3.6,2.7,0,2.7
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    reference only    REAC#1 METHANE                             FYI=METHANE, C H_4
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.01 ours=0
    REAL    reference only    SURF BURNER                                RAMP_Q=BURNER_RAMP
    REAL    differs           MATL GYPSUM                                CONDUCTIVITY: ref=0.17 ours=0.16
    REAL    differs           MATL GYPSUM                                DENSITY: ref=930 ours=800
    REAL    reference only    MATL GYPSUM                                FYI=NBSIR 88-3752
    REAL    differs           MATL GYPSUM                                SPECIFIC_HEAT: ref=1.09 ours=1.1
    REAL    only in reference MATL CALCIUM SILICATE                      
    REAL    only in reference MATL CERAMIC FIBER                         
    REAL    only in reference MATL FIRE BRICK                            
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF HALLWAY                               
    REAL    only in reference SURF INSULATION                            
    REAL    only in reference SURF FIRE BRICK                            
    REAL    only in reference SURF CONCRETE FLOOR                        
    REAL    only in reference SURF PAN                                   
    REAL    only in reference OBST BURNER XB 10.9,11.2,0,0.3,0.4,0.5     
    REAL    only in reference OBST INSULATION XB 9.8,11.1,2.3,3.4,0,2.2  
    REAL    only in reference OBST INSULATION XB 11.1,12.2,2.3,3.4,2,2.2 
    REAL    only in reference OBST INSULATION XB 11.1,11.2,3.3,3.4,0,2.2 
    REAL    only in reference OBST INSULATION XB 12,12.2,3.3,3.4,0,2.2   
    REAL    only in reference OBST INSULATION XB 11.2,12,3.3,3.4,1.6,2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,2.3,2.2,2.2  
    REAL    only in reference VENT INSULATION XB 9.8,9.8,0,3.4,0,2.2     
    REAL    only in reference VENT INSULATION XB 12.2,12.2,0,3.4,0,2.2   
    REAL    only in reference VENT INSULATION XB 9.8,12.2,0,0,0,2.2      
    REAL    only in reference VENT FIRE BRICK XB 9.8,12.2,0,3.4,0,0      
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,3.4,0,2.4       
    REAL    only in reference VENT HALLWAY MB YMAX                       
    REAL    only in reference VENT HALLWAY XB 0,12.2,3.4,5.8,2.4,2.4     
    REAL    only in reference VENT OPEN XB 0,0,4.2,5,0,2                 
    REAL    only in reference OBST GYPSUM BOARD XB 3.2,4.6,2.2,3.4,0,2.4 
    REAL    only in reference OBST GYPSUM BOARD XB 2.4,3.2,3.3,3.4,2,2.4 
    REAL    only in reference VENT CONCRETE FLOOR XB 2.4,4.6,0,3.4,0,0   
    REAL    only in reference SLCF PBZ=2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC 1-1                                
    REAL    only in reference DEVC TC 1-2                                
    REAL    only in reference DEVC TC 1-3                                
    REAL    only in reference DEVC TC 1-4                                
    REAL    only in reference DEVC TC 1-5                                
    REAL    only in reference DEVC TC 1-6                                
    REAL    only in reference DEVC TC 1-7                                
    REAL    only in reference DEVC TC 1-8                                
    REAL    only in reference DEVC TC 1-9                                
    REAL    only in reference DEVC TC 2-1                                
    REAL    only in reference DEVC TC 2-2                                
    REAL    only in reference DEVC TC 2-3                                
    REAL    only in reference DEVC TC 2-4                                
    REAL    only in reference DEVC TC 2-5                                
    REAL    only in reference DEVC TC 2-6                                
    REAL    only in reference DEVC TC 3-1                                
    REAL    only in reference DEVC TC 3-2                                
    REAL    only in reference DEVC TC 3-3                                
    REAL    only in reference DEVC TC 3-4                                
    REAL    only in reference DEVC TC 3-5                                
    REAL    only in reference DEVC TC 3-6                                
    REAL    only in reference DEVC TC 3-7                                
    REAL    only in reference DEVC TC 3-8                                
    REAL    only in reference DEVC TC 3-9                                
    REAL    only in reference DEVC TC 3-10                               
    REAL    only in reference DEVC TC 4-1                                
    REAL    only in reference DEVC TC 4-2                                
    REAL    only in reference DEVC TC 4-3                                
    REAL    only in reference DEVC TC 4-4                                
    REAL    only in reference DEVC TC 4-5                                
    REAL    only in reference DEVC TC 4-6                                
    REAL    only in reference DEVC TC 4-7                                
    REAL    only in reference DEVC TC 4-8                                
    REAL    only in reference DEVC TC 4-9                                
    REAL    only in reference DEVC TC 4-10                               
    REAL    only in reference DEVC TC 5-1                                
    REAL    only in reference DEVC TC 5-2                                
    REAL    only in reference DEVC TC 5-3                                
    REAL    only in reference DEVC TC 5-4                                
    REAL    only in reference DEVC TC 5-5                                
    REAL    only in reference DEVC TC 5-6                                
    REAL    only in reference DEVC TC 5-7                                
    REAL    only in reference DEVC TC 5-8                                
    REAL    only in reference DEVC TC 5-9                                
    REAL    only in reference DEVC TC 5-10                               
    REAL    only in reference DEVC TC 6-1                                
    REAL    only in reference DEVC TC 6-2                                
    REAL    only in reference DEVC TC 6-3                                
    REAL    only in reference DEVC TC 6-4                                
    REAL    only in reference DEVC TC 6-5                                
    REAL    only in reference DEVC TC 6-6                                
    REAL    only in reference DEVC TC 6-7                                
    REAL    only in reference DEVC TC 6-8                                
    REAL    only in reference DEVC TC 7-1                                
    REAL    only in reference DEVC TC 7-2                                
    REAL    only in reference DEVC TC 7-3                                
    REAL    only in reference DEVC TC 7-4                                
    REAL    only in reference DEVC TC 7-5                                
    REAL    only in reference DEVC TC 7-6                                
    REAL    only in reference DEVC TC 7-7                                
    REAL    only in reference DEVC TC 7-8                                
    REAL    only in reference DEVC TC 8-1                                
    REAL    only in reference DEVC TC 8-2                                
    REAL    only in reference DEVC TC 8-3                                
    REAL    only in reference DEVC TC 8-4                                
    REAL    only in reference DEVC TC 8-5                                
    REAL    only in reference DEVC TC 8-6                                
    REAL    only in reference DEVC TC 8-7                                
    REAL    only in reference DEVC TC 8-8                                
    REAL    only in reference DEVC TC 8-9                                
    REAL    only in reference DEVC TC 8-10                               
    REAL    only in reference DEVC LAYER HEIGHT 1                        
    REAL    only in reference DEVC LAYER TEMP 1                          
    REAL    only in reference DEVC LAYER HEIGHT 2                        
    REAL    only in reference DEVC LAYER TEMP 2                          
    REAL    only in reference DEVC LAYER HEIGHT 3                        
    REAL    only in reference DEVC LAYER TEMP 3                          
    REAL    only in reference DEVC LAYER HEIGHT 4                        
    REAL    only in reference DEVC LAYER TEMP 4                          
    REAL    only in reference DEVC LAYER HEIGHT 5                        
    REAL    only in reference DEVC LAYER TEMP 5                          
    REAL    only in reference DEVC LAYER HEIGHT 6                        
    REAL    only in reference DEVC LAYER TEMP 6                          
    REAL    only in reference DEVC LAYER HEIGHT 7                        
    REAL    only in reference DEVC LAYER TEMP 7                          
    REAL    only in reference DEVC LAYER HEIGHT 8                        
    REAL    only in reference DEVC LAYER TEMP 8                          
    REAL    only in reference RAMP BURNER_RAMP                           
    REAL    only in reference RAMP C_CAL                                 
    REAL    only in reference RAMP K_FIBER                               
    REAL    only in reference RAMP K_BRICK                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      OBST WALL XB 0,12.2,0,2.4,-0.1,0           
    REAL    only in ours      OBST WALL XB -0.1,12.3,-0.1,2.5,2.4,2.5    
    REAL    only in ours      OBST WALL XB -0.1,12.3,2.4,2.5,0,2.5       
    REAL    only in ours      OBST WALL XB -0.1,0,-0.1,2.5,0,2.5         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-0.1,2.5,0,2.5      
    REAL    only in ours      OBST WALL XB 0,12.2,-0.1,0,0,2.5           
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-0.9,2.4,2.5     
    REAL    only in ours      OBST WALL XB 2.5,2.6,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 4.8,4.9,-3.2,-0.9,0,2.5       
    REAL    only in ours      OBST WALL XB 2.5,4.9,-3.2,-3.1,0,2.5       
    REAL    only in ours      OBST WALL XB 2.6,4.8,-0.9,0,0,2.5          
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-1,2.2,2.3      
    REAL    only in ours      OBST WALL XB 9.8,9.9,-3.4,-1,0,2.3         
    REAL    only in ours      OBST WALL XB 12.2,12.3,-3.4,-1,0,2.3       
    REAL    only in ours      OBST WALL XB 9.8,12.3,-3.4,-3.3,0,2.3      
    REAL    only in ours      OBST WALL XB 9.9,12.2,-1,0,0,2.3           
    REAL    only in ours      OBST WALL XB 10.9,11.2,-3.3,-3,0.45,0.5    
    REAL    only in ours      HOLE  XB 2.6,3.4,-0.95,0.05,0,2            
    REAL    only in ours      HOLE  XB 11.2,12.2,-1.05,0.05,0,2          
    REAL    only in ours      HOLE  XB -0.15,0.05,0.8,1.6,0,2            
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      DEVC TC_RIGHT_1                            
    REAL    only in ours      DEVC TC_RIGHT_2                            
    REAL    only in ours      DEVC TC_RIGHT_3                            
    REAL    only in ours      DEVC TC_RIGHT_4                            
    REAL    only in ours      DEVC TC_RIGHT_5                            
    REAL    only in ours      DEVC TC_RIGHT_6                            
    REAL    only in ours      DEVC TC_RIGHT_7                            
    REAL    only in ours      DEVC TC_RIGHT_8                            
    REAL    only in ours      DEVC TC_LEFT_1                             
    REAL    only in ours      DEVC TC_LEFT_2                             
    REAL    only in ours      DEVC TC_LEFT_3                             
    REAL    only in ours      DEVC TC_LEFT_4                             
    REAL    only in ours      DEVC TC_LEFT_5                             
    REAL    only in ours      DEVC TC_LEFT_6                             
    REAL    only in ours      DEVC TC_LEFT_7                             
    REAL    only in ours      DEVC TC_LEFT_8                             
    REAL    only in ours      DEVC TC_CORR_1                             
    REAL    only in ours      DEVC TC_CORR_2                             
    REAL    only in ours      DEVC TC_CORR_3                             
    REAL    only in ours      DEVC TC_CORR_4                             
    REAL    only in ours      DEVC TC_CORR_5                             
    REAL    only in ours      DEVC TC_CORR_6                             
    REAL    only in ours      DEVC TC_CORR_7                             
    REAL    only in ours      DEVC TC_CORR_8                             
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         MATL GYPSUM                                EMISSIVITY=0.9
    benign  only in ours      RADI                                       
