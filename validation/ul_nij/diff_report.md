# UL_NIJ_Houses: FireTwins-generated vs firemodels/fds Validation input files

## Single_Story_Gas_1.fds  -  206 real, 18 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=36,32,30 ours=139,95,32
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,3.4,-0.6,2.6,0,3 ours=-1,12.9,-1,8.5,0,3.2
    REAL    only in reference MULT MESH                                  
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 8.7,9.3,1.6,2.2,0.4,0.6     
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.025 ours=0.1
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference OBST WALL XB 0,14,0,0.1,0,2.4              
    REAL    only in reference OBST WALL XB 0,14,7.8,7.9,0,2.4            
    REAL    only in reference OBST WALL XB 0,0.1,0.1,7.8,0,2.4           
    REAL    only in reference OBST WALL XB 13.9,14,0.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 0,14,0,7.9,2.4,2.5            
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC KITCH DOOR TIMER                      
    REAL    only in reference DEVC BR1 WINDOW TIMER                      
    REAL    only in reference DEVC BR1 WIND 2 TIMER                      
    REAL    only in reference DEVC BR2 WINDOW TIMER                      
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference DEVC KIT WINDOW TIMER                      
    REAL    only in reference DEVC DR  WINDOW TIMER                      
    REAL    only in reference DEVC LR  WINDOW TIMER                      
    REAL    only in reference OBST DOOR XB 3.8,4.7,0,0.1,0,2             
    REAL    only in reference OBST DOOR XB 0.5,2.3,7.8,7.9,0,2           
    REAL    only in reference OBST WINDOW XB 4.5,5.4,7.8,7.9,1,2         
    REAL    only in reference OBST WINDOW XB 0.6,2.4,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 5.8,8.5,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 11.6,12.5,0,0.1,0.6,2       
    REAL    only in reference OBST WINDOW XB 13.9,14,1.5,2.4,0.6,2       
    REAL    only in reference OBST WINDOW XB 12.1,13,7.8,7.9,0.6,2       
    REAL    only in reference OBST WINDOW XB 7.6,8.5,7.8,7.9,0.6,2       
    REAL    only in reference HOLE  XB 3.8,4.7,0,0.1,0,2                 
    REAL    only in reference HOLE  XB 0.5,2.3,7.8,7.9,0,2               
    REAL    only in reference HOLE  XB 4.5,5.4,7.8,7.9,1,2               
    REAL    only in reference HOLE  XB 0.6,2.4,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 5.8,8.5,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 11.6,12.5,0,0.1,0.6,2             
    REAL    only in reference HOLE  XB 13.9,14,1.5,2.4,0.6,2             
    REAL    only in reference HOLE  XB 12.1,13,7.8,7.9,0.6,2             
    REAL    only in reference HOLE  XB 7.6,8.5,7.8,7.9,0.6,2             
    REAL    only in reference OBST WALL XB 2.8,2.9,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 3.6,3.7,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 2.9,3.6,2.9,3,0,2.4           
    REAL    only in reference OBST WALL XB 9.3,9.4,0.1,3.9,0,2.4         
    REAL    only in reference OBST WALL XB 10,10.1,0.1,3.8,0,2.4         
    REAL    only in reference OBST WALL XB 0.1,1.4,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 1.3,1.4,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 2.6,4.9,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 4.9,5.7,4,4.1,2,2.4           
    REAL    only in reference OBST WALL XB 2.6,2.7,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 5.7,8,4,4.1,0,2.4             
    REAL    only in reference OBST WALL XB 7.9,8,4.1,4.8,0,2.4           
    REAL    only in reference OBST WALL XB 6.5,6.6,4.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 7.9,11.1,4.8,4.9,0,2.4        
    REAL    only in reference HOLE  XB 8.5,9.2,4.8,4.9,0,2.1             
    REAL    only in reference OBST WALL XB 9.3,9.4,4.9,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 11.1,11.2,3.9,7.8,0,2.4       
    REAL    only in reference OBST WALL XB 9.4,13.9,3.8,3.9,0,2.4        
    REAL    only in reference OBST WALL XB 12.3,12.4,3.9,4.6,0,2.4       
    REAL    only in reference HOLE  XB 11.1,11.2,4,4.7,0,2.1             
    REAL    only in reference HOLE  XB 10.2,11,3.8,3.9,0,2.1             
    REAL    only in reference VENT WALL XB 3.8,8.8,0.4,3.4,0,0           
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7BDPT                                 
    REAL    only in reference DEVC 7BDPV                                 
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB 0,0.47,0,0.1,0,2.4            
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 2.25,2.72,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,0,2           
    REAL    only in ours      OBST WALL XB 3.61,4.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 7.29,9.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0,0.9        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,2,2.4        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0.9,2        
    REAL    only in ours      OBST WALL XB 10.47,11.92,0,0.1,0,2.4       
    REAL    only in ours      OBST WALL XB 0,0.38,7.45,7.55,0,2.4        
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,0,2       
    REAL    only in ours      OBST WALL XB 2.16,3.97,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 4.56,6.24,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 6.94,10.4,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0,0.9    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,2,2.4    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0.9,2    
    REAL    only in ours      OBST WALL XB 11.26,11.92,7.45,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 11.82,11.92,0,1.4,0,2.4       
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0,0.9    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,2,2.4    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0.9,2    
    REAL    only in ours      OBST WALL XB 11.82,11.92,2.26,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 0,0.1,0,7.55,0,2.4            
    REAL    only in ours      OBST WALL XB 0,11.92,0,7.55,2.4,2.5        
    REAL    only in ours      OBST WALL XB 5.53,5.63,3.5,7.55,0,2.4      
    REAL    only in ours      OBST WALL XB 8.58,11.92,3.22,3.32,0,2.4    
    REAL    only in ours      OBST WALL XB 9.46,9.56,3.22,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.65,9.46,4.2,4.3,0,2.4       
    REAL    only in ours      OBST WALL XB 0,1.3,3.46,3.56,0,2.4         
    REAL    only in ours      OBST WALL XB 2.37,4.4,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 5.12,6.7,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 7.97,9.46,4.24,6.54,0,2.4     
    REAL    only in ours      OBST WALL XB 7.88,8.58,0.1,3.22,0,2.4      
    REAL    only in ours      OBST WALL XB 2.37,3.13,0.1,2.5,0,2.4       
    REAL    only in ours      OBST INERT XB 4.2,4.8,1.2,1.8,0,0.6        
    REAL    only in ours      VENT BURNER XB 4.2,4.8,1.2,1.8,0.6,0.6     
    REAL    only in ours      DEVC OPEN_G                                
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_F                                
    REAL    only in ours      DEVC OPEN_E                                
    REAL    only in ours      DEVC OPEN_BACK                             
    REAL    only in ours      DEVC OPEN_A                                
    REAL    only in ours      DEVC OPEN_B                                
    REAL    only in ours      DEVC OPEN_C                                
    REAL    only in ours      DEVC OPEN_D                                
    REAL    only in ours      DEVC 1TC_BEDROOM1_1                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_2                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_3                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_4                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_HALLWAY_1                         
    REAL    only in ours      DEVC 4TC_HALLWAY_2                         
    REAL    only in ours      DEVC 4TC_HALLWAY_3                         
    REAL    only in ours      DEVC 4TC_HALLWAY_4                         
    REAL    only in ours      DEVC 5TC_LIVING_1                          
    REAL    only in ours      DEVC 5TC_LIVING_2                          
    REAL    only in ours      DEVC 5TC_LIVING_3                          
    REAL    only in ours      DEVC 5TC_LIVING_4                          
    REAL    only in ours      DEVC 6TC_DINING_1                          
    REAL    only in ours      DEVC 6TC_DINING_2                          
    REAL    only in ours      DEVC 6TC_DINING_3                          
    REAL    only in ours      DEVC 6TC_DINING_4                          
    REAL    only in ours      DEVC 7TC_KITCHEN_E_1                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_2                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_3                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_4                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_1                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_2                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_3                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_4                       
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  COLOR=BEIGE
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Single_Story_Gas_2.fds  -  205 real, 18 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=36,32,30 ours=139,95,32
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,3.4,-0.6,2.6,0,3 ours=-1,12.9,-1,8.5,0,3.2
    REAL    only in reference MULT MESH                                  
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 8.7,9.3,1.6,2.2,0.4,0.6     
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.025 ours=0.1
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference OBST WALL XB 0,14,0,0.1,0,2.4              
    REAL    only in reference OBST WALL XB 0,14,7.8,7.9,0,2.4            
    REAL    only in reference OBST WALL XB 0,0.1,0.1,7.8,0,2.4           
    REAL    only in reference OBST WALL XB 13.9,14,0.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 0,14,0,7.9,2.4,2.5            
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC KITCH DOOR TIMER                      
    REAL    only in reference DEVC BR1 WINDOW TIMER                      
    REAL    only in reference DEVC BR1 WIND 2 TIMER                      
    REAL    only in reference DEVC BR2 WINDOW TIMER                      
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference DEVC KIT WINDOW TIMER                      
    REAL    only in reference DEVC DR  WINDOW TIMER                      
    REAL    only in reference DEVC LR  WINDOW TIMER                      
    REAL    only in reference OBST DOOR XB 3.8,4.7,0,0.1,0,2             
    REAL    only in reference OBST DOOR XB 0.5,2.3,7.8,7.9,0,2           
    REAL    only in reference OBST WINDOW XB 4.5,5.4,7.8,7.9,1,2         
    REAL    only in reference OBST WINDOW XB 0.6,2.4,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 5.8,8.5,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 11.6,12.5,0,0.1,0.6,2       
    REAL    only in reference OBST WINDOW XB 13.9,14,1.5,2.4,0.6,2       
    REAL    only in reference OBST WINDOW XB 12.1,13,7.8,7.9,0.6,2       
    REAL    only in reference OBST WINDOW XB 7.6,8.5,7.8,7.9,0.6,2       
    REAL    only in reference HOLE  XB 3.8,4.7,0,0.1,0,2                 
    REAL    only in reference HOLE  XB 0.5,2.3,7.8,7.9,0,2               
    REAL    only in reference HOLE  XB 4.5,5.4,7.8,7.9,1,2               
    REAL    only in reference HOLE  XB 0.6,2.4,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 5.8,8.5,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 11.6,12.5,0,0.1,0.6,2             
    REAL    only in reference HOLE  XB 13.9,14,1.5,2.4,0.6,2             
    REAL    only in reference HOLE  XB 12.1,13,7.8,7.9,0.6,2             
    REAL    only in reference HOLE  XB 7.6,8.5,7.8,7.9,0.6,2             
    REAL    only in reference OBST WALL XB 2.8,2.9,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 3.6,3.7,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 2.9,3.6,2.9,3,0,2.4           
    REAL    only in reference OBST WALL XB 9.3,9.4,0.1,3.9,0,2.4         
    REAL    only in reference OBST WALL XB 10,10.1,0.1,3.8,0,2.4         
    REAL    only in reference OBST WALL XB 0.1,1.4,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 1.3,1.4,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 2.6,4.9,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 4.9,5.7,4,4.1,2,2.4           
    REAL    only in reference OBST WALL XB 2.6,2.7,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 5.7,8,4,4.1,0,2.4             
    REAL    only in reference OBST WALL XB 7.9,8,4.1,4.8,0,2.4           
    REAL    only in reference OBST WALL XB 6.5,6.6,4.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 7.9,11.1,4.8,4.9,0,2.4        
    REAL    only in reference HOLE  XB 8.5,9.2,4.8,4.9,0,2.1             
    REAL    only in reference OBST WALL XB 9.3,9.4,4.9,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 11.1,11.2,3.9,7.8,0,2.4       
    REAL    only in reference OBST WALL XB 9.4,13.9,3.8,3.9,0,2.4        
    REAL    only in reference OBST WALL XB 12.3,12.4,3.9,4.6,0,2.4       
    REAL    only in reference HOLE  XB 11.1,11.2,4,4.7,0,2.1             
    REAL    only in reference HOLE  XB 10.2,11,3.8,3.9,0,2.1             
    REAL    only in reference VENT WALL XB 3.8,8.8,0.4,3.4,0,0           
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7BDPT                                 
    REAL    only in reference DEVC 7BDPV                                 
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB 0,0.47,0,0.1,0,2.4            
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 2.25,2.72,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,0,2           
    REAL    only in ours      OBST WALL XB 3.61,4.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 7.29,9.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0,0.9        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,2,2.4        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0.9,2        
    REAL    only in ours      OBST WALL XB 10.47,11.92,0,0.1,0,2.4       
    REAL    only in ours      OBST WALL XB 0,0.38,7.45,7.55,0,2.4        
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,0,2       
    REAL    only in ours      OBST WALL XB 2.16,3.97,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 4.56,6.24,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 6.94,10.4,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0,0.9    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,2,2.4    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0.9,2    
    REAL    only in ours      OBST WALL XB 11.26,11.92,7.45,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 11.82,11.92,0,1.4,0,2.4       
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0,0.9    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,2,2.4    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0.9,2    
    REAL    only in ours      OBST WALL XB 11.82,11.92,2.26,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 0,0.1,0,7.55,0,2.4            
    REAL    only in ours      OBST WALL XB 0,11.92,0,7.55,2.4,2.5        
    REAL    only in ours      OBST WALL XB 5.53,5.63,3.5,7.55,0,2.4      
    REAL    only in ours      OBST WALL XB 8.58,11.92,3.22,3.32,0,2.4    
    REAL    only in ours      OBST WALL XB 9.46,9.56,3.22,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.65,9.46,4.2,4.3,0,2.4       
    REAL    only in ours      OBST WALL XB 0,1.3,3.46,3.56,0,2.4         
    REAL    only in ours      OBST WALL XB 2.37,4.4,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 5.12,6.7,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 7.97,9.46,4.24,6.54,0,2.4     
    REAL    only in ours      OBST WALL XB 7.88,8.58,0.1,3.22,0,2.4      
    REAL    only in ours      OBST WALL XB 2.37,3.13,0.1,2.5,0,2.4       
    REAL    only in ours      OBST INERT XB 4.2,4.8,1.2,1.8,0,0.6        
    REAL    only in ours      VENT BURNER XB 4.2,4.8,1.2,1.8,0.6,0.6     
    REAL    only in ours      DEVC OPEN_G                                
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_F                                
    REAL    only in ours      DEVC OPEN_E                                
    REAL    only in ours      DEVC OPEN_BACK                             
    REAL    only in ours      DEVC OPEN_A                                
    REAL    only in ours      DEVC OPEN_B                                
    REAL    only in ours      DEVC OPEN_C                                
    REAL    only in ours      DEVC 1TC_BEDROOM1_1                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_2                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_3                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_4                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_HALLWAY_1                         
    REAL    only in ours      DEVC 4TC_HALLWAY_2                         
    REAL    only in ours      DEVC 4TC_HALLWAY_3                         
    REAL    only in ours      DEVC 4TC_HALLWAY_4                         
    REAL    only in ours      DEVC 5TC_LIVING_1                          
    REAL    only in ours      DEVC 5TC_LIVING_2                          
    REAL    only in ours      DEVC 5TC_LIVING_3                          
    REAL    only in ours      DEVC 5TC_LIVING_4                          
    REAL    only in ours      DEVC 6TC_DINING_1                          
    REAL    only in ours      DEVC 6TC_DINING_2                          
    REAL    only in ours      DEVC 6TC_DINING_3                          
    REAL    only in ours      DEVC 6TC_DINING_4                          
    REAL    only in ours      DEVC 7TC_KITCHEN_E_1                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_2                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_3                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_4                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_1                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_2                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_3                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_4                       
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  COLOR=BEIGE
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Single_Story_Gas_5.fds  -  201 real, 18 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=36,32,30 ours=139,95,32
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.2,3.4,-0.6,2.6,0,3 ours=-1,12.9,-1,8.5,0,3.2
    REAL    only in reference MULT MESH                                  
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 8.7,9.3,1.6,2.2,0.4,0.6     
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.025 ours=0.1
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference OBST WALL XB 0,14,0,0.1,0,2.4              
    REAL    only in reference OBST WALL XB 0,14,7.8,7.9,0,2.4            
    REAL    only in reference OBST WALL XB 0,0.1,0.1,7.8,0,2.4           
    REAL    only in reference OBST WALL XB 13.9,14,0.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 0,14,0,7.9,2.4,2.5            
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC KITCH DOOR TIMER                      
    REAL    only in reference DEVC BR1 WINDOW TIMER                      
    REAL    only in reference DEVC BR1 WIND 2 TIMER                      
    REAL    only in reference DEVC BR2 WINDOW TIMER                      
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference DEVC KIT WINDOW TIMER                      
    REAL    only in reference DEVC DR  WINDOW TIMER                      
    REAL    only in reference DEVC LR  WINDOW TIMER                      
    REAL    only in reference OBST DOOR XB 3.8,4.7,0,0.1,0,2             
    REAL    only in reference OBST DOOR XB 0.5,2.3,7.8,7.9,0,2           
    REAL    only in reference OBST WINDOW XB 4.5,5.4,7.8,7.9,1,2         
    REAL    only in reference OBST WINDOW XB 0.6,2.4,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 5.8,8.5,0,0.1,0.6,2         
    REAL    only in reference OBST WINDOW XB 11.6,12.5,0,0.1,0.6,2       
    REAL    only in reference OBST WINDOW XB 13.9,14,1.5,2.4,0.6,2       
    REAL    only in reference OBST WINDOW XB 12.1,13,7.8,7.9,0.6,2       
    REAL    only in reference OBST WINDOW XB 7.6,8.5,7.8,7.9,0.6,2       
    REAL    only in reference HOLE  XB 3.8,4.7,0,0.1,0,2                 
    REAL    only in reference HOLE  XB 0.5,2.3,7.8,7.9,0,2               
    REAL    only in reference HOLE  XB 4.5,5.4,7.8,7.9,1,2               
    REAL    only in reference HOLE  XB 0.6,2.4,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 5.8,8.5,0,0.1,0.6,2               
    REAL    only in reference HOLE  XB 11.6,12.5,0,0.1,0.6,2             
    REAL    only in reference HOLE  XB 13.9,14,1.5,2.4,0.6,2             
    REAL    only in reference HOLE  XB 12.1,13,7.8,7.9,0.6,2             
    REAL    only in reference HOLE  XB 7.6,8.5,7.8,7.9,0.6,2             
    REAL    only in reference OBST WALL XB 2.8,2.9,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 3.6,3.7,0.1,3,0,2.4           
    REAL    only in reference OBST WALL XB 2.9,3.6,2.9,3,0,2.4           
    REAL    only in reference OBST WALL XB 9.3,9.4,0.1,3.9,0,2.4         
    REAL    only in reference OBST WALL XB 10,10.1,0.1,3.8,0,2.4         
    REAL    only in reference OBST WALL XB 0.1,1.4,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 1.3,1.4,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 2.6,4.9,4,4.1,0,2.4           
    REAL    only in reference OBST WALL XB 4.9,5.7,4,4.1,2,2.4           
    REAL    only in reference OBST WALL XB 2.6,2.7,4.1,4.8,0,2.4         
    REAL    only in reference OBST WALL XB 5.7,8,4,4.1,0,2.4             
    REAL    only in reference OBST WALL XB 7.9,8,4.1,4.8,0,2.4           
    REAL    only in reference OBST WALL XB 6.5,6.6,4.1,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 7.9,11.1,4.8,4.9,0,2.4        
    REAL    only in reference HOLE  XB 8.5,9.2,4.8,4.9,0,2.1             
    REAL    only in reference OBST WALL XB 9.3,9.4,4.9,7.8,0,2.4         
    REAL    only in reference OBST WALL XB 11.1,11.2,3.9,7.8,0,2.4       
    REAL    only in reference OBST WALL XB 9.4,13.9,3.8,3.9,0,2.4        
    REAL    only in reference OBST WALL XB 12.3,12.4,3.9,4.6,0,2.4       
    REAL    only in reference HOLE  XB 11.1,11.2,4,4.7,0,2.1             
    REAL    only in reference HOLE  XB 10.2,11,3.8,3.9,0,2.1             
    REAL    only in reference VENT WALL XB 3.8,8.8,0.4,3.4,0,0           
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7BDPT                                 
    REAL    only in reference DEVC 7BDPV                                 
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.2 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB 0,0.47,0,0.1,0,2.4            
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 0.47,2.25,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 2.25,2.72,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 2.72,3.61,0,0.1,0,2           
    REAL    only in ours      OBST WALL XB 3.61,4.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0,0.9         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,2,2.4         
    REAL    only in ours      OBST WALL XB 4.62,7.29,0,0.1,0.9,2         
    REAL    only in ours      OBST WALL XB 7.29,9.62,0,0.1,0,2.4         
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0,0.9        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,2,2.4        
    REAL    only in ours      OBST WALL XB 9.62,10.47,0,0.1,0.9,2        
    REAL    only in ours      OBST WALL XB 10.47,11.92,0,0.1,0,2.4       
    REAL    only in ours      OBST WALL XB 0,0.38,7.45,7.55,0,2.4        
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 0.38,2.16,7.45,7.55,0,2       
    REAL    only in ours      OBST WALL XB 2.16,3.97,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 3.97,4.56,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 4.56,6.24,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0,0.9     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,2,2.4     
    REAL    only in ours      OBST WALL XB 6.24,6.94,7.45,7.55,0.9,2     
    REAL    only in ours      OBST WALL XB 6.94,10.4,7.45,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0,0.9    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,2,2.4    
    REAL    only in ours      OBST WALL XB 10.4,11.26,7.45,7.55,0.9,2    
    REAL    only in ours      OBST WALL XB 11.26,11.92,7.45,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 11.82,11.92,0,1.4,0,2.4       
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0,0.9    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,2,2.4    
    REAL    only in ours      OBST WALL XB 11.82,11.92,1.4,2.26,0.9,2    
    REAL    only in ours      OBST WALL XB 11.82,11.92,2.26,7.55,0,2.4   
    REAL    only in ours      OBST WALL XB 0,0.1,0,7.55,0,2.4            
    REAL    only in ours      OBST WALL XB 0,11.92,0,7.55,2.4,2.5        
    REAL    only in ours      OBST WALL XB 5.53,5.63,3.5,7.55,0,2.4      
    REAL    only in ours      OBST WALL XB 8.58,11.92,3.22,3.32,0,2.4    
    REAL    only in ours      OBST WALL XB 9.46,9.56,3.22,7.55,0,2.4     
    REAL    only in ours      OBST WALL XB 6.65,9.46,4.2,4.3,0,2.4       
    REAL    only in ours      OBST WALL XB 0,1.3,3.46,3.56,0,2.4         
    REAL    only in ours      OBST WALL XB 2.37,4.4,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 5.12,6.7,3.46,3.56,0,2.4      
    REAL    only in ours      OBST WALL XB 7.97,9.46,4.24,6.54,0,2.4     
    REAL    only in ours      OBST WALL XB 7.88,8.58,0.1,3.22,0,2.4      
    REAL    only in ours      OBST WALL XB 2.37,3.13,0.1,2.5,0,2.4       
    REAL    only in ours      OBST INERT XB 4.2,4.8,1.2,1.8,0,0.6        
    REAL    only in ours      VENT BURNER XB 4.2,4.8,1.2,1.8,0.6,0.6     
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_F                                
    REAL    only in ours      DEVC OPEN_BACK                             
    REAL    only in ours      DEVC OPEN_D                                
    REAL    only in ours      DEVC 1TC_BEDROOM1_1                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_2                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_3                        
    REAL    only in ours      DEVC 1TC_BEDROOM1_4                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_HALLWAY_1                         
    REAL    only in ours      DEVC 4TC_HALLWAY_2                         
    REAL    only in ours      DEVC 4TC_HALLWAY_3                         
    REAL    only in ours      DEVC 4TC_HALLWAY_4                         
    REAL    only in ours      DEVC 5TC_LIVING_1                          
    REAL    only in ours      DEVC 5TC_LIVING_2                          
    REAL    only in ours      DEVC 5TC_LIVING_3                          
    REAL    only in ours      DEVC 5TC_LIVING_4                          
    REAL    only in ours      DEVC 6TC_DINING_1                          
    REAL    only in ours      DEVC 6TC_DINING_2                          
    REAL    only in ours      DEVC 6TC_DINING_3                          
    REAL    only in ours      DEVC 6TC_DINING_4                          
    REAL    only in ours      DEVC 7TC_KITCHEN_E_1                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_2                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_3                       
    REAL    only in ours      DEVC 7TC_KITCHEN_E_4                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_1                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_2                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_3                       
    REAL    only in ours      DEVC 8TC_KITCHEN_W_4                       
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  COLOR=BEIGE
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Two_Story_Gas_1.fds  -  735 real, 16 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=32,31,32 ours=172,122,60
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.5,2.7,-1,2.1,-0.4,2.8 ours=-1.1,16.1,-1.1,11.1,0,6
    REAL    only in reference MULT MESH                                  
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference DEVC BR4 WINDOW TIMER                      
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 11.4,12,8.4,9,0.4,0.6       
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 80 ours=BEIGE
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.013 ours=0.1
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF CARPET                                
    REAL    only in reference VENT WALL XB 7.4,8.3,0.2,3.4,0.1,0.1       
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    only in reference OBST DOOR XB 7.4,8.3,0,0.1,0.1,2.2         
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,0.7,2.2 
    REAL    only in reference OBST WINDOW XB 9.6,11.4,10.3,10.4,0.7,2.2  
    REAL    only in reference OBST WINDOW XB 6.9,8.7,10.3,10.4,0.7,2.2   
    REAL    only in reference OBST DOOR XB 4.3,6.1,10.3,10.4,0.1,2.2     
    REAL    only in reference OBST WINDOW XB 0.3,1.2,10.3,10.4,1.3,2.1   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,0.7,2.2         
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 15.2,15.3,1.8,3.6,0.7,2.2   
    REAL    only in reference OBST WINDOW XB 0,0.1,9.1,10.1,1.3,2.2      
    REAL    only in reference OBST WINDOW XB 12.1,14,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,3.8,5.4 
    REAL    only in reference OBST WINDOW XB 3.3,5.1,10.3,10.4,3.8,5.4   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,3.8,5.3         
    REAL    only in reference OBST WINDOW XB 12.2,14,0,0.1,3.8,5.3       
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,3.8,5.3       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.5,3.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,0.1,2.1         
    REAL    only in reference OBST WALL XB 9,10.1,3.2,3.4,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,3.1,3.2,0.1,0.5        
    REAL    only in reference OBST WALL XB 9,10.1,3,3.1,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.8,2.9,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.7,2.8,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.6,2.7,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.7          
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.6,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.3,2.4,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.2,2.3,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.1,2.2,0.1,1.2        
    REAL    only in reference OBST WALL XB 9,10.1,2,2.1,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.9,2,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.7,1.9,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,1.6,1.7,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,3.4,3.5,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.5,0.1,1          
    REAL    only in reference OBST WALL XB 10.1,11.2,1.7,1.9,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.9,2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2,2.2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2.2,2.3,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.3,2.4,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.5,2.6,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.6,2.7,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.7,2.9,0.1,2.5     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.5       
    REAL    only in reference OBST WALL XB 10.1,11.2,3,3.1,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.1,3.2,0.1,2.7     
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.6,1.7,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.9     
    REAL    only in reference OBST WALL XB 9,11.2,0.1,1.7,0.1,1.6        
    REAL    only in reference OBST WALL XB 10.1,10.1,3.4,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.6,3.4,0.1,2.9     
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,1.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,7,1.3,1.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,0.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,1,1.3,0.1,2.6           
    REAL    only in reference OBST WALL XB 8.9,9,3.4,3.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,0.1,2.8         
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 1,1.1,2.6,3.7,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,4.4,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,2.1,2.6         
    REAL    only in reference OBST WALL XB 2.3,2.4,2.6,3.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 3,3.1,0.1,4.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 5,5.1,4.6,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 0.1,1.3,2.5,2.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.1,1,5.3,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1.3,2.1,2.5,2.6,2.1,2.6       
    REAL    only in reference OBST WALL XB 2,3,0.1,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 2.1,3,2.5,2.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 2.4,5.1,4.5,4.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,1.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,0.1,2.6      
    REAL    only in reference OBST WALL XB 12,12.2,6.9,7,0.1,2.6         
    REAL    only in reference OBST WALL XB 12.1,12.3,6.8,6.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 12.2,12.4,6.7,6.8,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.3,12.5,6.6,6.7,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.4,12.6,6.5,6.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.5,12.7,6.4,6.5,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.6,12.8,6.3,6.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.7,12.9,6.2,6.3,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.8,12.9,6.1,6.2,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.9,13,6.1,6.2,0.1,2.6       
    REAL    only in reference OBST WALL XB 12.9,13.1,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 13,13.2,5.9,6,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.1,13.3,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.2,13.4,5.7,5.8,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.3,13.5,5.6,5.7,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.5,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.6,5.5,5.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.5,13.6,5.9,6,0.1,2.6       
    REAL    only in reference OBST WALL XB 13.5,13.7,5.4,5.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,13.7,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,14,6,6.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 14.8,15.2,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,2.8,2.9         
    REAL    only in reference OBST WALL XB 0.1,1.1,5.3,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.1,6.7,7.8,10.3,1,1.1        
    REAL    only in reference OBST WALL XB 6.2,6.7,7.8,10.3,0.1,1        
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,0.1,0.7     
    REAL    only in reference OBST WALL XB 15.2,15.3,0,1.8,0.1,2.6       
    REAL    only in reference OBST WALL XB 15.2,15.3,3.6,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,2.2,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,0.1,2.6    
    REAL    only in reference OBST WALL XB 6.1,6.9,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,0.1,0.7     
    REAL    only in reference OBST WALL XB 8.7,9.6,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,0.1,0.7    
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,2.2,2.6    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,0.1,0.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.2,2.6   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 0,0.3,10.3,10.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,0.1,1.3     
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 1.2,4.3,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 4.3,6.1,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,0.1,1.3        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,9.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,10.1,10.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,2.2,2.6        
    REAL    only in reference OBST WALL XB 6.2,7,4.5,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 10.1,10.2,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.2,11.2,3.5,3.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 11.2,11.2,3.5,3.6,0.1,2.1     
    REAL    only in reference OBST WALL XB 11.2,11.3,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 12,12.1,7,7.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.9,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.7,13.8,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.2,7.4,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 7.4,8.3,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 8.3,12.1,0,0.1,0.1,2.6        
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,0.1,0.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.2,2.6           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.6,2.8         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.8,5.7        
    REAL    only in reference OBST WALL XB 11.4,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.5,11.6,6.6,6.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.7,6.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.8,6.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.9,7,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.9,12,7,7.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,11.4,10.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.8,3.8   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,5.4,5.7   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 6.2,15.2,10.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 0,6.2,10.3,10.4,2.6,2.8       
    REAL    only in reference OBST WALL XB 0,3.3,10.3,10.4,2.8,5.7       
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,2.8,3.8     
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,5.4,5.7     
    REAL    only in reference OBST WALL XB 5.1,6.2,10.3,10.4,2.8,5.7     
    REAL    only in reference OBST WALL XB 6.2,15.2,0,0.1,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,6.2,0,0.1,2.6,2.8           
    REAL    only in reference OBST WALL XB 6.2,12.2,0,0.1,2.8,5.7        
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.8,3.8           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,5.3,5.7           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 6.3,10.3,5.4,5.4,2.9,3.7      
    REAL    only in reference OBST WALL XB 10.3,10.4,5.5,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.5,5.6,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.6,5.7,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.7,5.8,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.8,5.9,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.9,6,6,2.9,3.7         
    REAL    only in reference OBST WALL XB 10.9,11,6.1,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11.1,6.2,6.2,2.9,3.7       
    REAL    only in reference OBST WALL XB 11.1,11.2,6.3,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,6.4,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.4,6.5,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.3,10.3,5.4,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.4,5.5,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.5,5.6,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.6,5.7,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.7,5.8,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.8,5.9,6,2.9,3.7       
    REAL    only in reference OBST WALL XB 10.9,10.9,6,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11,6.1,6.2,2.9,3.7         
    REAL    only in reference OBST WALL XB 11.1,11.1,6.2,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.2,6.3,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.3,6.4,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.2,3.4,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,4.5,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.3,4.4,4.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.2,2.3,4.3,4.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,4.4,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.1,4.2,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.5,2.6,4,4.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.6,2.7,3.9,4,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.7,2.8,3.8,3.9,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.8,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.9,3,3.6,3.7,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,3.1,0.1,3.5,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,5.3,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,3.6,4,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,4.8,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,5.2,4,4.8,4.9,5.7         
    REAL    only in reference OBST WALL XB 5.3,6.1,3.5,3.6,4.9,5.7       
    REAL    only in reference OBST WALL XB 6.1,6.2,3.5,3.6,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.3,5.1,5.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 1.3,2,5.1,5.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2,2.1,5.1,5.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.2,6.2,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,0.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,2.3,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.5,2.3,5.1,5.7       
    REAL    only in reference OBST WALL XB 0.1,2.2,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,5.3,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,6.2,6.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 2.1,2.2,6.3,7.1,4.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,6.2,5.3,5.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,5.4,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.6,2.8       
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.8,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.6,6.4,6.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.3,6.4,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.2,6.3,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.1,6.2,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.9,12,6,6.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,5.9,6,4.9,5.7         
    REAL    only in reference OBST WALL XB 12.1,12.2,5.8,5.9,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.5,5.7,5.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.3,5.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.6,5.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,5.5,5.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.4,12.6,5.8,5.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.5,12.7,5.9,6,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.6,12.8,6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.7,13,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.9,13,5.6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.4,12.2,3.5,3.6,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.3,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.6,4.1,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.8,5.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.1,4.8,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,3.2,3.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 13.2,13.3,3.3,3.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.8,2,2.9,3         
    REAL    only in reference OBST WALL XB 10.1,10.1,2,2.2,2.9,3.1       
    REAL    only in reference OBST WALL XB 10.1,10.1,2.2,2.4,2.9,3.2     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.4,2.6,2.9,3.3     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.6,2.8,2.9,3.4     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.8,3,2.9,3.5       
    REAL    only in reference OBST WALL XB 10.1,10.1,3,3.2,2.9,3.6       
    REAL    only in reference OBST WALL XB 10.1,10.1,3.2,3.4,2.9,3.7     
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.6,2.8       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.6,2.8     
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.8,2.9    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.8,2.9     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.6,2.8    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.6,2.8     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.8,2.9       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.8,2.9     
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.8,2.9    
    REAL    only in reference OBST WALL XB 7,10.1,3.4,3.4,2.9,3.7        
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,5.7,5.8         
    REAL    only in reference OBST WALL XB 2.3,2.4,4.3,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.2,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.6,4.1,4.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.7,4,4,2.9,4.9           
    REAL    only in reference OBST WALL XB 2.7,2.8,3.9,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.7,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.3,2.3,4.3,4.4,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.4,4.2,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.5,4.1,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.6,4,4.1,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.7,2.7,3.9,4,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.8,2.8,3.7,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 12.3,12.3,4.1,4.8,2.9,4.9     
    REAL    only in reference OBST WALL XB 2.1,2.1,6.3,7.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,0,0.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference PROP THCP                                  
    REAL    only in reference DEVC 10PT                                  
    REAL    only in reference DEVC 10TC                                  
    REAL    only in reference DEVC 11TC                                  
    REAL    only in reference DEVC 12TC                                  
    REAL    only in reference DEVC 13TC                                  
    REAL    only in reference DEVC 14TC                                  
    REAL    only in reference DEVC 15TC                                  
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8PT                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference DEVC 9PT                                   
    REAL    only in reference DEVC 9TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=3 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=7 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,0,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0,0.9           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0.9,2           
    REAL    only in ours      OBST WALL XB 1.85,3.6,-0.1,0,0,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0,0.9         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,2,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0.9,2         
    REAL    only in ours      OBST WALL XB 5.37,7.19,-0.1,0,0,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,2,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,0,2          
    REAL    only in ours      OBST WALL XB 8.09,12.01,-0.1,0,0,2.8       
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0,0.9      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2,2.8      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0.9,2      
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,0,2.8      
    REAL    only in ours      OBST WALL XB -0.1,0.21,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0,0.9   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0.9,2   
    REAL    only in ours      OBST WALL XB 1.05,4.16,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,0,2     
    REAL    only in ours      OBST WALL XB 5.94,6.8,10.12,10.22,0,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0,0.9    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,2,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0.9,2    
    REAL    only in ours      OBST WALL XB 8.57,9.47,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0,0.9  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,2,2.8  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0.9,2  
    REAL    only in ours      OBST WALL XB 11.25,13.08,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0,0.9 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0.9,2 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB -0.1,0,0,9.08,0,2.8           
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0,0.9        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,2,2.8        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0.9,2        
    REAL    only in ours      OBST WALL XB -0.1,0,9.92,10.12,0,2.8       
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,0,2.8     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,2.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2.8,3.7         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,4.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,3.7,4.8         
    REAL    only in ours      OBST WALL XB 1.85,3.66,-0.1,0,2.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,2.8,3.7      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,4.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,3.7,4.8      
    REAL    only in ours      OBST WALL XB 5.42,12.01,-0.1,0,2.8,5.6     
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2.8,3.7    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,4.8,5.6    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,3.7,4.8    
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,2.8,5.6    
    REAL    only in ours      OBST WALL XB -0.1,3.17,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 4.94,13.08,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB -0.1,0,0,10.12,2.8,5.6        
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB -0.1,15.12,-0.1,10.22,5.6,5.7 
    REAL    only in ours      OBST WALL XB 0,1,5.14,5.24,0,2.5           
    REAL    only in ours      OBST WALL XB 0.91,1,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.14,2.23,2.49,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 2.23,4.94,4.41,4.53,0,2.5     
    REAL    only in ours      OBST WALL XB 4.84,4.94,4.53,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 0,1.17,2.39,2.49,0,2.5        
    REAL    only in ours      OBST WALL XB 1.95,2.95,2.39,2.49,0,2.5     
    REAL    only in ours      OBST WALL XB 2.85,2.95,0,4.53,0,2.5        
    REAL    only in ours      OBST WALL XB 5.98,6.86,4.41,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,3.25,3.49,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,1.25,1.35,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.08,0,1.25,0,2.5        
    REAL    only in ours      OBST WALL XB 6.78,6.86,1.02,1.25,0,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0,0.24,0,2.5        
    REAL    only in ours      OBST WALL XB 8.7,8.84,0,3.49,0,2.5         
    REAL    only in ours      OBST WALL XB 9.88,10.02,1.3,3.35,0,2.5     
    REAL    only in ours      OBST WALL XB 9.88,11.22,3.35,3.49,0,2.5    
    REAL    only in ours      OBST WALL XB 11.07,11.22,0,3.35,0,2.5      
    REAL    only in ours      OBST WALL XB 11.86,12,6.98,10.12,0,2.5     
    REAL    only in ours      OBST WALL XB 13.69,15.02,5.14,5.28,0,2.5   
    REAL    only in ours      OBST WALL XB 1.17,1.95,2.39,2.49,2,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0.24,1.02,2,2.5     
    REAL    only in ours      OBST WALL XB 0,0.91,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.23,2.85,2.49,4.41,0,2.5     
    REAL    only in ours      OBST WALL XB 11.86,12,6.91,7.05,0,2.5      
    REAL    only in ours      OBST WALL XB 11.96,12.1,6.81,6.95,0,2.5    
    REAL    only in ours      OBST WALL XB 12.05,12.19,6.71,6.85,0,2.5   
    REAL    only in ours      OBST WALL XB 12.15,12.29,6.62,6.76,2,2.5   
    REAL    only in ours      OBST WALL XB 12.25,12.39,6.52,6.66,2,2.5   
    REAL    only in ours      OBST WALL XB 12.35,12.49,6.42,6.56,2,2.5   
    REAL    only in ours      OBST WALL XB 12.45,12.59,6.33,6.47,2,2.5   
    REAL    only in ours      OBST WALL XB 12.55,12.69,6.23,6.37,2,2.5   
    REAL    only in ours      OBST WALL XB 12.64,12.78,6.13,6.27,2,2.5   
    REAL    only in ours      OBST WALL XB 12.74,12.88,6.04,6.18,0,2.5   
    REAL    only in ours      OBST WALL XB 12.84,12.98,5.94,6.08,0,2.5   
    REAL    only in ours      OBST WALL XB 12.94,13.08,5.84,5.98,0,2.5   
    REAL    only in ours      OBST WALL XB 13.04,13.18,5.75,5.89,0,2.5   
    REAL    only in ours      OBST WALL XB 13.13,13.27,5.65,5.79,0,2.5   
    REAL    only in ours      OBST WALL XB 13.23,13.37,5.55,5.69,0,2.5   
    REAL    only in ours      OBST WALL XB 13.33,13.47,5.46,5.6,0,2.5    
    REAL    only in ours      OBST WALL XB 13.43,13.57,5.36,5.5,0,2.5    
    REAL    only in ours      OBST WALL XB 13.53,13.67,5.26,5.4,0,2.5    
    REAL    only in ours      OBST WALL XB 13.62,13.76,5.17,5.31,0,2.5   
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.2,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.86,3,0,3.46,2.8,5.6         
    REAL    only in ours      OBST WALL XB 2.93,10.04,3.4,3.54,2.8,5.6   
    REAL    only in ours      OBST WALL XB 6.04,6.18,5.14,10.12,2.8,5.6  
    REAL    only in ours      OBST WALL XB 5,6.18,5,5.14,2.8,5.6         
    REAL    only in ours      OBST WALL XB 5,5.15,4.7,5,2.8,5.6          
    REAL    only in ours      OBST WALL XB 5,5.15,3.46,3.94,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.86,12,6.92,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 12.93,13.07,5.62,6.33,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.2,15.02,5.49,5.62,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.19,12.33,3.12,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.19,15.02,3.02,3.16,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.09,11.22,0,3.54,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.09,11.29,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.13,12.19,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 6.04,6.18,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 6.89,7.02,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 9.89,10.04,1.31,3.46,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.33,15.02,3.16,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 5,5.15,3.94,4.7,4.8,5.6       
    REAL    only in ours      OBST WALL XB 11.29,12.13,3.4,3.54,4.8,5.6  
    REAL    only in ours      OBST WALL XB 6.18,10.22,4.98,5.15,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.86,12,6.85,6.99,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.77,11.91,6.75,6.89,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.68,11.82,6.65,6.79,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.6,11.74,6.56,6.7,2.8,5.6   
    REAL    only in ours      OBST WALL XB 11.51,11.65,6.46,6.6,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.42,11.56,6.36,6.5,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.25,11.39,6.17,6.31,2.8,3.8 
    REAL    only in ours      OBST WALL XB 11.16,11.3,6.08,6.22,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.07,11.21,5.99,6.13,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.99,11.13,5.89,6.03,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.9,11.04,5.8,5.94,2.8,3.8   
    REAL    only in ours      OBST WALL XB 10.81,10.95,5.71,5.85,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.73,10.87,5.62,5.76,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.64,10.78,5.52,5.66,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.55,10.69,5.43,5.57,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.47,10.61,5.34,5.48,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.38,10.52,5.25,5.39,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,5.6 
    REAL    only in ours      OBST WALL XB 10.22,10.36,5.06,5.2,2.8,5.6  
    REAL    only in ours      OBST WALL XB 10.15,10.29,4.97,5.11,2.8,5.6 
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.13,4.27,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.04,2.18,4.06,4.2,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.13,2.27,3.98,4.12,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.22,2.36,3.91,4.05,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.32,2.46,3.83,3.97,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.41,2.55,3.76,3.9,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.5,2.64,3.69,3.83,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.59,2.73,3.61,3.75,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.68,2.82,3.54,3.68,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.77,2.91,3.46,3.6,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.86,3,3.39,3.53,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.37,11.51,6.49,6.63,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.47,11.61,6.41,6.55,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.56,11.7,6.32,6.46,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.65,11.79,6.23,6.37,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.74,11.88,6.14,6.28,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.83,11.97,6.06,6.2,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.92,12.06,5.97,6.11,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.01,12.15,5.88,6.02,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.79,5.93,4.8,5.6  
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.58,5.72,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.2,12.34,5.67,5.81,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.3,12.44,5.75,5.89,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.4,12.54,5.84,5.98,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.5,12.64,5.92,6.06,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.6,12.74,6.01,6.15,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.7,12.84,6.09,6.23,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.8,12.94,6.18,6.32,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.9,13.04,6.26,6.4,2.8,5.6   
    REAL    only in ours      OBST WALL XB 0,7,0,3.5,2.5,2.8             
    REAL    only in ours      OBST WALL XB 11.1,15.02,0,3.5,2.5,2.8      
    REAL    only in ours      OBST WALL XB 11.1,15.02,6,6.1,2.5,2.8      
    REAL    only in ours      OBST WALL XB 0,15.02,3.5,5.1,2.5,2.8       
    REAL    only in ours      OBST WALL XB 0,6.2,5.1,10.12,2.5,2.8       
    REAL    only in ours      OBST WALL XB 10.3,15.02,5.1,5.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.4,15.02,5.2,5.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.5,15.02,5.3,5.4,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.6,15.02,5.4,5.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.7,15.02,5.5,5.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.8,15.02,5.6,5.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.9,15.02,5.8,5.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11,15.02,5.9,6,2.5,2.8        
    REAL    only in ours      OBST WALL XB 11.2,15.02,6.1,6.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.3,15.02,6.2,6.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.4,15.02,6.3,6.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.5,15.02,6.5,6.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.6,15.02,6.6,6.7,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.7,15.02,6.7,6.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.8,15.02,6.8,6.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.9,15.02,6.9,10.12,2.5,2.8  
    REAL    only in ours      OBST WALL XB 8.84,9.89,3.06,3.36,0,0.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.3,1.59,1.4,1.6  
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.77,3.06,0.2,0.4   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.59,1.89,1.6,1.8 
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.47,2.77,0.4,0.6   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.89,2.18,1.8,2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.18,2.47,0.6,0.8   
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.18,2.47,2,2.2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.89,2.18,0.8,1     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.47,2.77,2.2,2.4 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.59,1.89,1,1.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.77,3.06,2.4,2.6 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.3,1.59,1.2,1.4    
    REAL    only in ours      OBST WALL XB 10.04,11.07,3.06,3.36,2.6,2.8 
    REAL    only in ours      OBST WALL XB 8.84,11.07,0,1.3,1.2,1.4      
    REAL    only in ours      OBST INERT XB 7.3,7.9,6.7,7.3,0,0.6        
    REAL    only in ours      VENT BURNER XB 7.3,7.9,6.7,7.3,0.6,0.6     
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_K                                
    REAL    only in ours      DEVC OPEN_L                                
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_1                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_2                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_3                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_4                  
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_1                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_2                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_3                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_4                        
    REAL    only in ours      DEVC 5TC_HALL2_EAST_1                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_2                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_3                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_4                      
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_1                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_2                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_3                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_4                    
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_1                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_2                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_3                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_4                     
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_1                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_2                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_3                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_4                   
    REAL    only in ours      DEVC 9TC_DEN_1                             
    REAL    only in ours      DEVC 9TC_DEN_2                             
    REAL    only in ours      DEVC 9TC_DEN_3                             
    REAL    only in ours      DEVC 9TC_DEN_4                             
    REAL    only in ours      DEVC 10TC_LIVING_1                         
    REAL    only in ours      DEVC 10TC_LIVING_2                         
    REAL    only in ours      DEVC 10TC_LIVING_3                         
    REAL    only in ours      DEVC 10TC_LIVING_4                         
    REAL    only in ours      DEVC 11TC_UNDER_HALL_1                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_2                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_3                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_4                     
    REAL    only in ours      DEVC 12TC_FOYER_1                          
    REAL    only in ours      DEVC 12TC_FOYER_2                          
    REAL    only in ours      DEVC 12TC_FOYER_3                          
    REAL    only in ours      DEVC 12TC_FOYER_4                          
    REAL    only in ours      DEVC 13TC_DINING_1                         
    REAL    only in ours      DEVC 13TC_DINING_2                         
    REAL    only in ours      DEVC 13TC_DINING_3                         
    REAL    only in ours      DEVC 13TC_DINING_4                         
    REAL    only in ours      DEVC 14TC_LAUNDRY_1                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_2                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_3                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_4                        
    REAL    only in ours      DEVC 15TC_KITCHEN_1                        
    REAL    only in ours      DEVC 15TC_KITCHEN_2                        
    REAL    only in ours      DEVC 15TC_KITCHEN_3                        
    REAL    only in ours      DEVC 15TC_KITCHEN_4                        
    REAL    only in ours      DEVC 1PT_MASTER_BEDROOM                    
    REAL    only in ours      DEVC 2PT_BEDROOM2                          
    REAL    only in ours      DEVC 3PT_BEDROOM3                          
    REAL    only in ours      DEVC 4PT_BEDROOM4                          
    REAL    only in ours      DEVC 5PT_FRONT_CORRIDOR                    
    REAL    only in ours      DEVC 6PT_LIVING                            
    REAL    only in ours      DEVC 8PT_DEN                               
    REAL    only in ours      DEVC 9PT_FAMILY                            
    REAL    only in ours      DEVC 10PT_KITCHEN                          
    REAL    only in ours      DEVC 1BDP_FRONT                            
    REAL    only in ours      DEVC 2BDP_J                                
    REAL    only in ours      DEVC 3BDP_K                                
    REAL    only in ours      DEVC 4BDP_L                                
    REAL    only in ours      DEVC 5BDP_E                                
    REAL    only in ours      DEVC 6BDP_A                                
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Two_Story_Gas_4.fds  -  735 real, 16 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=32,31,32 ours=172,122,60
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.5,2.7,-1,2.1,-0.4,2.8 ours=-1.1,16.1,-1.1,11.1,0,6
    REAL    only in reference MULT MESH                                  
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC FR-W WINDOW TIMER                     
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference DEVC BR4 WINDOW TIMER                      
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 11.4,12,8.4,9,0.4,0.6       
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 80 ours=BEIGE
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.013 ours=0.1
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF CARPET                                
    REAL    only in reference VENT WALL XB 7.4,8.3,0.2,3.4,0.1,0.1       
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    only in reference OBST DOOR XB 7.4,8.3,0,0.1,0.1,2.2         
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,0.7,2.2 
    REAL    only in reference OBST WINDOW XB 9.6,11.4,10.3,10.4,0.7,2.2  
    REAL    only in reference OBST WINDOW XB 6.9,8.7,10.3,10.4,0.7,2.2   
    REAL    only in reference OBST DOOR XB 4.3,6.1,10.3,10.4,0.1,2.2     
    REAL    only in reference OBST WINDOW XB 0.3,1.2,10.3,10.4,1.3,2.1   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,0.7,2.2         
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 15.2,15.3,1.8,3.6,0.7,2.2   
    REAL    only in reference OBST WINDOW XB 0,0.1,9.1,10.1,1.3,2.2      
    REAL    only in reference OBST WINDOW XB 12.1,14,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,3.8,5.4 
    REAL    only in reference OBST WINDOW XB 3.3,5.1,10.3,10.4,3.8,5.4   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,3.8,5.3         
    REAL    only in reference OBST WINDOW XB 12.2,14,0,0.1,3.8,5.3       
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,3.8,5.3       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.5,3.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,0.1,2.1         
    REAL    only in reference OBST WALL XB 9,10.1,3.2,3.4,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,3.1,3.2,0.1,0.5        
    REAL    only in reference OBST WALL XB 9,10.1,3,3.1,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.8,2.9,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.7,2.8,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.6,2.7,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.7          
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.6,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.3,2.4,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.2,2.3,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.1,2.2,0.1,1.2        
    REAL    only in reference OBST WALL XB 9,10.1,2,2.1,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.9,2,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.7,1.9,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,1.6,1.7,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,3.4,3.5,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.5,0.1,1          
    REAL    only in reference OBST WALL XB 10.1,11.2,1.7,1.9,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.9,2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2,2.2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2.2,2.3,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.3,2.4,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.5,2.6,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.6,2.7,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.7,2.9,0.1,2.5     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.5       
    REAL    only in reference OBST WALL XB 10.1,11.2,3,3.1,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.1,3.2,0.1,2.7     
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.6,1.7,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.9     
    REAL    only in reference OBST WALL XB 9,11.2,0.1,1.7,0.1,1.6        
    REAL    only in reference OBST WALL XB 10.1,10.1,3.4,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.6,3.4,0.1,2.9     
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,1.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,7,1.3,1.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,0.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,1,1.3,0.1,2.6           
    REAL    only in reference OBST WALL XB 8.9,9,3.4,3.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,0.1,2.8         
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 1,1.1,2.6,3.7,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,4.4,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,2.1,2.6         
    REAL    only in reference OBST WALL XB 2.3,2.4,2.6,3.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 3,3.1,0.1,4.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 5,5.1,4.6,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 0.1,1.3,2.5,2.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.1,1,5.3,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1.3,2.1,2.5,2.6,2.1,2.6       
    REAL    only in reference OBST WALL XB 2,3,0.1,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 2.1,3,2.5,2.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 2.4,5.1,4.5,4.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,1.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,0.1,2.6      
    REAL    only in reference OBST WALL XB 12,12.2,6.9,7,0.1,2.6         
    REAL    only in reference OBST WALL XB 12.1,12.3,6.8,6.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 12.2,12.4,6.7,6.8,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.3,12.5,6.6,6.7,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.4,12.6,6.5,6.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.5,12.7,6.4,6.5,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.6,12.8,6.3,6.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.7,12.9,6.2,6.3,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.8,12.9,6.1,6.2,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.9,13,6.1,6.2,0.1,2.6       
    REAL    only in reference OBST WALL XB 12.9,13.1,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 13,13.2,5.9,6,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.1,13.3,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.2,13.4,5.7,5.8,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.3,13.5,5.6,5.7,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.5,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.6,5.5,5.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.5,13.6,5.9,6,0.1,2.6       
    REAL    only in reference OBST WALL XB 13.5,13.7,5.4,5.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,13.7,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,14,6,6.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 14.8,15.2,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,2.8,2.9         
    REAL    only in reference OBST WALL XB 0.1,1.1,5.3,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.1,6.7,7.8,10.3,1,1.1        
    REAL    only in reference OBST WALL XB 6.2,6.7,7.8,10.3,0.1,1        
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,0.1,0.7     
    REAL    only in reference OBST WALL XB 15.2,15.3,0,1.8,0.1,2.6       
    REAL    only in reference OBST WALL XB 15.2,15.3,3.6,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,2.2,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,0.1,2.6    
    REAL    only in reference OBST WALL XB 6.1,6.9,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,0.1,0.7     
    REAL    only in reference OBST WALL XB 8.7,9.6,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,0.1,0.7    
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,2.2,2.6    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,0.1,0.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.2,2.6   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 0,0.3,10.3,10.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,0.1,1.3     
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 1.2,4.3,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 4.3,6.1,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,0.1,1.3        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,9.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,10.1,10.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,2.2,2.6        
    REAL    only in reference OBST WALL XB 6.2,7,4.5,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 10.1,10.2,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.2,11.2,3.5,3.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 11.2,11.2,3.5,3.6,0.1,2.1     
    REAL    only in reference OBST WALL XB 11.2,11.3,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 12,12.1,7,7.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.9,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.7,13.8,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.2,7.4,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 7.4,8.3,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 8.3,12.1,0,0.1,0.1,2.6        
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,0.1,0.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.2,2.6           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.6,2.8         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.8,5.7        
    REAL    only in reference OBST WALL XB 11.4,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.5,11.6,6.6,6.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.7,6.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.8,6.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.9,7,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.9,12,7,7.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,11.4,10.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.8,3.8   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,5.4,5.7   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 6.2,15.2,10.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 0,6.2,10.3,10.4,2.6,2.8       
    REAL    only in reference OBST WALL XB 0,3.3,10.3,10.4,2.8,5.7       
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,2.8,3.8     
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,5.4,5.7     
    REAL    only in reference OBST WALL XB 5.1,6.2,10.3,10.4,2.8,5.7     
    REAL    only in reference OBST WALL XB 6.2,15.2,0,0.1,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,6.2,0,0.1,2.6,2.8           
    REAL    only in reference OBST WALL XB 6.2,12.2,0,0.1,2.8,5.7        
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.8,3.8           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,5.3,5.7           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 6.3,10.3,5.4,5.4,2.9,3.7      
    REAL    only in reference OBST WALL XB 10.3,10.4,5.5,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.5,5.6,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.6,5.7,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.7,5.8,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.8,5.9,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.9,6,6,2.9,3.7         
    REAL    only in reference OBST WALL XB 10.9,11,6.1,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11.1,6.2,6.2,2.9,3.7       
    REAL    only in reference OBST WALL XB 11.1,11.2,6.3,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,6.4,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.4,6.5,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.3,10.3,5.4,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.4,5.5,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.5,5.6,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.6,5.7,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.7,5.8,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.8,5.9,6,2.9,3.7       
    REAL    only in reference OBST WALL XB 10.9,10.9,6,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11,6.1,6.2,2.9,3.7         
    REAL    only in reference OBST WALL XB 11.1,11.1,6.2,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.2,6.3,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.3,6.4,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.2,3.4,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,4.5,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.3,4.4,4.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.2,2.3,4.3,4.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,4.4,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.1,4.2,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.5,2.6,4,4.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.6,2.7,3.9,4,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.7,2.8,3.8,3.9,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.8,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.9,3,3.6,3.7,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,3.1,0.1,3.5,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,5.3,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,3.6,4,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,4.8,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,5.2,4,4.8,4.9,5.7         
    REAL    only in reference OBST WALL XB 5.3,6.1,3.5,3.6,4.9,5.7       
    REAL    only in reference OBST WALL XB 6.1,6.2,3.5,3.6,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.3,5.1,5.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 1.3,2,5.1,5.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2,2.1,5.1,5.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.2,6.2,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,0.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,2.3,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.5,2.3,5.1,5.7       
    REAL    only in reference OBST WALL XB 0.1,2.2,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,5.3,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,6.2,6.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 2.1,2.2,6.3,7.1,4.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,6.2,5.3,5.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,5.4,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.6,2.8       
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.8,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.6,6.4,6.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.3,6.4,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.2,6.3,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.1,6.2,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.9,12,6,6.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,5.9,6,4.9,5.7         
    REAL    only in reference OBST WALL XB 12.1,12.2,5.8,5.9,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.5,5.7,5.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.3,5.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.6,5.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,5.5,5.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.4,12.6,5.8,5.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.5,12.7,5.9,6,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.6,12.8,6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.7,13,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.9,13,5.6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.4,12.2,3.5,3.6,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.3,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.6,4.1,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.8,5.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.1,4.8,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,3.2,3.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 13.2,13.3,3.3,3.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.8,2,2.9,3         
    REAL    only in reference OBST WALL XB 10.1,10.1,2,2.2,2.9,3.1       
    REAL    only in reference OBST WALL XB 10.1,10.1,2.2,2.4,2.9,3.2     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.4,2.6,2.9,3.3     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.6,2.8,2.9,3.4     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.8,3,2.9,3.5       
    REAL    only in reference OBST WALL XB 10.1,10.1,3,3.2,2.9,3.6       
    REAL    only in reference OBST WALL XB 10.1,10.1,3.2,3.4,2.9,3.7     
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.6,2.8       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.6,2.8     
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.8,2.9    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.8,2.9     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.6,2.8    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.6,2.8     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.8,2.9       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.8,2.9     
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.8,2.9    
    REAL    only in reference OBST WALL XB 7,10.1,3.4,3.4,2.9,3.7        
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,5.7,5.8         
    REAL    only in reference OBST WALL XB 2.3,2.4,4.3,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.2,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.6,4.1,4.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.7,4,4,2.9,4.9           
    REAL    only in reference OBST WALL XB 2.7,2.8,3.9,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.7,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.3,2.3,4.3,4.4,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.4,4.2,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.5,4.1,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.6,4,4.1,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.7,2.7,3.9,4,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.8,2.8,3.7,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 12.3,12.3,4.1,4.8,2.9,4.9     
    REAL    only in reference OBST WALL XB 2.1,2.1,6.3,7.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,0,0.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference PROP THCP                                  
    REAL    only in reference DEVC 10PT                                  
    REAL    only in reference DEVC 10TC                                  
    REAL    only in reference DEVC 11TC                                  
    REAL    only in reference DEVC 12TC                                  
    REAL    only in reference DEVC 13TC                                  
    REAL    only in reference DEVC 14TC                                  
    REAL    only in reference DEVC 15TC                                  
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8PT                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference DEVC 9PT                                   
    REAL    only in reference DEVC 9TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,0,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0,0.9           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0.9,2           
    REAL    only in ours      OBST WALL XB 1.85,3.6,-0.1,0,0,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0,0.9         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,2,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0.9,2         
    REAL    only in ours      OBST WALL XB 5.37,7.19,-0.1,0,0,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,2,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,0,2          
    REAL    only in ours      OBST WALL XB 8.09,12.01,-0.1,0,0,2.8       
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0,0.9      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2,2.8      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0.9,2      
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,0,2.8      
    REAL    only in ours      OBST WALL XB -0.1,0.21,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0,0.9   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0.9,2   
    REAL    only in ours      OBST WALL XB 1.05,4.16,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,0,2     
    REAL    only in ours      OBST WALL XB 5.94,6.8,10.12,10.22,0,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0,0.9    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,2,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0.9,2    
    REAL    only in ours      OBST WALL XB 8.57,9.47,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0,0.9  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,2,2.8  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0.9,2  
    REAL    only in ours      OBST WALL XB 11.25,13.08,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0,0.9 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0.9,2 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB -0.1,0,0,9.08,0,2.8           
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0,0.9        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,2,2.8        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0.9,2        
    REAL    only in ours      OBST WALL XB -0.1,0,9.92,10.12,0,2.8       
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,0,2.8     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,2.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2.8,3.7         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,4.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,3.7,4.8         
    REAL    only in ours      OBST WALL XB 1.85,3.66,-0.1,0,2.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,2.8,3.7      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,4.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,3.7,4.8      
    REAL    only in ours      OBST WALL XB 5.42,12.01,-0.1,0,2.8,5.6     
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2.8,3.7    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,4.8,5.6    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,3.7,4.8    
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,2.8,5.6    
    REAL    only in ours      OBST WALL XB -0.1,3.17,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 4.94,13.08,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB -0.1,0,0,10.12,2.8,5.6        
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB -0.1,15.12,-0.1,10.22,5.6,5.7 
    REAL    only in ours      OBST WALL XB 0,1,5.14,5.24,0,2.5           
    REAL    only in ours      OBST WALL XB 0.91,1,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.14,2.23,2.49,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 2.23,4.94,4.41,4.53,0,2.5     
    REAL    only in ours      OBST WALL XB 4.84,4.94,4.53,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 0,1.17,2.39,2.49,0,2.5        
    REAL    only in ours      OBST WALL XB 1.95,2.95,2.39,2.49,0,2.5     
    REAL    only in ours      OBST WALL XB 2.85,2.95,0,4.53,0,2.5        
    REAL    only in ours      OBST WALL XB 5.98,6.86,4.41,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,3.25,3.49,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,1.25,1.35,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.08,0,1.25,0,2.5        
    REAL    only in ours      OBST WALL XB 6.78,6.86,1.02,1.25,0,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0,0.24,0,2.5        
    REAL    only in ours      OBST WALL XB 8.7,8.84,0,3.49,0,2.5         
    REAL    only in ours      OBST WALL XB 9.88,10.02,1.3,3.35,0,2.5     
    REAL    only in ours      OBST WALL XB 9.88,11.22,3.35,3.49,0,2.5    
    REAL    only in ours      OBST WALL XB 11.07,11.22,0,3.35,0,2.5      
    REAL    only in ours      OBST WALL XB 11.86,12,6.98,10.12,0,2.5     
    REAL    only in ours      OBST WALL XB 13.69,15.02,5.14,5.28,0,2.5   
    REAL    only in ours      OBST WALL XB 1.17,1.95,2.39,2.49,2,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0.24,1.02,2,2.5     
    REAL    only in ours      OBST WALL XB 0,0.91,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.23,2.85,2.49,4.41,0,2.5     
    REAL    only in ours      OBST WALL XB 11.86,12,6.91,7.05,0,2.5      
    REAL    only in ours      OBST WALL XB 11.96,12.1,6.81,6.95,0,2.5    
    REAL    only in ours      OBST WALL XB 12.05,12.19,6.71,6.85,0,2.5   
    REAL    only in ours      OBST WALL XB 12.15,12.29,6.62,6.76,2,2.5   
    REAL    only in ours      OBST WALL XB 12.25,12.39,6.52,6.66,2,2.5   
    REAL    only in ours      OBST WALL XB 12.35,12.49,6.42,6.56,2,2.5   
    REAL    only in ours      OBST WALL XB 12.45,12.59,6.33,6.47,2,2.5   
    REAL    only in ours      OBST WALL XB 12.55,12.69,6.23,6.37,2,2.5   
    REAL    only in ours      OBST WALL XB 12.64,12.78,6.13,6.27,2,2.5   
    REAL    only in ours      OBST WALL XB 12.74,12.88,6.04,6.18,0,2.5   
    REAL    only in ours      OBST WALL XB 12.84,12.98,5.94,6.08,0,2.5   
    REAL    only in ours      OBST WALL XB 12.94,13.08,5.84,5.98,0,2.5   
    REAL    only in ours      OBST WALL XB 13.04,13.18,5.75,5.89,0,2.5   
    REAL    only in ours      OBST WALL XB 13.13,13.27,5.65,5.79,0,2.5   
    REAL    only in ours      OBST WALL XB 13.23,13.37,5.55,5.69,0,2.5   
    REAL    only in ours      OBST WALL XB 13.33,13.47,5.46,5.6,0,2.5    
    REAL    only in ours      OBST WALL XB 13.43,13.57,5.36,5.5,0,2.5    
    REAL    only in ours      OBST WALL XB 13.53,13.67,5.26,5.4,0,2.5    
    REAL    only in ours      OBST WALL XB 13.62,13.76,5.17,5.31,0,2.5   
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.2,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.86,3,0,3.46,2.8,5.6         
    REAL    only in ours      OBST WALL XB 2.93,10.04,3.4,3.54,2.8,5.6   
    REAL    only in ours      OBST WALL XB 6.04,6.18,5.14,10.12,2.8,5.6  
    REAL    only in ours      OBST WALL XB 5,6.18,5,5.14,2.8,5.6         
    REAL    only in ours      OBST WALL XB 5,5.15,4.7,5,2.8,5.6          
    REAL    only in ours      OBST WALL XB 5,5.15,3.46,3.94,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.86,12,6.92,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 12.93,13.07,5.62,6.33,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.2,15.02,5.49,5.62,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.19,12.33,3.12,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.19,15.02,3.02,3.16,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.09,11.22,0,3.54,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.09,11.29,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.13,12.19,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 6.04,6.18,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 6.89,7.02,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 9.89,10.04,1.31,3.46,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.33,15.02,3.16,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 5,5.15,3.94,4.7,4.8,5.6       
    REAL    only in ours      OBST WALL XB 11.29,12.13,3.4,3.54,4.8,5.6  
    REAL    only in ours      OBST WALL XB 6.18,10.22,4.98,5.15,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.86,12,6.85,6.99,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.77,11.91,6.75,6.89,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.68,11.82,6.65,6.79,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.6,11.74,6.56,6.7,2.8,5.6   
    REAL    only in ours      OBST WALL XB 11.51,11.65,6.46,6.6,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.42,11.56,6.36,6.5,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.25,11.39,6.17,6.31,2.8,3.8 
    REAL    only in ours      OBST WALL XB 11.16,11.3,6.08,6.22,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.07,11.21,5.99,6.13,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.99,11.13,5.89,6.03,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.9,11.04,5.8,5.94,2.8,3.8   
    REAL    only in ours      OBST WALL XB 10.81,10.95,5.71,5.85,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.73,10.87,5.62,5.76,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.64,10.78,5.52,5.66,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.55,10.69,5.43,5.57,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.47,10.61,5.34,5.48,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.38,10.52,5.25,5.39,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,5.6 
    REAL    only in ours      OBST WALL XB 10.22,10.36,5.06,5.2,2.8,5.6  
    REAL    only in ours      OBST WALL XB 10.15,10.29,4.97,5.11,2.8,5.6 
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.13,4.27,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.04,2.18,4.06,4.2,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.13,2.27,3.98,4.12,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.22,2.36,3.91,4.05,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.32,2.46,3.83,3.97,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.41,2.55,3.76,3.9,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.5,2.64,3.69,3.83,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.59,2.73,3.61,3.75,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.68,2.82,3.54,3.68,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.77,2.91,3.46,3.6,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.86,3,3.39,3.53,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.37,11.51,6.49,6.63,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.47,11.61,6.41,6.55,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.56,11.7,6.32,6.46,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.65,11.79,6.23,6.37,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.74,11.88,6.14,6.28,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.83,11.97,6.06,6.2,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.92,12.06,5.97,6.11,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.01,12.15,5.88,6.02,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.79,5.93,4.8,5.6  
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.58,5.72,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.2,12.34,5.67,5.81,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.3,12.44,5.75,5.89,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.4,12.54,5.84,5.98,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.5,12.64,5.92,6.06,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.6,12.74,6.01,6.15,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.7,12.84,6.09,6.23,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.8,12.94,6.18,6.32,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.9,13.04,6.26,6.4,2.8,5.6   
    REAL    only in ours      OBST WALL XB 0,7,0,3.5,2.5,2.8             
    REAL    only in ours      OBST WALL XB 11.1,15.02,0,3.5,2.5,2.8      
    REAL    only in ours      OBST WALL XB 11.1,15.02,6,6.1,2.5,2.8      
    REAL    only in ours      OBST WALL XB 0,15.02,3.5,5.1,2.5,2.8       
    REAL    only in ours      OBST WALL XB 0,6.2,5.1,10.12,2.5,2.8       
    REAL    only in ours      OBST WALL XB 10.3,15.02,5.1,5.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.4,15.02,5.2,5.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.5,15.02,5.3,5.4,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.6,15.02,5.4,5.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.7,15.02,5.5,5.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.8,15.02,5.6,5.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.9,15.02,5.8,5.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11,15.02,5.9,6,2.5,2.8        
    REAL    only in ours      OBST WALL XB 11.2,15.02,6.1,6.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.3,15.02,6.2,6.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.4,15.02,6.3,6.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.5,15.02,6.5,6.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.6,15.02,6.6,6.7,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.7,15.02,6.7,6.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.8,15.02,6.8,6.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.9,15.02,6.9,10.12,2.5,2.8  
    REAL    only in ours      OBST WALL XB 8.84,9.89,3.06,3.36,0,0.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.3,1.59,1.4,1.6  
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.77,3.06,0.2,0.4   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.59,1.89,1.6,1.8 
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.47,2.77,0.4,0.6   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.89,2.18,1.8,2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.18,2.47,0.6,0.8   
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.18,2.47,2,2.2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.89,2.18,0.8,1     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.47,2.77,2.2,2.4 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.59,1.89,1,1.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.77,3.06,2.4,2.6 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.3,1.59,1.2,1.4    
    REAL    only in ours      OBST WALL XB 10.04,11.07,3.06,3.36,2.6,2.8 
    REAL    only in ours      OBST WALL XB 8.84,11.07,0,1.3,1.2,1.4      
    REAL    only in ours      OBST INERT XB 7.3,7.9,6.7,7.3,0,0.6        
    REAL    only in ours      VENT BURNER XB 7.3,7.9,6.7,7.3,0.6,0.6     
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_B                                
    REAL    only in ours      DEVC OPEN_K                                
    REAL    only in ours      DEVC OPEN_L                                
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_1                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_2                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_3                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_4                  
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_1                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_2                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_3                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_4                        
    REAL    only in ours      DEVC 5TC_HALL2_EAST_1                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_2                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_3                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_4                      
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_1                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_2                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_3                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_4                    
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_1                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_2                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_3                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_4                     
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_1                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_2                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_3                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_4                   
    REAL    only in ours      DEVC 9TC_DEN_1                             
    REAL    only in ours      DEVC 9TC_DEN_2                             
    REAL    only in ours      DEVC 9TC_DEN_3                             
    REAL    only in ours      DEVC 9TC_DEN_4                             
    REAL    only in ours      DEVC 10TC_LIVING_1                         
    REAL    only in ours      DEVC 10TC_LIVING_2                         
    REAL    only in ours      DEVC 10TC_LIVING_3                         
    REAL    only in ours      DEVC 10TC_LIVING_4                         
    REAL    only in ours      DEVC 11TC_UNDER_HALL_1                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_2                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_3                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_4                     
    REAL    only in ours      DEVC 12TC_FOYER_1                          
    REAL    only in ours      DEVC 12TC_FOYER_2                          
    REAL    only in ours      DEVC 12TC_FOYER_3                          
    REAL    only in ours      DEVC 12TC_FOYER_4                          
    REAL    only in ours      DEVC 13TC_DINING_1                         
    REAL    only in ours      DEVC 13TC_DINING_2                         
    REAL    only in ours      DEVC 13TC_DINING_3                         
    REAL    only in ours      DEVC 13TC_DINING_4                         
    REAL    only in ours      DEVC 14TC_LAUNDRY_1                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_2                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_3                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_4                        
    REAL    only in ours      DEVC 15TC_KITCHEN_1                        
    REAL    only in ours      DEVC 15TC_KITCHEN_2                        
    REAL    only in ours      DEVC 15TC_KITCHEN_3                        
    REAL    only in ours      DEVC 15TC_KITCHEN_4                        
    REAL    only in ours      DEVC 1PT_MASTER_BEDROOM                    
    REAL    only in ours      DEVC 2PT_BEDROOM2                          
    REAL    only in ours      DEVC 3PT_BEDROOM3                          
    REAL    only in ours      DEVC 4PT_BEDROOM4                          
    REAL    only in ours      DEVC 5PT_FRONT_CORRIDOR                    
    REAL    only in ours      DEVC 6PT_LIVING                            
    REAL    only in ours      DEVC 8PT_DEN                               
    REAL    only in ours      DEVC 9PT_FAMILY                            
    REAL    only in ours      DEVC 10PT_KITCHEN                          
    REAL    only in ours      DEVC 1BDP_FRONT                            
    REAL    only in ours      DEVC 2BDP_J                                
    REAL    only in ours      DEVC 3BDP_K                                
    REAL    only in ours      DEVC 4BDP_L                                
    REAL    only in ours      DEVC 5BDP_E                                
    REAL    only in ours      DEVC 6BDP_A                                
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Two_Story_Gas_6.fds  -  740 real, 16 benign

    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    differs           MESH#1                                     IJK: ref=32,31,32 ours=172,122,60
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.5,2.7,-1,2.1,-0.4,2.8 ours=-1.1,16.1,-1.1,11.1,0,6
    REAL    only in reference MULT MESH                                  
    REAL    only in reference DEVC FRONT DOOR TIMER                      
    REAL    only in reference DEVC KITCHEN WINDOW TIMER                  
    REAL    only in reference DEVC BR3 WINDOW TIMER                      
    REAL    only in reference REAC#1 METHANE                             
    REAL    differs           SURF BURNER                                RAMP_Q: ref=BURNER ours=BRAMP
    REAL    only in reference OBST BURNER XB 11.4,12,8.4,9,0.4,0.6       
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=GRAY 80 ours=BEIGE
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.013 ours=0.1
    REAL    only in reference SURF WINDOW                                
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference SURF CARPET                                
    REAL    only in reference VENT WALL XB 7.4,8.3,0.2,3.4,0.1,0.1       
    REAL    only in reference HVAC FLOOR LEAK                            
    REAL    only in reference OBST DOOR XB 7.4,8.3,0,0.1,0.1,2.2         
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,0.7,2.2 
    REAL    only in reference OBST WINDOW XB 9.6,11.4,10.3,10.4,0.7,2.2  
    REAL    only in reference OBST WINDOW XB 6.9,8.7,10.3,10.4,0.7,2.2   
    REAL    only in reference OBST DOOR XB 4.3,6.1,10.3,10.4,0.1,2.2     
    REAL    only in reference OBST WINDOW XB 0.3,1.2,10.3,10.4,1.3,2.1   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,0.7,2.2         
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 15.2,15.3,1.8,3.6,0.7,2.2   
    REAL    only in reference OBST WINDOW XB 0,0.1,9.1,10.1,1.3,2.2      
    REAL    only in reference OBST WINDOW XB 12.1,14,0,0.1,0.7,2.2       
    REAL    only in reference OBST WINDOW XB 13.2,14.1,10.3,10.4,3.8,5.4 
    REAL    only in reference OBST WINDOW XB 3.3,5.1,10.3,10.4,3.8,5.4   
    REAL    only in reference OBST WINDOW XB 1.1,2,0,0.1,3.8,5.3         
    REAL    only in reference OBST WINDOW XB 12.2,14,0,0.1,3.8,5.3       
    REAL    only in reference OBST WINDOW XB 3.7,5.6,0,0.1,3.8,5.3       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.5,3.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,0.1,2.1         
    REAL    only in reference OBST WALL XB 9,10.1,3.2,3.4,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,3.1,3.2,0.1,0.5        
    REAL    only in reference OBST WALL XB 9,10.1,3,3.1,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.5          
    REAL    only in reference OBST WALL XB 9,10.1,2.8,2.9,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.7,2.8,0.1,0.7        
    REAL    only in reference OBST WALL XB 9,10.1,2.6,2.7,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.9,3,0.1,0.7          
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.6,0.1,0.8        
    REAL    only in reference OBST WALL XB 9,10.1,2.3,2.4,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.2,2.3,0.1,1          
    REAL    only in reference OBST WALL XB 9,10.1,2.1,2.2,0.1,1.2        
    REAL    only in reference OBST WALL XB 9,10.1,2,2.1,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.9,2,0.1,1.2          
    REAL    only in reference OBST WALL XB 9,10.1,1.7,1.9,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,1.6,1.7,0.1,1.4        
    REAL    only in reference OBST WALL XB 9,10.1,3.4,3.5,0.1,0.3        
    REAL    only in reference OBST WALL XB 9,10.1,2.4,2.5,0.1,1          
    REAL    only in reference OBST WALL XB 10.1,11.2,1.7,1.9,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.9,2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2,2.2,0.1,2         
    REAL    only in reference OBST WALL XB 10.1,11.2,2.2,2.3,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.3,2.4,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.5,2.6,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.6,2.7,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.7,2.9,0.1,2.5     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.5       
    REAL    only in reference OBST WALL XB 10.1,11.2,3,3.1,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.1,3.2,0.1,2.7     
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,1.6,1.7,0.1,1.8     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.4,2.5,0.1,2.3     
    REAL    only in reference OBST WALL XB 10.1,11.2,2.9,3,0.1,2.7       
    REAL    only in reference OBST WALL XB 10.1,11.2,3.2,3.5,0.1,2.9     
    REAL    only in reference OBST WALL XB 9,11.2,0.1,1.7,0.1,1.6        
    REAL    only in reference OBST WALL XB 10.1,10.1,3.4,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.6,3.4,0.1,2.9     
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,1.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,7,1.3,1.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,0.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.9,7,1,1.3,0.1,2.6           
    REAL    only in reference OBST WALL XB 8.9,9,3.4,3.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,0.1,2.8         
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 1,1.1,2.6,3.7,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,4.4,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1,1.1,3.7,4.4,2.1,2.6         
    REAL    only in reference OBST WALL XB 2.3,2.4,2.6,3.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 3,3.1,0.1,4.5,0.1,2.6         
    REAL    only in reference OBST WALL XB 5,5.1,4.6,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 0.1,1.3,2.5,2.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.1,1,5.3,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 1.3,2.1,2.5,2.6,2.1,2.6       
    REAL    only in reference OBST WALL XB 2,3,0.1,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 2.1,3,2.5,2.6,0.1,2.6         
    REAL    only in reference OBST WALL XB 2.4,5.1,4.5,4.6,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,1.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,0.1,2.6      
    REAL    only in reference OBST WALL XB 12,12.2,6.9,7,0.1,2.6         
    REAL    only in reference OBST WALL XB 12.1,12.3,6.8,6.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 12.2,12.4,6.7,6.8,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.3,12.5,6.6,6.7,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.4,12.6,6.5,6.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.5,12.7,6.4,6.5,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.6,12.8,6.3,6.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.7,12.9,6.2,6.3,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.8,12.9,6.1,6.2,2.1,2.6     
    REAL    only in reference OBST WALL XB 12.9,13,6.1,6.2,0.1,2.6       
    REAL    only in reference OBST WALL XB 12.9,13.1,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 13,13.2,5.9,6,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.1,13.3,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.2,13.4,5.7,5.8,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.3,13.5,5.6,5.7,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.5,5.8,5.9,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.4,13.6,5.5,5.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.5,13.6,5.9,6,0.1,2.6       
    REAL    only in reference OBST WALL XB 13.5,13.7,5.4,5.5,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,13.7,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 13.6,14,6,6.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.8,15.2,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 14.8,15.2,6,6.1,0.1,2.6       
    REAL    only in reference OBST WALL XB 8.9,9,0.1,3.4,2.8,2.9         
    REAL    only in reference OBST WALL XB 0.1,1.1,5.3,5.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 6.1,6.7,7.8,10.3,1,1.1        
    REAL    only in reference OBST WALL XB 6.2,6.7,7.8,10.3,0.1,1        
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,0.1,0.7     
    REAL    only in reference OBST WALL XB 15.2,15.3,0,1.8,0.1,2.6       
    REAL    only in reference OBST WALL XB 15.2,15.3,3.6,5.3,0.1,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,1.8,3.6,2.2,2.6     
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,0.1,2.6    
    REAL    only in reference OBST WALL XB 6.1,6.9,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 6.9,8.7,10.3,10.4,0.1,0.7     
    REAL    only in reference OBST WALL XB 8.7,9.6,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,0.1,0.7    
    REAL    only in reference OBST WALL XB 9.6,11.4,10.3,10.4,2.2,2.6    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,0.1,0.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.2,2.6   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,0.1,2.6   
    REAL    only in reference OBST WALL XB 0,0.3,10.3,10.4,0.1,2.6       
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,0.1,1.3     
    REAL    only in reference OBST WALL XB 0.3,1.2,10.3,10.4,2.1,2.6     
    REAL    only in reference OBST WALL XB 1.2,4.3,10.3,10.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 4.3,6.1,10.3,10.4,2.2,2.6     
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,0.1,1.3        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,9.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,10.1,10.3,0.1,2.6       
    REAL    only in reference OBST WALL XB 0,0.1,9.1,10.1,2.2,2.6        
    REAL    only in reference OBST WALL XB 6.2,7,4.5,5.4,0.1,2.6         
    REAL    only in reference OBST WALL XB 10.1,10.2,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 10.2,11.2,3.5,3.6,2.1,2.6     
    REAL    only in reference OBST WALL XB 11.2,11.2,3.5,3.6,0.1,2.1     
    REAL    only in reference OBST WALL XB 11.2,11.3,3.5,3.6,0.1,2.6     
    REAL    only in reference OBST WALL XB 12,12.1,7,7.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.9,0.1,2.6         
    REAL    only in reference OBST WALL XB 13.7,13.8,5.3,5.4,0.1,2.6     
    REAL    only in reference OBST WALL XB 6.2,7.4,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 7.4,8.3,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 8.3,12.1,0,0.1,0.1,2.6        
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 12.1,14,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,0.1,0.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.2,2.6           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,0.1,2.6           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,0.1,0.7         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.2,2.6         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,0.1,2.6         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.6,2.8         
    REAL    only in reference OBST WALL XB 0,0.1,0.1,5.3,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,0.1,5.3,10.3,2.8,5.7        
    REAL    only in reference OBST WALL XB 11.4,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.5,11.6,6.6,6.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.7,6.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.8,6.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.9,7,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.9,12,7,7.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,11.4,10.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 11.4,13.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,2.8,3.8   
    REAL    only in reference OBST WALL XB 13.2,14.1,10.3,10.4,5.4,5.7   
    REAL    only in reference OBST WALL XB 14.1,15.2,10.3,10.4,2.8,5.7   
    REAL    only in reference OBST WALL XB 6.2,15.2,10.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 0,6.2,10.3,10.4,2.6,2.8       
    REAL    only in reference OBST WALL XB 0,3.3,10.3,10.4,2.8,5.7       
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,2.8,3.8     
    REAL    only in reference OBST WALL XB 3.3,5.1,10.3,10.4,5.4,5.7     
    REAL    only in reference OBST WALL XB 5.1,6.2,10.3,10.4,2.8,5.7     
    REAL    only in reference OBST WALL XB 6.2,15.2,0,0.1,2.6,2.8        
    REAL    only in reference OBST WALL XB 0,6.2,0,0.1,2.6,2.8           
    REAL    only in reference OBST WALL XB 6.2,12.2,0,0.1,2.8,5.7        
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 12.2,14,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 14,15.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 0,1.1,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,2.8,3.8           
    REAL    only in reference OBST WALL XB 1.1,2,0,0.1,5.3,5.7           
    REAL    only in reference OBST WALL XB 2,3.7,0,0.1,2.8,5.7           
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,2.8,3.8         
    REAL    only in reference OBST WALL XB 3.7,5.6,0,0.1,5.3,5.7         
    REAL    only in reference OBST WALL XB 5.6,6.2,0,0.1,2.8,5.7         
    REAL    only in reference OBST WALL XB 6.3,10.3,5.4,5.4,2.9,3.7      
    REAL    only in reference OBST WALL XB 10.3,10.4,5.5,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.5,5.6,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.6,5.7,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.7,5.8,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.8,5.9,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.9,6,6,2.9,3.7         
    REAL    only in reference OBST WALL XB 10.9,11,6.1,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11.1,6.2,6.2,2.9,3.7       
    REAL    only in reference OBST WALL XB 11.1,11.2,6.3,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,6.4,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.4,6.5,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.3,10.3,5.4,5.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.4,10.4,5.5,5.6,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.5,10.5,5.6,5.7,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.6,10.6,5.7,5.8,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.7,10.7,5.8,5.9,2.9,3.7     
    REAL    only in reference OBST WALL XB 10.8,10.8,5.9,6,2.9,3.7       
    REAL    only in reference OBST WALL XB 10.9,10.9,6,6.1,2.9,3.7       
    REAL    only in reference OBST WALL XB 11,11,6.1,6.2,2.9,3.7         
    REAL    only in reference OBST WALL XB 11.1,11.1,6.2,6.3,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.2,11.2,6.3,6.4,2.9,3.7     
    REAL    only in reference OBST WALL XB 11.3,11.3,6.4,6.5,2.9,3.7     
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 6.2,6.3,0.1,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,7,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.9,7,0.1,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 6.2,6.3,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.2,3.4,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,4.5,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.3,4.4,4.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.2,2.3,4.3,4.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.3,2.4,4.2,4.4,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.1,4.2,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.5,2.6,4,4.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.6,2.7,3.9,4,4.9,5.7         
    REAL    only in reference OBST WALL XB 2.7,2.8,3.8,3.9,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.8,4.9,5.7       
    REAL    only in reference OBST WALL XB 2.9,3,3.6,3.7,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,3.1,0.1,3.5,2.9,5.7         
    REAL    only in reference OBST WALL XB 3,5.3,3.5,3.6,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,3.6,4,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.1,5.2,4.8,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,5.2,4,4.8,4.9,5.7         
    REAL    only in reference OBST WALL XB 5.3,6.1,3.5,3.6,4.9,5.7       
    REAL    only in reference OBST WALL XB 6.1,6.2,3.5,3.6,2.9,5.7       
    REAL    only in reference OBST WALL XB 0.1,1.3,5.1,5.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 1.3,2,5.1,5.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 2,2.1,5.1,5.1,2.9,5.7         
    REAL    only in reference OBST WALL XB 5.2,6.2,5.3,5.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.1,0.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,2.3,3.5,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,0.5,2.3,5.1,5.7       
    REAL    only in reference OBST WALL XB 0.1,2.2,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,5.3,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,6.2,6.3,2.9,5.7       
    REAL    only in reference OBST WALL XB 2.1,2.2,7.1,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 2.1,2.2,6.3,7.1,4.9,5.7       
    REAL    only in reference OBST WALL XB 5.1,6.2,5.3,5.4,2.9,5.7       
    REAL    only in reference OBST WALL XB 6.2,6.2,5.4,10.3,2.9,5.7      
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.6,2.8       
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.8,5.7    
    REAL    only in reference OBST WALL XB 15.2,15.3,5.3,10.4,2.6,2.8    
    REAL    only in reference OBST WALL XB 15.2,15.3,0,5.3,2.8,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.6,6.4,6.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.6,11.7,6.3,6.4,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.7,11.8,6.2,6.3,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.8,11.9,6.1,6.2,4.9,5.7     
    REAL    only in reference OBST WALL XB 11.9,12,6,6.1,4.9,5.7         
    REAL    only in reference OBST WALL XB 12,12.1,5.9,6,4.9,5.7         
    REAL    only in reference OBST WALL XB 12.1,12.2,5.8,5.9,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.5,5.7,5.8,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.3,5.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,5.6,5.7,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,5.5,5.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.4,12.6,5.8,5.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.5,12.7,5.9,6,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.6,12.8,6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.7,13,6.1,6.2,2.9,5.7       
    REAL    only in reference OBST WALL XB 12.9,13,5.6,6.1,2.9,5.7       
    REAL    only in reference OBST WALL XB 11.5,11.5,6.5,6.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.3,0.1,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.2,11.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 11.4,12.2,3.5,3.6,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.2,12.4,3.5,3.6,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.3,3.5,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,3.6,4.1,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.8,5.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,12.4,4.1,4.8,4.9,5.7     
    REAL    only in reference OBST WALL XB 12.3,15.2,3.2,3.3,2.9,5.7     
    REAL    only in reference OBST WALL XB 13.2,13.3,3.3,3.9,2.9,5.7     
    REAL    only in reference OBST WALL XB 10.1,10.1,1.8,2,2.9,3         
    REAL    only in reference OBST WALL XB 10.1,10.1,2,2.2,2.9,3.1       
    REAL    only in reference OBST WALL XB 10.1,10.1,2.2,2.4,2.9,3.2     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.4,2.6,2.9,3.3     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.6,2.8,2.9,3.4     
    REAL    only in reference OBST WALL XB 10.1,10.1,2.8,3,2.9,3.5       
    REAL    only in reference OBST WALL XB 10.1,10.1,3,3.2,2.9,3.6       
    REAL    only in reference OBST WALL XB 10.1,10.1,3.2,3.4,2.9,3.7     
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.6,2.8       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.6,2.8     
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.8,2.9    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.8,2.9     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.8,2.9   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.8,2.9     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.8,2.9     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,6.3,5.4,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,15.2,5.3,5.4,2.6,2.8    
    REAL    only in reference OBST CARPET XB 10.3,15.2,5.4,5.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.4,15.2,5.5,5.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.5,15.2,5.6,5.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.6,15.2,5.7,5.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.7,15.2,5.8,5.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 10.8,15.2,5.9,6,2.6,2.8     
    REAL    only in reference OBST CARPET XB 10.9,15.2,6,6.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11,15.2,6.1,6.2,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.1,15.2,6.2,6.3,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.2,15.2,6.3,6.4,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.3,15.2,6.4,6.5,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.4,15.2,6.5,6.6,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.5,15.2,6.6,6.7,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.6,15.2,6.7,6.8,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.7,15.2,6.8,6.9,2.6,2.8   
    REAL    only in reference OBST CARPET XB 11.8,15.2,6.9,7,2.6,2.8     
    REAL    only in reference OBST CARPET XB 11.9,15.2,7,7.1,2.6,2.8     
    REAL    only in reference OBST CARPET XB 12,15.2,7.1,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 6.2,7,0.1,3.4,2.8,2.9       
    REAL    only in reference OBST CARPET XB 6.2,10.1,3.4,3.5,2.8,2.9    
    REAL    only in reference OBST CARPET XB 6.2,15.2,3.5,5.3,2.8,2.9    
    REAL    only in reference OBST CARPET XB 11.2,15.2,0.1,3.5,2.8,2.9   
    REAL    only in reference OBST CARPET XB 0.1,6.2,0.1,5.3,2.8,2.9     
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.6,2.8    
    REAL    only in reference OBST CARPET XB 0.1,6.2,5.3,10.3,2.8,2.9    
    REAL    only in reference OBST WALL XB 7,10.1,3.4,3.4,2.9,3.7        
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,5.7,5.8         
    REAL    only in reference OBST WALL XB 2.3,2.4,4.3,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.5,4.2,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.6,4.1,4.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.7,4,4,2.9,4.9           
    REAL    only in reference OBST WALL XB 2.7,2.8,3.9,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.8,2.9,3.7,3.7,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.3,2.3,4.3,4.4,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.4,2.4,4.2,4.3,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.5,2.5,4.1,4.2,2.9,4.9       
    REAL    only in reference OBST WALL XB 2.6,2.6,4,4.1,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.7,2.7,3.9,4,2.9,4.9         
    REAL    only in reference OBST WALL XB 2.8,2.8,3.7,3.9,2.9,4.9       
    REAL    only in reference OBST WALL XB 12.3,12.3,4.1,4.8,2.9,4.9     
    REAL    only in reference OBST WALL XB 2.1,2.1,6.3,7.1,2.9,4.9       
    REAL    only in reference OBST WALL XB 12.2,12.3,6.7,6.9,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.3,12.4,6.6,6.8,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.4,12.5,6.5,6.7,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.5,12.6,6.4,6.6,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.6,12.7,6.3,6.5,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.7,12.8,6.2,6.4,0.1,2.1     
    REAL    only in reference OBST WALL XB 12.8,12.9,6.1,6.3,0.1,2.1     
    REAL    only in reference OBST WALL XB 0,15.3,0,10.4,0,0.1           
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=15 ours=1
    REAL    reference only    DUMP                                       DT_HRR=15
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference PROP THCP                                  
    REAL    only in reference DEVC 10PT                                  
    REAL    only in reference DEVC 10TC                                  
    REAL    only in reference DEVC 11TC                                  
    REAL    only in reference DEVC 12TC                                  
    REAL    only in reference DEVC 13TC                                  
    REAL    only in reference DEVC 14TC                                  
    REAL    only in reference DEVC 15TC                                  
    REAL    only in reference DEVC 1BDPT                                 
    REAL    only in reference DEVC 1BDPV                                 
    REAL    only in reference DEVC 1PT                                   
    REAL    only in reference DEVC 1TC                                   
    REAL    only in reference DEVC 2BDPT                                 
    REAL    only in reference DEVC 2BDPV                                 
    REAL    only in reference DEVC 2PT                                   
    REAL    only in reference DEVC 2TC                                   
    REAL    only in reference DEVC 3BDPT                                 
    REAL    only in reference DEVC 3BDPV                                 
    REAL    only in reference DEVC 3PT                                   
    REAL    only in reference DEVC 3TC                                   
    REAL    only in reference DEVC 4BDPT                                 
    REAL    only in reference DEVC 4BDPV                                 
    REAL    only in reference DEVC 4PT                                   
    REAL    only in reference DEVC 4TC                                   
    REAL    only in reference DEVC 5BDPT                                 
    REAL    only in reference DEVC 5BDPV                                 
    REAL    only in reference DEVC 5PT                                   
    REAL    only in reference DEVC 5TC                                   
    REAL    only in reference DEVC 6BDPT                                 
    REAL    only in reference DEVC 6BDPV                                 
    REAL    only in reference DEVC 6PT                                   
    REAL    only in reference DEVC 6TC                                   
    REAL    only in reference DEVC 7TC                                   
    REAL    only in reference DEVC 8PT                                   
    REAL    only in reference DEVC 8TC                                   
    REAL    only in reference DEVC 9PT                                   
    REAL    only in reference DEVC 9TC                                   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE ZONE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.5 QUANTITY=PRESSURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=5.6 QUANTITY=PRESSURE 
    REAL    only in reference RAMP BURNER                                
    REAL    only in ours      MATL WALL                                  
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,0,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0,0.9           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2,2.8           
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,0.9,2           
    REAL    only in ours      OBST WALL XB 1.85,3.6,-0.1,0,0,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0,0.9         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,2,2.8         
    REAL    only in ours      OBST WALL XB 3.6,5.37,-0.1,0,0.9,2         
    REAL    only in ours      OBST WALL XB 5.37,7.19,-0.1,0,0,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,2,2.8        
    REAL    only in ours      OBST WALL XB 7.19,8.09,-0.1,0,0,2          
    REAL    only in ours      OBST WALL XB 8.09,12.01,-0.1,0,0,2.8       
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0,0.9      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2,2.8      
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,0.9,2      
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,0,2.8      
    REAL    only in ours      OBST WALL XB -0.1,0.21,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0,0.9   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 0.21,1.05,10.12,10.22,0.9,2   
    REAL    only in ours      OBST WALL XB 1.05,4.16,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,2,2.8   
    REAL    only in ours      OBST WALL XB 4.16,5.94,10.12,10.22,0,2     
    REAL    only in ours      OBST WALL XB 5.94,6.8,10.12,10.22,0,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0,0.9    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,2,2.8    
    REAL    only in ours      OBST WALL XB 6.8,8.57,10.12,10.22,0.9,2    
    REAL    only in ours      OBST WALL XB 8.57,9.47,10.12,10.22,0,2.8   
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0,0.9  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,2,2.8  
    REAL    only in ours      OBST WALL XB 9.47,11.25,10.12,10.22,0.9,2  
    REAL    only in ours      OBST WALL XB 11.25,13.08,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0,0.9 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2,2.8 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,0.9,2 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,0,2.8 
    REAL    only in ours      OBST WALL XB -0.1,0,0,9.08,0,2.8           
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0,0.9        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,2,2.8        
    REAL    only in ours      OBST WALL XB -0.1,0,9.08,9.92,0.9,2        
    REAL    only in ours      OBST WALL XB -0.1,0,9.92,10.12,0,2.8       
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,0,2.8     
    REAL    only in ours      OBST WALL XB -0.1,1,-0.1,0,2.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,2.8,3.7         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,4.8,5.6         
    REAL    only in ours      OBST WALL XB 1,1.85,-0.1,0,3.7,4.8         
    REAL    only in ours      OBST WALL XB 1.85,3.66,-0.1,0,2.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,2.8,3.7      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,4.8,5.6      
    REAL    only in ours      OBST WALL XB 3.66,5.42,-0.1,0,3.7,4.8      
    REAL    only in ours      OBST WALL XB 5.42,12.01,-0.1,0,2.8,5.6     
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,2.8,3.7    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,4.8,5.6    
    REAL    only in ours      OBST WALL XB 12.01,13.79,-0.1,0,3.7,4.8    
    REAL    only in ours      OBST WALL XB 13.79,15.12,-0.1,0,2.8,5.6    
    REAL    only in ours      OBST WALL XB -0.1,3.17,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 3.17,4.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 4.94,13.08,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,2.8,3.7 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,4.8,5.6 
    REAL    only in ours      OBST WALL XB 13.08,13.94,10.12,10.22,3.7,4.8 
    REAL    only in ours      OBST WALL XB 13.94,15.12,10.12,10.22,2.8,5.6 
    REAL    only in ours      OBST WALL XB -0.1,0,0,10.12,2.8,5.6        
    REAL    only in ours      OBST WALL XB 15.02,15.12,0,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB -0.1,15.12,-0.1,10.22,5.6,5.7 
    REAL    only in ours      OBST WALL XB 0,1,5.14,5.24,0,2.5           
    REAL    only in ours      OBST WALL XB 0.91,1,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.14,2.23,2.49,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 2.23,4.94,4.41,4.53,0,2.5     
    REAL    only in ours      OBST WALL XB 4.84,4.94,4.53,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 0,1.17,2.39,2.49,0,2.5        
    REAL    only in ours      OBST WALL XB 1.95,2.95,2.39,2.49,0,2.5     
    REAL    only in ours      OBST WALL XB 2.85,2.95,0,4.53,0,2.5        
    REAL    only in ours      OBST WALL XB 5.98,6.86,4.41,5.24,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,3.25,3.49,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.86,1.25,1.35,0,2.5     
    REAL    only in ours      OBST WALL XB 5.98,6.08,0,1.25,0,2.5        
    REAL    only in ours      OBST WALL XB 6.78,6.86,1.02,1.25,0,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0,0.24,0,2.5        
    REAL    only in ours      OBST WALL XB 8.7,8.84,0,3.49,0,2.5         
    REAL    only in ours      OBST WALL XB 9.88,10.02,1.3,3.35,0,2.5     
    REAL    only in ours      OBST WALL XB 9.88,11.22,3.35,3.49,0,2.5    
    REAL    only in ours      OBST WALL XB 11.07,11.22,0,3.35,0,2.5      
    REAL    only in ours      OBST WALL XB 11.86,12,6.98,10.12,0,2.5     
    REAL    only in ours      OBST WALL XB 13.69,15.02,5.14,5.28,0,2.5   
    REAL    only in ours      OBST WALL XB 1.17,1.95,2.39,2.49,2,2.5     
    REAL    only in ours      OBST WALL XB 6.78,6.86,0.24,1.02,2,2.5     
    REAL    only in ours      OBST WALL XB 0,0.91,2.49,5.14,0,2.5        
    REAL    only in ours      OBST WALL XB 2.23,2.85,2.49,4.41,0,2.5     
    REAL    only in ours      OBST WALL XB 11.86,12,6.91,7.05,0,2.5      
    REAL    only in ours      OBST WALL XB 11.96,12.1,6.81,6.95,0,2.5    
    REAL    only in ours      OBST WALL XB 12.05,12.19,6.71,6.85,0,2.5   
    REAL    only in ours      OBST WALL XB 12.15,12.29,6.62,6.76,2,2.5   
    REAL    only in ours      OBST WALL XB 12.25,12.39,6.52,6.66,2,2.5   
    REAL    only in ours      OBST WALL XB 12.35,12.49,6.42,6.56,2,2.5   
    REAL    only in ours      OBST WALL XB 12.45,12.59,6.33,6.47,2,2.5   
    REAL    only in ours      OBST WALL XB 12.55,12.69,6.23,6.37,2,2.5   
    REAL    only in ours      OBST WALL XB 12.64,12.78,6.13,6.27,2,2.5   
    REAL    only in ours      OBST WALL XB 12.74,12.88,6.04,6.18,0,2.5   
    REAL    only in ours      OBST WALL XB 12.84,12.98,5.94,6.08,0,2.5   
    REAL    only in ours      OBST WALL XB 12.94,13.08,5.84,5.98,0,2.5   
    REAL    only in ours      OBST WALL XB 13.04,13.18,5.75,5.89,0,2.5   
    REAL    only in ours      OBST WALL XB 13.13,13.27,5.65,5.79,0,2.5   
    REAL    only in ours      OBST WALL XB 13.23,13.37,5.55,5.69,0,2.5   
    REAL    only in ours      OBST WALL XB 13.33,13.47,5.46,5.6,0,2.5    
    REAL    only in ours      OBST WALL XB 13.43,13.57,5.36,5.5,0,2.5    
    REAL    only in ours      OBST WALL XB 13.53,13.67,5.26,5.4,0,2.5    
    REAL    only in ours      OBST WALL XB 13.62,13.76,5.17,5.31,0,2.5   
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.2,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.86,3,0,3.46,2.8,5.6         
    REAL    only in ours      OBST WALL XB 2.93,10.04,3.4,3.54,2.8,5.6   
    REAL    only in ours      OBST WALL XB 6.04,6.18,5.14,10.12,2.8,5.6  
    REAL    only in ours      OBST WALL XB 5,6.18,5,5.14,2.8,5.6         
    REAL    only in ours      OBST WALL XB 5,5.15,4.7,5,2.8,5.6          
    REAL    only in ours      OBST WALL XB 5,5.15,3.46,3.94,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.86,12,6.92,10.12,2.8,5.6   
    REAL    only in ours      OBST WALL XB 12.93,13.07,5.62,6.33,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.2,15.02,5.49,5.62,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.19,12.33,3.12,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 12.19,15.02,3.02,3.16,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.09,11.22,0,3.54,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.09,11.29,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.13,12.19,3.4,3.54,2.8,5.6  
    REAL    only in ours      OBST WALL XB 6.04,6.18,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 6.89,7.02,0,3.4,2.8,5.6       
    REAL    only in ours      OBST WALL XB 9.89,10.04,1.31,3.46,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.33,15.02,3.16,5.49,2.8,5.6 
    REAL    only in ours      OBST WALL XB 5,5.15,3.94,4.7,4.8,5.6       
    REAL    only in ours      OBST WALL XB 11.29,12.13,3.4,3.54,4.8,5.6  
    REAL    only in ours      OBST WALL XB 6.18,10.22,4.98,5.15,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.86,12,6.85,6.99,2.8,5.6    
    REAL    only in ours      OBST WALL XB 11.77,11.91,6.75,6.89,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.68,11.82,6.65,6.79,2.8,5.6 
    REAL    only in ours      OBST WALL XB 11.6,11.74,6.56,6.7,2.8,5.6   
    REAL    only in ours      OBST WALL XB 11.51,11.65,6.46,6.6,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.42,11.56,6.36,6.5,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,5.6  
    REAL    only in ours      OBST WALL XB 11.33,11.47,6.26,6.4,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.25,11.39,6.17,6.31,2.8,3.8 
    REAL    only in ours      OBST WALL XB 11.16,11.3,6.08,6.22,2.8,3.8  
    REAL    only in ours      OBST WALL XB 11.07,11.21,5.99,6.13,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.99,11.13,5.89,6.03,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.9,11.04,5.8,5.94,2.8,3.8   
    REAL    only in ours      OBST WALL XB 10.81,10.95,5.71,5.85,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.73,10.87,5.62,5.76,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.64,10.78,5.52,5.66,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.55,10.69,5.43,5.57,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.47,10.61,5.34,5.48,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.38,10.52,5.25,5.39,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,3.8 
    REAL    only in ours      OBST WALL XB 10.29,10.43,5.15,5.29,2.8,5.6 
    REAL    only in ours      OBST WALL XB 10.22,10.36,5.06,5.2,2.8,5.6  
    REAL    only in ours      OBST WALL XB 10.15,10.29,4.97,5.11,2.8,5.6 
    REAL    only in ours      OBST WALL XB 1.95,2.09,4.13,4.27,2.8,5.6   
    REAL    only in ours      OBST WALL XB 2.04,2.18,4.06,4.2,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.13,2.27,3.98,4.12,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.22,2.36,3.91,4.05,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.32,2.46,3.83,3.97,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.41,2.55,3.76,3.9,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.5,2.64,3.69,3.83,4.8,5.6    
    REAL    only in ours      OBST WALL XB 2.59,2.73,3.61,3.75,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.68,2.82,3.54,3.68,4.8,5.6   
    REAL    only in ours      OBST WALL XB 2.77,2.91,3.46,3.6,2.8,5.6    
    REAL    only in ours      OBST WALL XB 2.86,3,3.39,3.53,2.8,5.6      
    REAL    only in ours      OBST WALL XB 11.37,11.51,6.49,6.63,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.47,11.61,6.41,6.55,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.56,11.7,6.32,6.46,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.65,11.79,6.23,6.37,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.74,11.88,6.14,6.28,4.8,5.6 
    REAL    only in ours      OBST WALL XB 11.83,11.97,6.06,6.2,4.8,5.6  
    REAL    only in ours      OBST WALL XB 11.92,12.06,5.97,6.11,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.01,12.15,5.88,6.02,4.8,5.6 
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.79,5.93,4.8,5.6  
    REAL    only in ours      OBST WALL XB 12.1,12.24,5.58,5.72,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.2,12.34,5.67,5.81,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.3,12.44,5.75,5.89,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.4,12.54,5.84,5.98,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.5,12.64,5.92,6.06,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.6,12.74,6.01,6.15,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.7,12.84,6.09,6.23,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.8,12.94,6.18,6.32,2.8,5.6  
    REAL    only in ours      OBST WALL XB 12.9,13.04,6.26,6.4,2.8,5.6   
    REAL    only in ours      OBST WALL XB 0,7,0,3.5,2.5,2.8             
    REAL    only in ours      OBST WALL XB 11.1,15.02,0,3.5,2.5,2.8      
    REAL    only in ours      OBST WALL XB 11.1,15.02,6,6.1,2.5,2.8      
    REAL    only in ours      OBST WALL XB 0,15.02,3.5,5.1,2.5,2.8       
    REAL    only in ours      OBST WALL XB 0,6.2,5.1,10.12,2.5,2.8       
    REAL    only in ours      OBST WALL XB 10.3,15.02,5.1,5.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.4,15.02,5.2,5.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.5,15.02,5.3,5.4,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.6,15.02,5.4,5.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.7,15.02,5.5,5.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.8,15.02,5.6,5.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 10.9,15.02,5.8,5.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11,15.02,5.9,6,2.5,2.8        
    REAL    only in ours      OBST WALL XB 11.2,15.02,6.1,6.2,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.3,15.02,6.2,6.3,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.4,15.02,6.3,6.5,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.5,15.02,6.5,6.6,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.6,15.02,6.6,6.7,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.7,15.02,6.7,6.8,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.8,15.02,6.8,6.9,2.5,2.8    
    REAL    only in ours      OBST WALL XB 11.9,15.02,6.9,10.12,2.5,2.8  
    REAL    only in ours      OBST WALL XB 8.84,9.89,3.06,3.36,0,0.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.3,1.59,1.4,1.6  
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.77,3.06,0.2,0.4   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.59,1.89,1.6,1.8 
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.47,2.77,0.4,0.6   
    REAL    only in ours      OBST WALL XB 10.04,11.07,1.89,2.18,1.8,2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,2.18,2.47,0.6,0.8   
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.18,2.47,2,2.2   
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.89,2.18,0.8,1     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.47,2.77,2.2,2.4 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.59,1.89,1,1.2     
    REAL    only in ours      OBST WALL XB 10.04,11.07,2.77,3.06,2.4,2.6 
    REAL    only in ours      OBST WALL XB 8.84,9.89,1.3,1.59,1.2,1.4    
    REAL    only in ours      OBST WALL XB 10.04,11.07,3.06,3.36,2.6,2.8 
    REAL    only in ours      OBST WALL XB 8.84,11.07,0,1.3,1.2,1.4      
    REAL    only in ours      OBST INERT XB 7.3,7.9,6.7,7.3,0,0.6        
    REAL    only in ours      VENT BURNER XB 7.3,7.9,6.7,7.3,0.6,0.6     
    REAL    only in ours      DEVC OPEN_FRONT                            
    REAL    only in ours      DEVC OPEN_A                                
    REAL    only in ours      DEVC OPEN_K                                
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_1                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_2                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_3                  
    REAL    only in ours      DEVC 1TC_MASTER_BEDROOM_4                  
    REAL    only in ours      DEVC 2TC_BEDROOM2_1                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_2                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_3                        
    REAL    only in ours      DEVC 2TC_BEDROOM2_4                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_1                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_2                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_3                        
    REAL    only in ours      DEVC 3TC_BEDROOM3_4                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_1                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_2                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_3                        
    REAL    only in ours      DEVC 4TC_BEDROOM4_4                        
    REAL    only in ours      DEVC 5TC_HALL2_EAST_1                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_2                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_3                      
    REAL    only in ours      DEVC 5TC_HALL2_EAST_4                      
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_1                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_2                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_3                    
    REAL    only in ours      DEVC 6TC_HALL2_MIDDLE_4                    
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_1                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_2                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_3                     
    REAL    only in ours      DEVC 7TC_FAMILY_WEST_4                     
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_1                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_2                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_3                   
    REAL    only in ours      DEVC 8TC_FAMILY_CENTER_4                   
    REAL    only in ours      DEVC 9TC_DEN_1                             
    REAL    only in ours      DEVC 9TC_DEN_2                             
    REAL    only in ours      DEVC 9TC_DEN_3                             
    REAL    only in ours      DEVC 9TC_DEN_4                             
    REAL    only in ours      DEVC 10TC_LIVING_1                         
    REAL    only in ours      DEVC 10TC_LIVING_2                         
    REAL    only in ours      DEVC 10TC_LIVING_3                         
    REAL    only in ours      DEVC 10TC_LIVING_4                         
    REAL    only in ours      DEVC 11TC_UNDER_HALL_1                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_2                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_3                     
    REAL    only in ours      DEVC 11TC_UNDER_HALL_4                     
    REAL    only in ours      DEVC 12TC_FOYER_1                          
    REAL    only in ours      DEVC 12TC_FOYER_2                          
    REAL    only in ours      DEVC 12TC_FOYER_3                          
    REAL    only in ours      DEVC 12TC_FOYER_4                          
    REAL    only in ours      DEVC 13TC_DINING_1                         
    REAL    only in ours      DEVC 13TC_DINING_2                         
    REAL    only in ours      DEVC 13TC_DINING_3                         
    REAL    only in ours      DEVC 13TC_DINING_4                         
    REAL    only in ours      DEVC 14TC_LAUNDRY_1                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_2                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_3                        
    REAL    only in ours      DEVC 14TC_LAUNDRY_4                        
    REAL    only in ours      DEVC 15TC_KITCHEN_1                        
    REAL    only in ours      DEVC 15TC_KITCHEN_2                        
    REAL    only in ours      DEVC 15TC_KITCHEN_3                        
    REAL    only in ours      DEVC 15TC_KITCHEN_4                        
    REAL    only in ours      DEVC 1PT_MASTER_BEDROOM                    
    REAL    only in ours      DEVC 2PT_BEDROOM2                          
    REAL    only in ours      DEVC 3PT_BEDROOM3                          
    REAL    only in ours      DEVC 4PT_BEDROOM4                          
    REAL    only in ours      DEVC 5PT_FRONT_CORRIDOR                    
    REAL    only in ours      DEVC 6PT_LIVING                            
    REAL    only in ours      DEVC 8PT_DEN                               
    REAL    only in ours      DEVC 9PT_FAMILY                            
    REAL    only in ours      DEVC 10PT_KITCHEN                          
    REAL    only in ours      DEVC 1BDP_FRONT                            
    REAL    only in ours      DEVC 2BDP_J                                
    REAL    only in ours      DEVC 3BDP_K                                
    REAL    only in ours      DEVC 4BDP_L                                
    REAL    only in ours      DEVC 5BDP_E                                
    REAL    only in ours      DEVC 6BDP_A                                
    REAL    only in ours      RAMP BRAMP                                 
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
