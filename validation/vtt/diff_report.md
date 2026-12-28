# VTT: FireTwins-generated vs firemodels/fds Validation input files

## VTT_01.fds  -  174 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=32,32,144 ours=54,28,38
    REAL    differs           MESH#1                                     XB: ref=14,18,5.25,9.25,0,19 ours=0,27,0,14,0,19
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1 ours=1.8
    REAL    differs           MATL CONCRETE                              DENSITY: ref=2000 ours=2300
    REAL    differs           MATL CONCRETE                              EMISSIVITY: ref=0.95 ours=0.9
    REAL    reference only    MATL CONCRETE                              FYI=DRYSDALE, INTRO TO FIRE DYNAMICS
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.9 ours=1
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         SURF FLOOR                                 BACKING=EXPOSED
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.1 ours=0.2
    REAL    only in reference SURF STEEL WALL                            
    REAL    only in reference SURF FIRE                                  
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=37910
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.015 ours=0.037
    REAL    only in reference OBST FIRE XB 15.4,16.6,6.6,7.8,0,1         
    REAL    only in reference OBST STEEL WALL XB 1.2,6.2,9.7,12.5,0,9.4  
    REAL    only in reference OBST STEEL WALL XB 18,25,9.7,12.5,0,4      
    REAL    only in reference OBST STEEL WALL XB 10,11,6.4,7.4,12,16.1   
    REAL    only in reference OBST STEEL WALL XB 10,27,6.4,7.4,16.1,17.1 
    REAL    only in reference VENT OPEN XB 0,0,6.6,7.2,0.2,1             
    REAL    only in reference VENT OPEN XB 0,0,6.6,7.2,11.8,12.4         
    REAL    only in reference VENT OPEN XB 27,27,6.6,7.2,0.2,1           
    REAL    only in reference VENT OPEN XB 27,27,6.6,7.2,11.8,12.4       
    REAL    only in reference VENT FLOOR                                 
    REAL    only in reference DEVC T1.1                                  
    REAL    only in reference DEVC T1.2                                  
    REAL    only in reference DEVC T1.3                                  
    REAL    only in reference DEVC T1.4                                  
    REAL    only in reference DEVC T1.5                                  
    REAL    only in reference DEVC T1.6                                  
    REAL    only in reference DEVC T1.7                                  
    REAL    only in reference DEVC T1.8                                  
    REAL    only in reference DEVC T1.9                                  
    REAL    only in reference DEVC T1.10                                 
    REAL    only in reference DEVC T2.1                                  
    REAL    only in reference DEVC T2.2                                  
    REAL    only in reference DEVC T2.3                                  
    REAL    only in reference DEVC T2.4                                  
    REAL    only in reference DEVC T2.5                                  
    REAL    only in reference DEVC T2.6                                  
    REAL    only in reference DEVC T2.7                                  
    REAL    only in reference DEVC T2.8                                  
    REAL    only in reference DEVC T2.9                                  
    REAL    only in reference DEVC T2.10                                 
    REAL    only in reference DEVC T3.1                                  
    REAL    only in reference DEVC T3.2                                  
    REAL    only in reference DEVC T3.3                                  
    REAL    only in reference DEVC T3.4                                  
    REAL    only in reference DEVC T3.5                                  
    REAL    only in reference DEVC T3.6                                  
    REAL    only in reference DEVC T3.7                                  
    REAL    only in reference DEVC T3.8                                  
    REAL    only in reference DEVC T3.9                                  
    REAL    only in reference DEVC T3.10                                 
    REAL    only in reference DEVC TG.1                                  
    REAL    only in reference DEVC TG.2                                  
    REAL    only in reference SLCF PBY=7.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=7.2 QUANTITY=HRRPUV               
    REAL    only in reference SLCF PBX=16 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=16 QUANTITY=HRRPUV                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.3,12.1,12.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.5,13.8,12.1,12.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.5,12.4,12.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.3,13.8,12.4,12.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.8,12.7,12.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,13,13.8,12.7,12.9  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1,12.9,13.2      
    REAL    only in reference OBST STEEL WALL XB 0,27,12.8,13.8,12.9,13.2 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.3,13.2,13.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.5,13.8,13.2,13.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.5,13.5,13.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.3,13.8,13.5,13.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.8,13.7,14      
    REAL    only in reference OBST STEEL WALL XB 0,27,12,13.8,13.7,14    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2,14,14.3        
    REAL    only in reference OBST STEEL WALL XB 0,27,11.8,13.8,14,14.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.3,14.3,14.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.5,13.8,14.3,14.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.6,14.5,14.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.2,13.8,14.5,14.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.8,14.8,15      
    REAL    only in reference OBST STEEL WALL XB 0,27,11,13.8,14.8,15    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.1,15,15.3      
    REAL    only in reference OBST STEEL WALL XB 0,27,10.7,13.8,15,15.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.3,15.3,15.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.5,13.8,15.3,15.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.6,15.6,15.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.2,13.8,15.6,15.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.8,15.8,16.1    
    REAL    only in reference OBST STEEL WALL XB 0,27,10,13.8,15.8,16.1  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.1,16.1,16.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.7,13.8,16.1,16.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.3,16.4,16.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.5,13.8,16.4,16.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.6,16.6,16.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.2,13.8,16.6,16.9 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.9,16.9,19      
    REAL    only in reference OBST STEEL WALL XB 0,27,8.9,13.8,16.9,19   
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL SHEET_METAL                           
    REAL    only in ours      MATL MINERAL_WOOL                          
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      OBST WALL XB 0,27,0,0.5,12.255,19          
    REAL    only in ours      OBST WALL XB 0,27,0.5,1,12.765,19          
    REAL    only in ours      OBST WALL XB 0,27,1,1.5,13.275,19          
    REAL    only in ours      OBST WALL XB 0,27,1.5,2,13.785,19          
    REAL    only in ours      OBST WALL XB 0,27,2,2.5,14.295,19          
    REAL    only in ours      OBST WALL XB 0,27,2.5,3,14.805,19          
    REAL    only in ours      OBST WALL XB 0,27,3,3.5,15.315,19          
    REAL    only in ours      OBST WALL XB 0,27,3.5,4,15.825,19          
    REAL    only in ours      OBST WALL XB 0,27,4,4.5,16.335,19          
    REAL    only in ours      OBST WALL XB 0,27,4.5,5,16.845,19          
    REAL    only in ours      OBST WALL XB 0,27,13.5,14,12.255,19        
    REAL    only in ours      OBST WALL XB 0,27,13,13.5,12.765,19        
    REAL    only in ours      OBST WALL XB 0,27,12.5,13,13.275,19        
    REAL    only in ours      OBST WALL XB 0,27,12,12.5,13.785,19        
    REAL    only in ours      OBST WALL XB 0,27,11.5,12,14.295,19        
    REAL    only in ours      OBST WALL XB 0,27,11,11.5,14.805,19        
    REAL    only in ours      OBST WALL XB 0,27,10.5,11,15.315,19        
    REAL    only in ours      OBST WALL XB 0,27,10,10.5,15.825,19        
    REAL    only in ours      OBST WALL XB 0,27,9.5,10,16.335,19         
    REAL    only in ours      OBST WALL XB 0,27,9,9.5,16.845,19          
    REAL    only in ours      OBST WALL XB 15,17,6.4,8.4,0,1             
    REAL    only in ours      OBST WALL XB 1.2,6.2,9.7,12.5,0,10         
    REAL    only in ours      OBST WALL XB 18,25,9.7,12.5,0,4            
    REAL    only in ours      VENT POOL XB 15.415,16.585,6.815,7.985,1,1 
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  only in ours      RADI                                       

