# FHWA_Tunnel: FireTwins-generated vs firemodels/fds Validation input files

## IFAB-07.fds  -  77 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    differs           REAC#1 N-HEPTANE                           CO_YIELD: ref=0.01 ours=0
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.037 ours=0
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-08.fds  -  99 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    differs           REAC#1 N-HEPTANE                           CO_YIELD: ref=0.01 ours=0
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.037 ours=0
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=540 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference DEVC DV-2                                  
    REAL    only in reference DEVC DV-3                                  
    REAL    only in reference DEVC DV-4                                  
    REAL    only in reference DEVC DV-5                                  
    REAL    only in reference DEVC DV-6                                  
    REAL    only in reference DEVC DV-7                                  
    REAL    only in reference DEVC DV-8                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-09.fds  -  98 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    differs           REAC#1 N-HEPTANE                           CO_YIELD: ref=0.01 ours=0
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.037 ours=0
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference DEVC DV-2                                  
    REAL    only in reference DEVC DV-3                                  
    REAL    only in reference DEVC DV-4                                  
    REAL    only in reference DEVC DV-5                                  
    REAL    only in reference DEVC DV-6                                  
    REAL    only in reference DEVC DV-7                                  
    REAL    only in reference DEVC DV-8                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-10.fds  -  85 real, 10 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    differs           REAC#1 N-HEPTANE                           CO_YIELD: ref=0.01 ours=0
    REAL    differs           REAC#1 N-HEPTANE                           SOOT_YIELD: ref=0.037 ours=0
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=540 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.47614,6.02386,0.976139,1.52386,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 N-HEPTANE                           EPUMO2=13100
    benign  ours only         REAC#1 N-HEPTANE                           ID=N-HEPTANE
    benign  ours only         REAC#1 N-HEPTANE                           RADIATIVE_FRACTION=0.35
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-11.fds  -  85 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.47614,6.02386,0.976139,1.52386,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_A                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-13.fds  -  99 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference DEVC DV-2                                  
    REAL    only in reference DEVC DV-3                                  
    REAL    only in reference DEVC DV-4                                  
    REAL    only in reference DEVC DV-5                                  
    REAL    only in reference DEVC DV-6                                  
    REAL    only in reference DEVC DV-7                                  
    REAL    only in reference DEVC DV-8                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-14.fds  -  99 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference DEVC DV-2                                  
    REAL    only in reference DEVC DV-3                                  
    REAL    only in reference DEVC DV-4                                  
    REAL    only in reference DEVC DV-5                                  
    REAL    only in reference DEVC DV-6                                  
    REAL    only in reference DEVC DV-7                                  
    REAL    only in reference DEVC DV-8                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-15.fds  -  99 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference DEVC DV-2                                  
    REAL    only in reference DEVC DV-3                                  
    REAL    only in reference DEVC DV-4                                  
    REAL    only in reference DEVC DV-5                                  
    REAL    only in reference DEVC DV-6                                  
    REAL    only in reference DEVC DV-7                                  
    REAL    only in reference DEVC DV-8                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-19.fds  -  92 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    only in reference PART WATERDROP                             
    REAL    only in reference PROP DV                                    
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference DEVC DV-1                                  
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      PART WATER DROPLETS                        
    REAL    only in ours      PROP NOZZLE_B                              
    REAL    only in ours      DEVC ACTIVATE                              
    REAL    only in ours      DEVC NOZZLE_1                              
    REAL    only in ours      DEVC NOZZLE_2                              
    REAL    only in ours      DEVC NOZZLE_3                              
    REAL    only in ours      DEVC NOZZLE_4                              
    REAL    only in ours      DEVC NOZZLE_5                              
    REAL    only in ours      DEVC NOZZLE_6                              
    REAL    only in ours      DEVC NOZZLE_7                              
    REAL    only in ours      DEVC NOZZLE_8                              
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      CTRL NOZZLES ON                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-22.fds  -  77 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       

