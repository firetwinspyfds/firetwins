# UL_NIJ_Houses: FireTwins-generated vs firemodels/fds Validation input files

## Single_Story_Gas_1.fds  -  211 real, 13 benign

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
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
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
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Single_Story_Gas_2.fds  -  210 real, 13 benign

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
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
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
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## Single_Story_Gas_5.fds  -  206 real, 13 benign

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
    REAL    only in reference VENT OPEN MB ZMAX                          
    REAL    only in reference VENT OPEN MB XMIN                          
    REAL    only in reference VENT OPEN MB XMAX                          
    REAL    only in reference VENT OPEN MB YMIN                          
    REAL    only in reference VENT OPEN MB YMAX                          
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
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
