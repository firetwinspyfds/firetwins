# Bittern_Sprinkler_Experiments: FireTwins-generated vs firemodels/fds Validation input files

## BITTERN_1.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_10.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=240 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_12.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_13.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_14.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_15.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_16.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=420 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_17.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_18.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_19.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_2.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_20.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_21.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=420 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_22.fds  -  58 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 7.7,8.1,0.1,0.6,0,0.65        
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference ZONE#1                                     
    REAL    only in reference SURF DOOR                                  
    REAL    only in reference VENT DOOR XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 0.3,0.7,3.25,3.75,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.235,3.765,0,0.1         
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_3.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_4.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_5.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=360 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_6.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_7.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_8.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       

## BITTERN_9.fds  -  56 real, 6 benign

    REAL    differs           MESH#1                                     IJK: ref=120,60,36 ours=80,40,24
    REAL    differs           MESH#1                                     XB: ref=0.1,8.1,0.1,4.1,0,2.4 ours=0,8,0,4,0,2.4
    REAL    differs           TIME                                       T_END: ref=300 ours=400
    REAL    reference only    MISC                                       SIMULATION_MODE=SVLES
    REAL    only in reference SPEC POLYURETHANE                          
    REAL    only in reference REAC#1 POLYURETHANE                        
    REAL    only in reference PROP SPRINKLER 1                           
    REAL    only in reference PROP SPRINKLER 2                           
    REAL    only in reference DEVC TC_001                                
    REAL    only in reference DEVC TC_002                                
    REAL    only in reference DEVC TC_003                                
    REAL    only in reference DEVC TC_004                                
    REAL    only in reference DEVC TC_005                                
    REAL    only in reference DEVC TC_006                                
    REAL    only in reference DEVC TC_007                                
    REAL    only in reference DEVC TC_008                                
    REAL    only in reference DEVC SPRK_001                              
    REAL    only in reference DEVC SPRK_002                              
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    only in reference SURF GYPSUM BOARD                          
    REAL    only in reference SURF CONCRETE                              
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 3.9,4.3,1.85,2.35,0,0.65      
    REAL    only in reference VENT OPEN XB 0.1,0.1,0.3,1.1,0,2.1         
    REAL    only in reference VENT CONCRETE MB ZMIN                      
    REAL    only in reference SLCF PBX=0.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=2.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=4.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBX=6.1 QUANTITY=TEMPERATURE          
    REAL    only in reference SLCF PBY=1.9 QUANTITY=TEMPERATURE          
    REAL    only in reference RAMP FIRE_RAMP_Q                           
    REAL    only in ours      DUMP                                       
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      REAC#1                                     
    REAL    only in ours      SURF LINING                                
    REAL    only in ours      SURF FLOOR                                 
    REAL    only in ours      SURF CHAIR                                 
    REAL    only in ours      OBST CHAIR XB 3.8,4.2,2.05,2.55,0.55,0.65  
    REAL    only in ours      VENT LINING MB XMIN                        
    REAL    only in ours      VENT LINING MB XMAX                        
    REAL    only in ours      VENT LINING MB YMIN                        
    REAL    only in ours      VENT LINING MB YMAX                        
    REAL    only in ours      VENT LINING MB ZMAX                        
    REAL    only in ours      VENT FLOOR MB ZMIN                         
    REAL    only in ours      VENT OPEN XB 8,8,3.1,3.9,0,2.1             
    REAL    only in ours      PROP LINK                                  
    REAL    only in ours      PROP LINK_2                                
    REAL    only in ours      DEVC SPRINKLER 1                           
    REAL    only in ours      DEVC SPRINKLER 2                           
    REAL    only in ours      DEVC TC1                                   
    REAL    only in ours      DEVC TC2                                   
    REAL    only in ours      DEVC TC3                                   
    REAL    only in ours      DEVC TC4                                   
    REAL    only in ours      DEVC TC5                                   
    benign  ours only         MESH#1                                     ID=ROOM
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  only in ours      RADI                                       