## IFAB-24.fds  -  77 real, 7 benign

    REAL    differs           MESH#1                                     IJK: ref=40,25,25 ours=240,50,25
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,2,-1.25,0,0,1.25 ours=0,12,0,2.5,0,1.25
    REAL    only in reference MULT MESH                                  
    REAL    only in reference TRNZ#1                                     
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VISIBILITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=TEMPERATURE         
    REAL    only in reference SLCF PBY=0.01 QUANTITY=VELOCITY            
    REAL    only in reference SLCF PBY=0.01 QUANTITY=U-VELOCITY          
    REAL    only in reference SLCF PBY=0.01 QUANTITY=PRESSURE            
    REAL    only in reference PROP GT                                    
    REAL    only in reference DEVC T010                                  
    REAL    only in reference DEVC T015                                  
    REAL    only in reference DEVC T020                                  
    REAL    only in reference DEVC T025                                  
    REAL    only in reference DEVC T030                                  
    REAL    only in reference DEVC T035                                  
    REAL    only in reference DEVC T040                                  
    REAL    only in reference DEVC T045                                  
    REAL    only in reference DEVC T050                                  
    REAL    only in reference DEVC T055                                  
    REAL    only in reference DEVC T060                                  
    REAL    only in reference DEVC T065                                  
    REAL    only in reference DEVC T075                                  
    REAL    only in reference DEVC T095                                  
    REAL    only in reference DEVC T105                                  
    REAL    only in reference DEVC T115                                  
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    only in reference PRES#1                                     
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL AQUAPANEL                             
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF TUNNEL_WALL                           
    REAL    only in reference SURF COVER                                 
    REAL    only in reference OBST COVER XB 4.8,4.9,-0.55,0.55,0,0.625   
    REAL    only in reference OBST COVER XB 6,6.1,-0.55,0.55,0,0.625     
    REAL    only in reference OBST COVER XB 4.8,6.1,-0.55,0.55,0.625,0.625 
    REAL    only in reference VENT FLOOR XB 0,12,-1.25,1.25,0,0          
    REAL    only in reference REAC#1 N-HEPTANE                           
    REAL    only in reference SURF FIRESURF                              
    REAL    only in reference OBST COVER XB 5,5.8,-0.35,0.35,0,0.25      
    REAL    only in reference VENT FIRESURF XB 5,5.8,-0.35,0.35,0.25,0.25 
    REAL    only in reference SURF SP                                    
    REAL    only in reference VENT SP XB 0,0,-1.25,1.25,0,1.25           
    REAL    only in reference VENT OPEN XB 12,12,-1.25,1.25,0,1.25       
    REAL    only in reference DEVC EXITFLOW                              
    REAL    differs           TIME                                       T_END: ref=800 ours=600
    REAL    only in reference RAMP FIRE_RAMP                             
    REAL    only in reference RAMP INFLOW                                
    REAL    only in ours      MATL CEMENT BOARD                          
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF INLET                                 
    REAL    only in ours      SURF PAN                                   
    REAL    only in ours      OBST LINING MB ZMIN                        
    REAL    only in ours      OBST LINING MB ZMAX                        
    REAL    only in ours      OBST LINING MB YMIN                        
    REAL    only in ours      OBST LINING MB YMAX                        
    REAL    only in ours      OBST PAN XB 5.39645,6.10355,0.896447,1.60355,0,0.1 
    REAL    only in ours      OBST LINING XB 5.2,6.3,0.7,1.8,0.68,0.7    
    REAL    only in ours      OBST LINING XB 5.2,5.22,0.7,1.8,0.1,0.68   
    REAL    only in ours      OBST LINING XB 6.28,6.3,0.7,1.8,0.1,0.68   
    REAL    only in ours      VENT INLET MB XMIN                         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC TC_6                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         TIME                                       T_BEGIN=0
    benign  only in ours      RADI                                       
