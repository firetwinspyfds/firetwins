# Steckler_Compartment: FireTwins-generated vs firemodels/fds Validation input files

## Steckler_010.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.1,0.15,0,1.83        
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.28,1.52,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_011.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.18,0.18,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.22,1.58,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_012.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=19 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.25,0.25,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.155,1.645,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_013.fds  -  84 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.31,0.31,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.09,1.71,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_014.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=28 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_016.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.43,0.43,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.97,1.83,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_017.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=19 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.5,0.5,0,1.83         
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.905,1.895,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_018.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_019.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=526.7 ours=447.049
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_020.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1755 ours=1489.69
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_021.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=2633.3 ours=2235.24
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_022.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=26 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.45,1.83    
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.38       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_023.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.91,1.83    
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.92       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_030.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.91,1.83    
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.92       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_041.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,1.37,1.83    
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.46       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_114.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=31 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.1,0.14,0,1.83        
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.28,1.52,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_116.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.5,0.5,0,1.83         
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.905,1.895,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_122.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.45,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.38       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_144.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=30 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.18,0.18,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.22,1.58,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_160.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 1.15,1.65,-0.2,0.2,0,0.3 
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0.3,0.3    
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0.3,0.3  
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 1.26,1.56,1.26,1.56,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_161.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 2.3,2.8,-0.2,0.2,0,0.3 
    REAL    only in reference VENT BURNER XB 2.45,2.65,-0.1,0.1,0.3,0.3  
    REAL    only in reference VENT BURNER XB 2.4,2.45,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 2.65,2.7,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 2.5,2.6,-0.15,-0.1,0.3,0.3  
    REAL    only in reference VENT BURNER XB 2.5,2.6,0.1,0.15,0.3,0.3    
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 1.26,1.56,0.07,0.37,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,0.07,0.37,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_162.fds  -  88 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 1.15,1.65,1,1.4,0,0.3  
    REAL    only in reference VENT BURNER XB 1.3,1.5,1.1,1.3,0.3,0.3     
    REAL    only in reference VENT BURNER XB 1.25,1.3,1.15,1.25,0.3,0.3  
    REAL    only in reference VENT BURNER XB 1.5,1.55,1.15,1.25,0.3,0.3  
    REAL    only in reference VENT BURNER XB 1.35,1.45,1.3,1.35,0.3,0.3  
    REAL    only in reference VENT BURNER XB 1.35,1.45,1.05,1.1,0.3,0.3  
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF PBY=1.1 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 2.45,2.75,1.26,1.56,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 2.45,2.75,1.26,1.56,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_163.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 0,0.5,-1.4,-1,0,0.3    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0.3,0.3 
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0.3,0.3 
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0.3,0.3 
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0.3,0.3  
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0.3,0.3  
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0.06,0.36,2.42,2.72,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_164.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 0,0.5,-0.2,0.2,0,0.3   
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0.3,0.3  
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0.3,0.3  
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0.3,0.3    
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 1.26,1.56,2.42,2.72,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_165.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 1.15,1.65,-1.4,-1,0,0.3 
    REAL    only in reference VENT BURNER XB 1.3,1.5,-1.3,-1.1,0.3,0.3   
    REAL    only in reference VENT BURNER XB 1.25,1.3,-1.25,-1.15,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.5,1.55,-1.25,-1.15,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.35,1.45,-1.35,-1.3,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.35,1.45,-1.1,-1.05,0.3,0.3 
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0.06,0.36,1.26,1.56,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,1.26,1.56,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_166.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 2.1,2.6,-1.15,-0.75,0,0.3 
    REAL    only in reference VENT BURNER XB 2.25,2.45,-1.05,-0.85,0.3,0.3 
    REAL    only in reference VENT BURNER XB 2.2,2.25,-1,-0.9,0.3,0.3    
    REAL    only in reference VENT BURNER XB 2.45,2.5,-1,-0.9,0.3,0.3    
    REAL    only in reference VENT BURNER XB 2.3,2.4,-1.1,-1.05,0.3,0.3  
    REAL    only in reference VENT BURNER XB 2.3,2.4,-0.85,-0.8,0.3,0.3  
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0.32,0.62,0.31,0.61,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.32,0.62,0.31,0.61,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_167.fds  -  87 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=6 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference OBST FIBER BOARD XB 1.75,2.25,-0.2,0.2,0,0.3 
    REAL    only in reference VENT BURNER XB 1.9,2.1,-0.1,0.1,0.3,0.3    
    REAL    only in reference VENT BURNER XB 1.85,1.9,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 2.1,2.15,-0.05,0.05,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.95,2.05,-0.15,-0.1,0.3,0.3 
    REAL    only in reference VENT BURNER XB 1.95,2.05,0.1,0.15,0.3,0.3  
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 1.26,1.56,0.66,0.96,0,0.3     
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,0.66,0.96,0.3,0.3 
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_210.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=30 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_212.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.25,0.25,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.155,1.645,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_220.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=526.7 ours=447.049
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_221.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1755 ours=1489.69
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_224.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=26 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.91,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.92       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_240.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=28 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.43,0.43,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.97,1.83,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_242.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=29 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.31,0.31,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.09,1.71,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_310.fds  -  84 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_324.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.91,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.92       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_410.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=21 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-1.3,-1.1,0,0     
    REAL    only in reference VENT BURNER XB 0.1,0.15,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.35,0.4,-1.25,-1.15,0,0    
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.35,-1.3,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,-1.1,-1.05,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 0.06,0.36,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_510.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=22 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_512.fds  -  84 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.25,0.25,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.155,1.645,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_513.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=2633.3 ours=2235.24
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_514.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=8 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.1,0.14,0,1.83        
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.28,1.52,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_517.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=14 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.5,0.5,0,1.83         
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.905,1.895,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_520.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=17 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=526.7 ours=447.049
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_521.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=13 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1755 ours=1489.69
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_522.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=13 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.45,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.38       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_524.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=8 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.91,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.92       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_540.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=13 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.43,0.43,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 0.97,1.83,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_541.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=7 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,1.37,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,0.46       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_542.fds  -  84 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.31,0.31,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.09,1.71,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_544.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=8 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.18,0.18,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.22,1.58,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_610.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=18 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_612.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=19 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.25,0.25,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.155,1.645,-0.01,0.01,0,1.83     
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_622.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=9 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0.45,1.83    
    REAL    only in reference VENT BURNER XB 0.15,0.35,-0.1,0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.1,0.15,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.35,0.4,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 0.2,0.3,-0.15,-0.1,0,0      
    REAL    only in reference VENT BURNER XB 0.2,0.3,0.1,0.15,0,0        
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.38       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,2.42,2.72,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_710.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=13 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Steckler_810.fds  -  85 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=72,56,44 ours=40,46,30
    REAL    differs           MESH#1                                     XB: ref=0,3.6,-1.4,1.4,0,2.13 ours=-0.6,3.4,-1.2,3.4,0,3
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=10
    REAL    differs           TIME                                       T_END: ref=1800 ours=600
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=10 ours=1
    REAL    reference only    DUMP                                       DT_HRR=10
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=100
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           MISC                                       TMPA: ref=15 ours=20
    REAL    differs           SURF BURNER                                COLOR: ref=ORANGE ours=RED
    REAL    differs           SURF BURNER                                HRRPUA: ref=1048.3 ours=889.853
    REAL    reference only    SURF BURNER                                TMP_FRONT=100
    REAL    only in reference HOLE  XB 2.75,2.95,-0.37,0.37,0,1.83       
    REAL    only in reference VENT BURNER XB 1.3,1.5,-0.1,0.1,0,0        
    REAL    only in reference VENT BURNER XB 1.25,1.3,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.5,1.55,-0.05,0.05,0,0     
    REAL    only in reference VENT BURNER XB 1.35,1.45,-0.15,-0.1,0,0    
    REAL    only in reference VENT BURNER XB 1.35,1.45,0.1,0.15,0,0      
    REAL    only in reference SURF FIBER BOARD                           
    REAL    only in reference OBST FIBER BOARD XB 2.8,2.9,-1.4,1.4,0,2.13 
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,-1.4,0,2.13      
    REAL    only in reference VENT OPEN XB 2.9,3.6,1.4,1.4,0,2.13        
    REAL    only in reference VENT OPEN XB 2.9,3.6,-1.4,1.4,2.13,2.13    
    REAL    only in reference MATL INSULATION                            
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference DEVC TC_ROOM                               
    REAL    only in reference DEVC TC_DOOR                               
    REAL    only in reference DEVC BP_DOOR                               
    REAL    only in reference DEVC HGL TEMP                              
    REAL    only in reference DEVC HGL HEIGHT                            
    REAL    only in reference PROP TC                                    
    REAL    only in ours      MATL CERAMIC BOARD                         
    REAL    only in ours      MATL ALUMINUM                              
    REAL    only in ours      MATL CALCIUM SILICATE                      
    REAL    only in ours      MATL PLYWOOD                               
    REAL    only in ours      SURF WALL                                  
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      OBST FLOOR XB 0,2.8,0,2.8,0,0              
    REAL    only in ours      OBST WALL XB 0,2.8,0,2.8,2.13,2.13         
    REAL    only in ours      OBST WALL XB 0,2.8,0,0,0,2.13              
    REAL    only in ours      OBST WALL XB 0,2.8,2.8,2.8,0,2.13          
    REAL    only in ours      OBST WALL XB 0,0,0,2.8,0,2.13              
    REAL    only in ours      OBST WALL XB 2.8,2.8,0,2.8,0,2.13          
    REAL    only in ours      HOLE  XB 1.03,1.77,-0.01,0.01,0,1.83       
    REAL    only in ours      VENT OPEN MB XMIN                          
    REAL    only in ours      VENT OPEN MB YMIN                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT BURNER XB 1.26,1.56,1.26,1.56,0,0     
    REAL    only in ours      DEVC DOOR_TC_1                             
    REAL    only in ours      DEVC DOOR_U_1                              
    REAL    only in ours      DEVC ROOM_TC_1                             
    REAL    only in ours      DEVC DOOR_TC_2                             
    REAL    only in ours      DEVC DOOR_U_2                              
    REAL    only in ours      DEVC ROOM_TC_2                             
    REAL    only in ours      DEVC DOOR_TC_3                             
    REAL    only in ours      DEVC DOOR_U_3                              
    REAL    only in ours      DEVC ROOM_TC_3                             
    REAL    only in ours      DEVC DOOR_TC_4                             
    REAL    only in ours      DEVC DOOR_U_4                              
    REAL    only in ours      DEVC ROOM_TC_4                             
    REAL    only in ours      DEVC DOOR_TC_5                             
    REAL    only in ours      DEVC DOOR_U_5                              
    REAL    only in ours      DEVC ROOM_TC_5                             
    REAL    only in ours      DEVC DOOR_TC_6                             
    REAL    only in ours      DEVC DOOR_U_6                              
    REAL    only in ours      DEVC ROOM_TC_6                             
    REAL    only in ours      DEVC DOOR_TC_7                             
    REAL    only in ours      DEVC DOOR_U_7                              
    REAL    only in ours      DEVC ROOM_TC_7                             
    REAL    only in ours      DEVC DOOR_TC_8                             
    REAL    only in ours      DEVC DOOR_U_8                              
    REAL    only in ours      DEVC ROOM_TC_8                             
    REAL    only in ours      DEVC DOOR_TC_9                             
    REAL    only in ours      DEVC DOOR_U_9                              
    REAL    only in ours      DEVC ROOM_TC_9                             
    REAL    only in ours      DEVC DOOR_TC_10                            
    REAL    only in ours      DEVC DOOR_U_10                             
    REAL    only in ours      DEVC ROOM_TC_10                            
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       