## VTT_02.fds  -  174 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=32,32,144 ours=54,28,38
    REAL    differs           MESH#1                                     XB: ref=14,18,5.25,9.25,0,19 ours=0,27,0,14,0,19
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1 ours=1.8
    REAL    differs           MATL CONCRETE                              DENSITY: ref=2000 ours=2300
    REAL    differs           MATL CONCRETE                              EMISSIVITY: ref=0.95 ours=0.9
    REAL    reference only    MATL CONCRETE                              FYI=DRYSDALE, INTRO TO FIRE DYNAMICS
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.9 ours=1
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         SURF FLOOR                                 BACKING=EXPOSED
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.1 ours=0.2
    REAL    only in reference SURF STEEL WALL                            
    REAL    only in reference SURF FIRE                                  
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=37910
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.015 ours=0.037
    REAL    only in reference OBST FIRE XB 15.2,16.8,6.4,8,0,1           
    REAL    only in reference OBST STEEL WALL XB 1.2,6.2,9.7,12.5,0,9.4  
    REAL    only in reference OBST STEEL WALL XB 18,25,9.7,12.5,0,4      
    REAL    only in reference OBST STEEL WALL XB 10,11,6.4,7.4,12,16.1   
    REAL    only in reference OBST STEEL WALL XB 10,27,6.4,7.4,16.1,17.1 
    REAL    only in reference VENT OPEN XB 0,0,6.6,7.2,0.2,1             
    REAL    only in reference VENT OPEN XB 0,0,6.6,7.2,11.8,12.4         
    REAL    only in reference VENT OPEN XB 27,27,6.6,7.2,0.2,1           
    REAL    only in reference VENT OPEN XB 27,27,6.6,7.2,11.8,12.4       
    REAL    only in reference VENT FLOOR                                 
    REAL    only in reference DEVC T1.1                                  
    REAL    only in reference DEVC T1.2                                  
    REAL    only in reference DEVC T1.3                                  
    REAL    only in reference DEVC T1.4                                  
    REAL    only in reference DEVC T1.5                                  
    REAL    only in reference DEVC T1.6                                  
    REAL    only in reference DEVC T1.7                                  
    REAL    only in reference DEVC T1.8                                  
    REAL    only in reference DEVC T1.9                                  
    REAL    only in reference DEVC T1.10                                 
    REAL    only in reference DEVC T2.1                                  
    REAL    only in reference DEVC T2.2                                  
    REAL    only in reference DEVC T2.3                                  
    REAL    only in reference DEVC T2.4                                  
    REAL    only in reference DEVC T2.5                                  
    REAL    only in reference DEVC T2.6                                  
    REAL    only in reference DEVC T2.7                                  
    REAL    only in reference DEVC T2.8                                  
    REAL    only in reference DEVC T2.9                                  
    REAL    only in reference DEVC T2.10                                 
    REAL    only in reference DEVC T3.1                                  
    REAL    only in reference DEVC T3.2                                  
    REAL    only in reference DEVC T3.3                                  
    REAL    only in reference DEVC T3.4                                  
    REAL    only in reference DEVC T3.5                                  
    REAL    only in reference DEVC T3.6                                  
    REAL    only in reference DEVC T3.7                                  
    REAL    only in reference DEVC T3.8                                  
    REAL    only in reference DEVC T3.9                                  
    REAL    only in reference DEVC T3.10                                 
    REAL    only in reference DEVC TG.1                                  
    REAL    only in reference DEVC TG.2                                  
    REAL    only in reference SLCF PBY=7.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=7.2 QUANTITY=HRRPUV               
    REAL    only in reference SLCF PBX=16 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=16 QUANTITY=HRRPUV                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.3,12.1,12.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.5,13.8,12.1,12.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.5,12.4,12.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.3,13.8,12.4,12.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.8,12.7,12.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,13,13.8,12.7,12.9  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1,12.9,13.2      
    REAL    only in reference OBST STEEL WALL XB 0,27,12.8,13.8,12.9,13.2 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.3,13.2,13.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.5,13.8,13.2,13.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.5,13.5,13.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.3,13.8,13.5,13.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.8,13.7,14      
    REAL    only in reference OBST STEEL WALL XB 0,27,12,13.8,13.7,14    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2,14,14.3        
    REAL    only in reference OBST STEEL WALL XB 0,27,11.8,13.8,14,14.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.3,14.3,14.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.5,13.8,14.3,14.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.6,14.5,14.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.2,13.8,14.5,14.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.8,14.8,15      
    REAL    only in reference OBST STEEL WALL XB 0,27,11,13.8,14.8,15    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.1,15,15.3      
    REAL    only in reference OBST STEEL WALL XB 0,27,10.7,13.8,15,15.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.3,15.3,15.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.5,13.8,15.3,15.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.6,15.6,15.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.2,13.8,15.6,15.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.8,15.8,16.1    
    REAL    only in reference OBST STEEL WALL XB 0,27,10,13.8,15.8,16.1  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.1,16.1,16.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.7,13.8,16.1,16.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.3,16.4,16.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.5,13.8,16.4,16.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.6,16.6,16.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.2,13.8,16.6,16.9 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.9,16.9,19      
    REAL    only in reference OBST STEEL WALL XB 0,27,8.9,13.8,16.9,19   
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL SHEET_METAL                           
    REAL    only in ours      MATL MINERAL_WOOL                          
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      OBST WALL XB 0,27,0,0.5,12.255,19          
    REAL    only in ours      OBST WALL XB 0,27,0.5,1,12.765,19          
    REAL    only in ours      OBST WALL XB 0,27,1,1.5,13.275,19          
    REAL    only in ours      OBST WALL XB 0,27,1.5,2,13.785,19          
    REAL    only in ours      OBST WALL XB 0,27,2,2.5,14.295,19          
    REAL    only in ours      OBST WALL XB 0,27,2.5,3,14.805,19          
    REAL    only in ours      OBST WALL XB 0,27,3,3.5,15.315,19          
    REAL    only in ours      OBST WALL XB 0,27,3.5,4,15.825,19          
    REAL    only in ours      OBST WALL XB 0,27,4,4.5,16.335,19          
    REAL    only in ours      OBST WALL XB 0,27,4.5,5,16.845,19          
    REAL    only in ours      OBST WALL XB 0,27,13.5,14,12.255,19        
    REAL    only in ours      OBST WALL XB 0,27,13,13.5,12.765,19        
    REAL    only in ours      OBST WALL XB 0,27,12.5,13,13.275,19        
    REAL    only in ours      OBST WALL XB 0,27,12,12.5,13.785,19        
    REAL    only in ours      OBST WALL XB 0,27,11.5,12,14.295,19        
    REAL    only in ours      OBST WALL XB 0,27,11,11.5,14.805,19        
    REAL    only in ours      OBST WALL XB 0,27,10.5,11,15.315,19        
    REAL    only in ours      OBST WALL XB 0,27,10,10.5,15.825,19        
    REAL    only in ours      OBST WALL XB 0,27,9.5,10,16.335,19         
    REAL    only in ours      OBST WALL XB 0,27,9,9.5,16.845,19          
    REAL    only in ours      OBST WALL XB 15,17,6.4,8.4,0,1             
    REAL    only in ours      OBST WALL XB 1.2,6.2,9.7,12.5,0,10         
    REAL    only in ours      OBST WALL XB 18,25,9.7,12.5,0,4            
    REAL    only in ours      VENT POOL XB 15.2,16.8,6.6,8.2,1,1         
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  only in ours      RADI                                       

## VTT_03.fds  -  174 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=32,32,144 ours=54,28,38
    REAL    differs           MESH#1                                     XB: ref=14,18,5.25,9.25,0,19 ours=0,27,0,14,0,19
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=30 ours=1
    REAL    reference only    DUMP                                       DT_HRR=30
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SURF SUCK                                  
    REAL    differs           MATL CONCRETE                              CONDUCTIVITY: ref=1 ours=1.8
    REAL    differs           MATL CONCRETE                              DENSITY: ref=2000 ours=2300
    REAL    differs           MATL CONCRETE                              EMISSIVITY: ref=0.95 ours=0.9
    REAL    reference only    MATL CONCRETE                              FYI=DRYSDALE, INTRO TO FIRE DYNAMICS
    REAL    differs           MATL CONCRETE                              SPECIFIC_HEAT: ref=0.9 ours=1
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         SURF FLOOR                                 BACKING=EXPOSED
    REAL    differs           SURF FLOOR                                 THICKNESS: ref=0.1 ours=0.2
    REAL    only in reference SURF STEEL WALL                            
    REAL    only in reference SURF FIRE                                  
    REAL    reference only    REAC#1 N-HEPTANE                           FYI=HEPTANE, C_7 H_16
    REAL    ours only         REAC#1 N-HEPTANE                           HEAT_OF_COMBUSTION=37910
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.015 ours=0.037
    REAL    only in reference OBST FIRE XB 15.2,16.8,6.4,8,0,1           
    REAL    only in reference OBST STEEL WALL XB 1.2,6.2,9.7,12.5,0,9.4  
    REAL    only in reference OBST STEEL WALL XB 18,25,9.7,12.5,0,4      
    REAL    only in reference OBST STEEL WALL XB 10,11,6.4,7.4,12,16.1   
    REAL    only in reference OBST STEEL WALL XB 10,27,6.4,7.4,16.1,17.1 
    REAL    only in reference VENT FLOOR                                 
    REAL    only in reference DEVC T1.1                                  
    REAL    only in reference DEVC T1.2                                  
    REAL    only in reference DEVC T1.3                                  
    REAL    only in reference DEVC T1.4                                  
    REAL    only in reference DEVC T1.5                                  
    REAL    only in reference DEVC T1.6                                  
    REAL    only in reference DEVC T1.7                                  
    REAL    only in reference DEVC T1.8                                  
    REAL    only in reference DEVC T1.9                                  
    REAL    only in reference DEVC T1.10                                 
    REAL    only in reference DEVC T2.1                                  
    REAL    only in reference DEVC T2.2                                  
    REAL    only in reference DEVC T2.3                                  
    REAL    only in reference DEVC T2.4                                  
    REAL    only in reference DEVC T2.5                                  
    REAL    only in reference DEVC T2.6                                  
    REAL    only in reference DEVC T2.7                                  
    REAL    only in reference DEVC T2.8                                  
    REAL    only in reference DEVC T2.9                                  
    REAL    only in reference DEVC T2.10                                 
    REAL    only in reference DEVC T3.1                                  
    REAL    only in reference DEVC T3.2                                  
    REAL    only in reference DEVC T3.3                                  
    REAL    only in reference DEVC T3.4                                  
    REAL    only in reference DEVC T3.5                                  
    REAL    only in reference DEVC T3.6                                  
    REAL    only in reference DEVC T3.7                                  
    REAL    only in reference DEVC T3.8                                  
    REAL    only in reference DEVC T3.9                                  
    REAL    only in reference DEVC T3.10                                 
    REAL    only in reference DEVC TG.1                                  
    REAL    only in reference DEVC TG.2                                  
    REAL    only in reference SLCF PBY=7.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=7.2 QUANTITY=HRRPUV               
    REAL    only in reference SLCF PBX=16 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBX=16 QUANTITY=HRRPUV                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.3,12.1,12.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.5,13.8,12.1,12.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.5,12.4,12.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,13.3,13.8,12.4,12.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,0.8,12.7,12.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,13,13.8,12.7,12.9  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1,12.9,13.2      
    REAL    only in reference OBST STEEL WALL XB 0,27,12.8,13.8,12.9,13.2 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.3,13.2,13.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.5,13.8,13.2,13.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.5,13.5,13.7    
    REAL    only in reference OBST STEEL WALL XB 0,27,12.3,13.8,13.5,13.7 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,1.8,13.7,14      
    REAL    only in reference OBST STEEL WALL XB 0,27,12,13.8,13.7,14    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2,14,14.3        
    REAL    only in reference OBST STEEL WALL XB 0,27,11.8,13.8,14,14.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.3,14.3,14.5    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.5,13.8,14.3,14.5 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.6,14.5,14.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,11.2,13.8,14.5,14.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,2.8,14.8,15      
    REAL    only in reference OBST STEEL WALL XB 0,27,11,13.8,14.8,15    
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.1,15,15.3      
    REAL    only in reference OBST STEEL WALL XB 0,27,10.7,13.8,15,15.3  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.3,15.3,15.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.5,13.8,15.3,15.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.6,15.6,15.8    
    REAL    only in reference OBST STEEL WALL XB 0,27,10.2,13.8,15.6,15.8 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,3.8,15.8,16.1    
    REAL    only in reference OBST STEEL WALL XB 0,27,10,13.8,15.8,16.1  
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.1,16.1,16.4    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.7,13.8,16.1,16.4 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.3,16.4,16.6    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.5,13.8,16.4,16.6 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.6,16.6,16.9    
    REAL    only in reference OBST STEEL WALL XB 0,27,9.2,13.8,16.6,16.9 
    REAL    only in reference OBST STEEL WALL XB 0,27,0,4.9,16.9,19      
    REAL    only in reference OBST STEEL WALL XB 0,27,8.9,13.8,16.9,19   
    REAL    only in reference RAMP FIRE                                  
    REAL    only in ours      MATL SHEET_METAL                           
    REAL    only in ours      MATL MINERAL_WOOL                          
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF POOL                                  
    REAL    only in ours      SURF EXHAUST                               
    REAL    only in ours      OBST WALL XB 0,27,0,0.5,12.255,19          
    REAL    only in ours      OBST WALL XB 0,27,0.5,1,12.765,19          
    REAL    only in ours      OBST WALL XB 0,27,1,1.5,13.275,19          
    REAL    only in ours      OBST WALL XB 0,27,1.5,2,13.785,19          
    REAL    only in ours      OBST WALL XB 0,27,2,2.5,14.295,19          
    REAL    only in ours      OBST WALL XB 0,27,2.5,3,14.805,19          
    REAL    only in ours      OBST WALL XB 0,27,3,3.5,15.315,19          
    REAL    only in ours      OBST WALL XB 0,27,3.5,4,15.825,19          
    REAL    only in ours      OBST WALL XB 0,27,4,4.5,16.335,19          
    REAL    only in ours      OBST WALL XB 0,27,4.5,5,16.845,19          
    REAL    only in ours      OBST WALL XB 0,27,13.5,14,12.255,19        
    REAL    only in ours      OBST WALL XB 0,27,13,13.5,12.765,19        
    REAL    only in ours      OBST WALL XB 0,27,12.5,13,13.275,19        
    REAL    only in ours      OBST WALL XB 0,27,12,12.5,13.785,19        
    REAL    only in ours      OBST WALL XB 0,27,11.5,12,14.295,19        
    REAL    only in ours      OBST WALL XB 0,27,11,11.5,14.805,19        
    REAL    only in ours      OBST WALL XB 0,27,10.5,11,15.315,19        
    REAL    only in ours      OBST WALL XB 0,27,10,10.5,15.825,19        
    REAL    only in ours      OBST WALL XB 0,27,9.5,10,16.335,19         
    REAL    only in ours      OBST WALL XB 0,27,9,9.5,16.845,19          
    REAL    only in ours      OBST WALL XB 15,17,6.4,8.4,0,1             
    REAL    only in ours      OBST WALL XB 1.2,6.2,9.7,12.5,0,10         
    REAL    only in ours      OBST WALL XB 18,25,9.7,12.5,0,4            
    REAL    only in ours      OBST WALL XB 10.5,11.5,6.5,7.5,11.5,12.5   
    REAL    only in ours      VENT POOL XB 15.2,16.8,6.6,8.2,1,1         
    REAL    only in ours      VENT EXHAUST XB 10,11,6.5,7.5,12,12        
    REAL    only in ours      DEVC TC_1_1                                
    REAL    only in ours      DEVC TC_1_2                                
    REAL    only in ours      DEVC TC_1_3                                
    REAL    only in ours      DEVC TC_1_4                                
    REAL    only in ours      DEVC TC_1_5                                
    REAL    only in ours      DEVC TC_1_6                                
    REAL    only in ours      DEVC TC_1_7                                
    REAL    only in ours      DEVC TC_1_8                                
    REAL    only in ours      DEVC TC_1_9                                
    REAL    only in ours      DEVC TC_1_10                               
    REAL    only in ours      DEVC TC_2_1                                
    REAL    only in ours      DEVC TC_2_2                                
    REAL    only in ours      DEVC TC_2_3                                
    REAL    only in ours      DEVC TC_2_4                                
    REAL    only in ours      DEVC TC_2_5                                
    REAL    only in ours      DEVC TC_2_6                                
    REAL    only in ours      DEVC TC_2_7                                
    REAL    only in ours      DEVC TC_2_8                                
    REAL    only in ours      DEVC TC_2_9                                
    REAL    only in ours      DEVC TC_2_10                               
    REAL    only in ours      DEVC TC_3_1                                
    REAL    only in ours      DEVC TC_3_2                                
    REAL    only in ours      DEVC TC_3_3                                
    REAL    only in ours      DEVC TC_3_4                                
    REAL    only in ours      DEVC TC_3_5                                
    REAL    only in ours      DEVC TC_3_6                                
    REAL    only in ours      DEVC TC_3_7                                
    REAL    only in ours      DEVC TC_3_8                                
    REAL    only in ours      DEVC TC_3_9                                
    REAL    only in ours      DEVC TC_3_10                               
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF FLOOR                                 GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 N-HEPTANE                           CO_YIELD=0
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN XB 0,0,8.9,9.7,0,4               ID=DOOR_1
    benign  ours only         VENT OPEN XB 27,27,8.9,9.7,0,4             ID=DOOR_2
    benign  only in ours      RADI                                       
