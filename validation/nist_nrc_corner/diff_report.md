# NIST_NRC_Corner_Effects: FireTwins-generated vs firemodels/fds Validation input files

## cabinet_01.fds  -  264 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=5400 ours=4500
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference OBST WALL XB 5,5.1,1.9,2.6,1.9,2           
    REAL    only in reference OBST WALL XB 4.2,4.3,1.9,2.6,1.9,2         
    REAL    only in reference OBST WALL XB 4.3,5,1.8,1.9,1.9,2           
    REAL    only in reference OBST WALL XB 4.3,5,2.6,2.7,1.9,2           
    REAL    only in reference SURF GRILL                                 
    REAL    only in reference VENT GRILL XB 5.1,5.1,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.2,4.2,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.3,5,1.8,1.8,1.9,2          
    REAL    only in reference VENT GRILL XB 4.3,5,2.7,2.7,1.9,2          
    REAL    only in reference VENT GRILL XB 5,5,1.9,2.6,1.9,2            
    REAL    only in reference VENT GRILL XB 4.3,4.3,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.3,5,1.9,1.9,1.9,2          
    REAL    only in reference VENT GRILL XB 4.3,5,2.6,2.6,1.9,2          
    REAL    only in reference HVAC FRONT GRILL LEAK                      
    REAL    only in reference HVAC BACK GRILL LEAK                       
    REAL    only in reference HVAC LEFT GRILL LEAK                       
    REAL    only in reference HVAC RIGHT GRILL LEAK                      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_02.fds  -  288 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=5400 ours=4500
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference OBST WALL XB 5,5.1,1.9,2.6,1.9,2           
    REAL    only in reference OBST WALL XB 4.2,4.3,1.9,2.6,1.9,2         
    REAL    only in reference OBST WALL XB 4.3,5,1.8,1.9,1.9,2           
    REAL    only in reference OBST WALL XB 4.3,5,2.6,2.7,1.9,2           
    REAL    only in reference HOLE  XB 4.4,4.5,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.6,4.7,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.8,4.9,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.4,4.5,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.6,4.7,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.8,4.9,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.4,4.5,2.4,2.5,2,2.2             
    REAL    only in reference HOLE  XB 4.6,4.7,2.4,2.5,2,2.2             
    REAL    only in reference HOLE  XB 4.8,4.9,2.4,2.5,2,2.2             
    REAL    only in reference SURF GRILL                                 
    REAL    only in reference VENT GRILL XB 5.1,5.1,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.2,4.2,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.3,5,1.8,1.8,1.9,2          
    REAL    only in reference VENT GRILL XB 4.3,5,2.7,2.7,1.9,2          
    REAL    only in reference VENT GRILL XB 5,5,1.9,2.6,1.9,2            
    REAL    only in reference VENT GRILL XB 4.3,4.3,1.9,2.6,1.9,2        
    REAL    only in reference VENT GRILL XB 4.3,5,1.9,1.9,1.9,2          
    REAL    only in reference VENT GRILL XB 4.3,5,2.6,2.6,1.9,2          
    REAL    only in reference HVAC FRONT GRILL LEAK                      
    REAL    only in reference HVAC BACK GRILL LEAK                       
    REAL    only in reference HVAC LEFT GRILL LEAK                       
    REAL    only in reference HVAC RIGHT GRILL LEAK                      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.01,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.11,2.21,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.31,2.41,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.51,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_03.fds  -  239 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=5400 ours=4500
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,1.9,2           
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_04.fds  -  243 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=5400 ours=4500
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,1.9,2           
    REAL    only in reference HOLE  XB 4.15,4.25,1.9,2.6,1.9,2           
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_05.fds  -  247 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=3600 ours=3000
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.3,1.8         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,1.9,2           
    REAL    only in reference HOLE  XB 4.15,4.25,1.9,2.6,1.9,2           
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,0.3 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,1.83,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_06.fds  -  279 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=3600 ours=3000
    REAL    differs           MISC                                       TMPA: ref=23 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.5,4.8,1.9,2.5,0.4,0.5       
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,1.8,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,2.7,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,4.2,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.8,2.7,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.2,5.1,1.8,2.7,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.1,0.2         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,0.3,1.8         
    REAL    only in reference HOLE  XB 5.05,5.15,1.9,2.6,1.9,2           
    REAL    only in reference HOLE  XB 4.15,4.25,1.9,2.6,1.9,2           
    REAL    only in reference HOLE  XB 4.3,5,1.75,1.85,1.9,2             
    REAL    only in reference HOLE  XB 4.3,5,2.65,2.75,1.9,2             
    REAL    only in reference HOLE  XB 4.4,4.5,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.6,4.7,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.8,4.9,2,2.1,2,2.2               
    REAL    only in reference HOLE  XB 4.4,4.5,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.6,4.7,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.8,4.9,2.2,2.3,2,2.2             
    REAL    only in reference HOLE  XB 4.4,4.5,2.4,2.5,2,2.2             
    REAL    only in reference HOLE  XB 4.6,4.7,2.4,2.5,2,2.2             
    REAL    only in reference HOLE  XB 4.8,4.9,2.4,2.5,2,2.2             
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,1.2,1.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.6,3.6,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.6,4.7,3.3,3.3,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.65,1.95,2.04 ours=4.74,1.95,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.65,1.95,1.8 ours=4.74,1.95,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.65,1.95,1.5 ours=4.74,1.95,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.65,1.95,1.2 ours=4.74,1.95,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.65,1.95,0.9 ours=4.74,1.95,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.65,1.95,0.6 ours=4.74,1.95,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0,0.1 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,0.2,0.3 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,1.83,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,1.9,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,2.62,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.28,1.8,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,1.8,1.8,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,1.8,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.38,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.1,5.2,2.72,2.72,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.72,2.72,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,1.8,2.01,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.01,2.11,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.11,2.21,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.21,2.31,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.31,2.41,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,4.49,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.59,4.69,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.79,4.89,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.99,5.2,2.41,2.51,2.14,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.28,5.2,2.51,2.72,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,1.9075,2.2125,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.5875,4.8925,2.3075,2.6125,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_07.fds  -  252 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    only in reference PRES#1                                     
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=4200 ours=3600
    REAL    differs           MISC                                       TMPA: ref=24 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.6,4.9,2,2.3,0.4,0.5         
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,1.9,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,2.5,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,4.5,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,2.5,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.1,0.2           
    REAL    only in reference OBST WALL XB 5,5.1,2,2.4,1.9,2             
    REAL    only in reference SURF GRILL                                 
    REAL    only in reference VENT GRILL XB 5.1,5.1,2,2.4,1.9,2          
    REAL    only in reference VENT GRILL XB 5,5,2,2.4,1.9,2              
    REAL    only in reference HVAC FRONT GRILL LEAK                      
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.8,2.05,2.04 ours=4.89,2.15,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.8,2.05,1.8 ours=4.89,2.15,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.8,2.05,1.5 ours=4.89,2.15,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.8,2.05,1.2 ours=4.89,2.15,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.8,2.05,0.9 ours=4.89,2.15,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.8,2.05,0.6 ours=4.89,2.15,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0,0.1   
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,0,1.93    
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2.62,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.7375,5.0425,2.1575,2.4625,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_08.fds  -  247 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=4200 ours=3600
    REAL    differs           MISC                                       TMPA: ref=24 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.6,4.9,2,2.3,0.4,0.5         
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,1.9,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,2.5,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,4.5,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,2.5,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.1,0.2           
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,1.9,2             
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.8,2.05,2.04 ours=4.89,2.15,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.8,2.05,1.8 ours=4.89,2.15,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.8,2.05,1.5 ours=4.89,2.15,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.8,2.05,1.2 ours=4.89,2.15,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.8,2.05,0.9 ours=4.89,2.15,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.8,2.05,0.6 ours=4.89,2.15,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0,0.1   
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0.2,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,0,1.93    
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2.62,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.7375,5.0425,2.1575,2.4625,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_09.fds  -  251 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=4200 ours=3600
    REAL    differs           MISC                                       TMPA: ref=24 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.6,4.9,2,2.3,0.4,0.5         
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,1.9,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,2.5,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,4.5,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,2.5,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.1,0.2           
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.3,1.8           
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,1.9,2             
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.8,2.05,2.04 ours=4.89,2.15,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.8,2.05,1.8 ours=4.89,2.15,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.8,2.05,1.5 ours=4.89,2.15,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.8,2.05,1.2 ours=4.89,2.15,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.8,2.05,0.9 ours=4.89,2.15,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.8,2.05,0.6 ours=4.89,2.15,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0,0.1   
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0.2,0.3 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,1.83,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.105,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2.515,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,0,1.93    
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2,2,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,0,1.93 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.685,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 5.095,5.2,2.62,2.62,1.93,2.03 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,2.03,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2.62,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.7375,5.0425,2.1575,2.4625,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_10.fds  -  238 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,35,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=0,3.667,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=4200 ours=3600
    REAL    differs           MISC                                       TMPA: ref=24 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 4.6,4.9,2,2.3,0.4,0.5         
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,1.9,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,2.5,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,4.5,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 5.1,5.1,1.9,2.5,0,2.1  
    REAL    only in reference OBST STEEL PLATE XB 4.5,5.1,1.9,2.5,2.1,2.1 
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.1,0.2           
    REAL    only in reference HOLE  XB 5.05,5.15,2,2.4,0.3,1.8           
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,1.3,1.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.9,3.9,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,1.3,1.4      
    REAL    only in reference OBST PLATE XB 5.7,5.7,2.2,2.3,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.8,4.9,3.1,3.1,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    differs           DEVC STC-1                                 XYZ: ref=4.8,2.05,2.04 ours=4.89,2.15,2.08
    REAL    differs           DEVC STC-2                                 XYZ: ref=4.8,2.05,1.8 ours=4.89,2.15,1.84
    REAL    differs           DEVC STC-3                                 XYZ: ref=4.8,2.05,1.5 ours=4.89,2.15,1.54
    REAL    differs           DEVC STC-4                                 XYZ: ref=4.8,2.05,1.2 ours=4.89,2.15,1.24
    REAL    differs           DEVC STC-5                                 XYZ: ref=4.8,2.05,0.9 ours=4.89,2.15,0.94
    REAL    differs           DEVC STC-6                                 XYZ: ref=4.8,2.05,0.6 ours=4.89,2.15,0.64
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0,0.1   
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.1,0.2 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,0.2,0.3 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.105,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2.515,2.62,0.3,1.83 
    REAL    only in ours      OBST STEEL PLATE XB 5.2,5.2,2,2.62,1.83,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,4.58,2,2.62,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2,0,2.14    
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2.62,2.62,0,2.14 
    REAL    only in ours      OBST STEEL PLATE XB 4.58,5.2,2,2.62,2.14,2.14 
    REAL    only in ours      OBST WALL XB 4.7375,5.0425,2.1575,2.4625,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_11.fds  -  226 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=FINE MESH
    REAL    differs           MESH#1                                     XB: ref=3.667,5.5005,0,1.75,0,1.9 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT FINE MESH                             
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT SOUTH MESH                            
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT NORTH MESH                            
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=3600 ours=3000
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL                         
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 5.3,5.6,2,2.3,0.4,0.5         
    REAL    only in reference OBST FIRE XB 4.1,4.4,2,2.3,0.4,0.5         
    REAL    only in reference OBST PLATE XB 4.2,4.3,1.4,1.4,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.2,4.3,1.4,1.4,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.5,3.5,2.1,2.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.5,3.5,2.1,2.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 6.2,6.2,2.1,2.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 6.2,6.2,2.1,2.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.2,4.3,2.9,2.9,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.2,4.3,2.9,2.9,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    only in reference DEVC STC-1                                 
    REAL    only in reference DEVC STC-2                                 
    REAL    only in reference DEVC STC-3                                 
    REAL    only in reference DEVC STC-4                                 
    REAL    only in reference DEVC STC-5                                 
    REAL    only in reference DEVC STC-6                                 
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 4.895,5.2,1.8475,2.1525,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.895,5.2,2.7475,3.0525,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## cabinet_12.fds  -  226 real, 12 benign

    REAL    differs           MESH#1                                     IJK: ref=36,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=FINE MESH
    REAL    differs           MESH#1                                     XB: ref=3.667,5.5005,0,1.75,0,1.9 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT FINE MESH                             
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT SOUTH MESH                            
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT NORTH MESH                            
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=5400 ours=4500
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=GRAY
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=GRAY 50 ours=SILVER
    REAL    only in reference VENT OPEN XB 11.001,11.001,2.6,4.4,0,2.4   
    REAL    only in reference VENT HARDENED WALL                         
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    only in reference MATL INCONEL                               
    REAL    only in reference MATL CERABLANKET                           
    REAL    only in reference SURF PLATE                                 
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST FIRE XB 5.3,5.6,2,2.3,0.4,0.5         
    REAL    only in reference OBST FIRE XB 4.1,4.4,2,2.3,0.4,0.5         
    REAL    only in reference OBST PLATE XB 4.2,4.3,1.4,1.4,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.2,4.3,1.4,1.4,0.7,0.8      
    REAL    only in reference OBST PLATE XB 3.5,3.5,2.1,2.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 3.5,3.5,2.1,2.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 6.2,6.2,2.1,2.2,1.3,1.4      
    REAL    only in reference OBST PLATE XB 6.2,6.2,2.1,2.2,0.7,0.8      
    REAL    only in reference OBST PLATE XB 4.2,4.3,2.9,2.9,1.3,1.4      
    REAL    only in reference OBST PLATE XB 4.2,4.3,2.9,2.9,0.7,0.8      
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    only in reference DEVC PT-1                                  
    REAL    only in reference DEVC PT-2                                  
    REAL    only in reference DEVC PT-3                                  
    REAL    only in reference DEVC PT-4                                  
    REAL    only in reference DEVC PT-5                                  
    REAL    only in reference DEVC PT-6                                  
    REAL    only in reference DEVC PT-7                                  
    REAL    only in reference DEVC PT-8                                  
    REAL    only in reference DEVC STC-1                                 
    REAL    only in reference DEVC STC-2                                 
    REAL    only in reference DEVC STC-3                                 
    REAL    only in reference DEVC STC-4                                 
    REAL    only in reference DEVC STC-5                                 
    REAL    only in reference DEVC STC-6                                 
    REAL    only in reference DEVC TC-CAB                                
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=2.2 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=2.2 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP K_INC                                 
    REAL    only in reference RAMP C_INC                                 
    REAL    only in reference RAMP K_INS                                 
    REAL    only in reference RAMP FIRE RAMP                             
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 4.895,5.2,1.8475,2.1525,0.35,0.5 
    REAL    only in ours      OBST WALL XB 4.895,5.2,2.7475,3.0525,0.35,0.5 
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## corner_200_kW.fds  -  220 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=28,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=FINE_MESH
    REAL    differs           MESH#1                                     XB: ref=0,1.375,0,1.75,0,1.9 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT FINE_MESH                             
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL                         
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 0.05,0.3,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.15,0.4,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.25,0.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.35,0.6,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.55,0.8,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.05,1.3,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.65,1.9,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 0,0.65,0,0.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 0.1,0.75,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.2,0.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.3,0.95,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.5,1.15,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 1,1.65,1,1.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 1.6,2.25,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    differs           DEVC TC-C-01                               XYZ: ref=0.02,0.02,3.75 ours=0.02,0.02,3.78
    REAL    differs           DEVC TC-C-02                               XYZ: ref=0.02,0.02,3.5 ours=0.02,0.02,3.48
    REAL    differs           DEVC TC-C-03                               XYZ: ref=0.02,0.02,3.2 ours=0.02,0.02,3.18
    REAL    differs           DEVC TC-C-04                               XYZ: ref=0.02,0.02,2.9 ours=0.02,0.02,2.88
    REAL    differs           DEVC TC-C-05                               XYZ: ref=0.02,0.02,2.6 ours=0.02,0.02,2.58
    REAL    differs           DEVC TC-C-06                               XYZ: ref=0.02,0.02,2.3 ours=0.02,0.02,2.28
    REAL    differs           DEVC TC-C-07                               XYZ: ref=0.02,0.02,2 ours=0.02,0.02,1.98
    REAL    differs           DEVC TC-C-08                               XYZ: ref=0.02,0.02,1.7 ours=0.02,0.02,1.68
    REAL    differs           DEVC TC-C-09                               XYZ: ref=0.02,0.02,1.4 ours=0.02,0.02,1.38
    REAL    differs           DEVC TC-C-10                               XYZ: ref=0.02,0.02,1.1 ours=0.02,0.02,1.08
    REAL    differs           DEVC TC-C-11                               XYZ: ref=0.02,0.02,0.8 ours=0.02,0.02,0.78
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 0,0.6,0,0.6,0,0.54            
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## corner_300_kW.fds  -  220 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=28,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=FINE_MESH
    REAL    differs           MESH#1                                     XB: ref=0,1.375,0,1.75,0,1.9 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT FINE_MESH                             
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL                         
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 0.05,0.3,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.15,0.4,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.25,0.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.35,0.6,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.55,0.8,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.05,1.3,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.65,1.9,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 0,0.65,0,0.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 0.1,0.75,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.2,0.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.3,0.95,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.5,1.15,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 1,1.65,1,1.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 1.6,2.25,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    differs           DEVC TC-C-01                               XYZ: ref=0.02,0.02,3.75 ours=0.02,0.02,3.78
    REAL    differs           DEVC TC-C-02                               XYZ: ref=0.02,0.02,3.5 ours=0.02,0.02,3.48
    REAL    differs           DEVC TC-C-03                               XYZ: ref=0.02,0.02,3.2 ours=0.02,0.02,3.18
    REAL    differs           DEVC TC-C-04                               XYZ: ref=0.02,0.02,2.9 ours=0.02,0.02,2.88
    REAL    differs           DEVC TC-C-05                               XYZ: ref=0.02,0.02,2.6 ours=0.02,0.02,2.58
    REAL    differs           DEVC TC-C-06                               XYZ: ref=0.02,0.02,2.3 ours=0.02,0.02,2.28
    REAL    differs           DEVC TC-C-07                               XYZ: ref=0.02,0.02,2 ours=0.02,0.02,1.98
    REAL    differs           DEVC TC-C-08                               XYZ: ref=0.02,0.02,1.7 ours=0.02,0.02,1.68
    REAL    differs           DEVC TC-C-09                               XYZ: ref=0.02,0.02,1.4 ours=0.02,0.02,1.38
    REAL    differs           DEVC TC-C-10                               XYZ: ref=0.02,0.02,1.1 ours=0.02,0.02,1.08
    REAL    differs           DEVC TC-C-11                               XYZ: ref=0.02,0.02,0.8 ours=0.02,0.02,0.78
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 0,0.6,0,0.6,0,0.54            
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## corner_400_kW.fds  -  220 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=28,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=FINE_MESH
    REAL    differs           MESH#1                                     XB: ref=0,1.375,0,1.75,0,1.9 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT FINE_MESH                             
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH                                  
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL                         
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 0.05,0.3,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.15,0.4,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.25,0.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.35,0.6,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 0.55,0.8,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.05,1.3,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 1.65,1.9,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 0,0.65,0,0.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 0.1,0.75,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.2,0.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.3,0.95,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 0.5,1.15,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 1,1.65,1,1.65,0.3,0.5  
    REAL    only in reference OBST STEEL PLATE XB 1.6,2.25,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    differs           DEVC TC-C-01                               XYZ: ref=0.02,0.02,3.75 ours=0.02,0.02,3.78
    REAL    differs           DEVC TC-C-02                               XYZ: ref=0.02,0.02,3.5 ours=0.02,0.02,3.48
    REAL    differs           DEVC TC-C-03                               XYZ: ref=0.02,0.02,3.2 ours=0.02,0.02,3.18
    REAL    differs           DEVC TC-C-04                               XYZ: ref=0.02,0.02,2.9 ours=0.02,0.02,2.88
    REAL    differs           DEVC TC-C-05                               XYZ: ref=0.02,0.02,2.6 ours=0.02,0.02,2.58
    REAL    differs           DEVC TC-C-06                               XYZ: ref=0.02,0.02,2.3 ours=0.02,0.02,2.28
    REAL    differs           DEVC TC-C-07                               XYZ: ref=0.02,0.02,2 ours=0.02,0.02,1.98
    REAL    differs           DEVC TC-C-08                               XYZ: ref=0.02,0.02,1.7 ours=0.02,0.02,1.68
    REAL    differs           DEVC TC-C-09                               XYZ: ref=0.02,0.02,1.4 ours=0.02,0.02,1.38
    REAL    differs           DEVC TC-C-10                               XYZ: ref=0.02,0.02,1.1 ours=0.02,0.02,1.08
    REAL    differs           DEVC TC-C-11                               XYZ: ref=0.02,0.02,0.8 ours=0.02,0.02,0.78
    REAL    only in reference DEVC TC-W-01                               
    REAL    only in reference DEVC TC-W-02                               
    REAL    only in reference DEVC TC-W-03                               
    REAL    only in reference DEVC TC-W-04                               
    REAL    only in reference DEVC TC-W-05                               
    REAL    only in reference DEVC TC-W-06                               
    REAL    only in reference DEVC TC-W-07                               
    REAL    only in reference DEVC TC-W-08                               
    REAL    only in reference DEVC TC-W-09                               
    REAL    only in reference DEVC TC-W-10                               
    REAL    only in reference DEVC TC-W-11                               
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 0,0.6,0,0.6,0,0.54            
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## wall_200_kW.fds  -  223 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=22,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=0,2.2,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH2                                 
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH3                                 
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT FINE_MESH                             
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0,0.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1,1.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    differs           DEVC TC-W-01                               XYZ: ref=5.49,0.02,3.75 ours=5.5,0.02,3.78
    REAL    differs           DEVC TC-W-02                               XYZ: ref=5.49,0.02,3.5 ours=5.5,0.02,3.48
    REAL    differs           DEVC TC-W-03                               XYZ: ref=5.49,0.02,3.2 ours=5.5,0.02,3.18
    REAL    differs           DEVC TC-W-04                               XYZ: ref=5.49,0.02,2.9 ours=5.5,0.02,2.88
    REAL    differs           DEVC TC-W-05                               XYZ: ref=5.49,0.02,2.6 ours=5.5,0.02,2.58
    REAL    differs           DEVC TC-W-06                               XYZ: ref=5.49,0.02,2.3 ours=5.5,0.02,2.28
    REAL    differs           DEVC TC-W-07                               XYZ: ref=5.49,0.02,2 ours=5.5,0.02,1.98
    REAL    differs           DEVC TC-W-08                               XYZ: ref=5.49,0.02,1.7 ours=5.5,0.02,1.68
    REAL    differs           DEVC TC-W-09                               XYZ: ref=5.49,0.02,1.4 ours=5.5,0.02,1.38
    REAL    differs           DEVC TC-W-10                               XYZ: ref=5.49,0.02,1.1 ours=5.5,0.02,1.08
    REAL    differs           DEVC TC-W-11                               XYZ: ref=5.49,0.02,0.8 ours=5.5,0.02,0.78
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 5.2,5.8,0,0.6,0,0.54          
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## wall_300_kW.fds  -  223 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=22,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=0,2.2,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH2                                 
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH3                                 
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT FINE_MESH                             
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0,0.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1,1.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    differs           DEVC TC-W-01                               XYZ: ref=5.49,0.02,3.75 ours=5.5,0.02,3.78
    REAL    differs           DEVC TC-W-02                               XYZ: ref=5.49,0.02,3.5 ours=5.5,0.02,3.48
    REAL    differs           DEVC TC-W-03                               XYZ: ref=5.49,0.02,3.2 ours=5.5,0.02,3.18
    REAL    differs           DEVC TC-W-04                               XYZ: ref=5.49,0.02,2.9 ours=5.5,0.02,2.88
    REAL    differs           DEVC TC-W-05                               XYZ: ref=5.49,0.02,2.6 ours=5.5,0.02,2.58
    REAL    differs           DEVC TC-W-06                               XYZ: ref=5.49,0.02,2.3 ours=5.5,0.02,2.28
    REAL    differs           DEVC TC-W-07                               XYZ: ref=5.49,0.02,2 ours=5.5,0.02,1.98
    REAL    differs           DEVC TC-W-08                               XYZ: ref=5.49,0.02,1.7 ours=5.5,0.02,1.68
    REAL    differs           DEVC TC-W-09                               XYZ: ref=5.49,0.02,1.4 ours=5.5,0.02,1.38
    REAL    differs           DEVC TC-W-10                               XYZ: ref=5.49,0.02,1.1 ours=5.5,0.02,1.08
    REAL    differs           DEVC TC-W-11                               XYZ: ref=5.49,0.02,0.8 ours=5.5,0.02,0.78
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 5.2,5.8,0,0.6,0,0.54          
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       

## wall_400_kW.fds  -  223 real, 14 benign

    REAL    differs           MESH#1                                     IJK: ref=22,36,38 ours=122,72,39
    REAL    reference only    MESH#1                                     MULT_ID=MESH1
    REAL    differs           MESH#1                                     XB: ref=0,2.2,0,3.5,0,3.8 ours=-0.1,12.1,-0.1,7.1,0,3.9
    REAL    only in reference MULT MESH1                                 
    REAL    only in reference MESH#2                                     
    REAL    only in reference MULT MESH2                                 
    REAL    only in reference MESH#3                                     
    REAL    only in reference MULT MESH3                                 
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT FINE_MESH                             
    REAL    reference only    TIME                                       TIME_SHRINK_FACTOR=5
    REAL    differs           TIME                                       T_END: ref=7500 ours=1800
    REAL    differs           MISC                                       TMPA: ref=27 ours=20
    REAL    only in reference MATL GYPSUM BOARD                          
    REAL    differs           SURF WALL                                  BACKING: ref=VOID ours=EXPOSED
    REAL    reference only    SURF WALL                                  DEFAULT=True
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=GYPSUM BOARD ours=WALL MATERIAL
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.016 ours=0.1
    REAL    only in reference MATL DUROCK                                
    REAL    only in reference SURF HARDENED WALL                         
    REAL    differs           MATL STEEL                                 CONDUCTIVITY: ref=54 ours=45.8
    REAL    differs           MATL STEEL                                 DENSITY: ref=7833 ours=7850
    REAL    ours only         MATL STEEL                                 EMISSIVITY=0.8
    REAL    differs           MATL STEEL                                 SPECIFIC_HEAT: ref=0.465 ours=0.46
    REAL    ours only         SURF STEEL PLATE                           BACKING=EXPOSED
    REAL    differs           SURF STEEL PLATE                           COLOR: ref=BLACK ours=SILVER
    REAL    differs           SURF STEEL PLATE                           THICKNESS: ref=0.003 ours=0.0028
    REAL    only in reference VENT OPEN XB 11,11,2.6,4.4,0,2.4           
    REAL    only in reference VENT HARDENED WALL MB ZMIN                 
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,0,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,0,0,3,0,3.8        
    REAL    only in reference VENT HARDENED WALL XB 0,7,0,3,3.8,3.8      
    REAL    differs           REAC#1 METHANE                             RADIATIVE_FRACTION: ref=0.25 ours=0.35
    REAL    differs           REAC#1 METHANE                             SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference MULT VENT                                  
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.05,0.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.15,0.4,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.25,0.5,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.35,0.6,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,0.55,0.8,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.05,1.3,0.5,0.5     
    REAL    only in reference VENT FIRE XB 5.25,5.5,1.65,1.9,0.5,0.5     
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0,0.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.1,0.75,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.2,0.85,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.3,0.95,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,0.5,1.15,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1,1.65,0.3,0.5 
    REAL    only in reference OBST STEEL PLATE XB 5.2,5.85,1.6,2.25,0.3,0.5 
    REAL    only in reference CTRL POSITION 1 CONTROL                    
    REAL    only in reference CTRL POSITION 2 CONTROL                    
    REAL    only in reference CTRL POSITION 3 CONTROL                    
    REAL    only in reference CTRL POSITION 4 CONTROL                    
    REAL    only in reference CTRL POSITION 5 CONTROL                    
    REAL    only in reference CTRL POSITION 6 CONTROL                    
    REAL    only in reference CTRL POSITION 7 CONTROL                    
    REAL    only in reference DEVC TIME                                  
    REAL    only in reference DEVC TC-AG-01                              
    REAL    only in reference DEVC TC-AG-02                              
    REAL    only in reference DEVC TC-AG-03                              
    REAL    only in reference DEVC TC-AG-04                              
    REAL    only in reference DEVC TC-AG-05                              
    REAL    only in reference DEVC TC-AG-06                              
    REAL    only in reference DEVC TC-AG-07                              
    REAL    only in reference DEVC TC-AG-08                              
    REAL    only in reference DEVC TC-AG-09                              
    REAL    only in reference DEVC TC-AG-10                              
    REAL    only in reference DEVC TC-AG-11                              
    REAL    only in reference DEVC TC-AG-12                              
    REAL    only in reference DEVC TC-AG-13                              
    REAL    only in reference DEVC TC-AG-14                              
    REAL    only in reference DEVC TC-AG-15                              
    REAL    only in reference DEVC TC-AG-16                              
    REAL    only in reference DEVC TC-AG-17                              
    REAL    only in reference DEVC TC-AG-18                              
    REAL    only in reference DEVC TC-AG-19                              
    REAL    only in reference DEVC TC-AG-20                              
    REAL    only in reference DEVC TC-AG-21                              
    REAL    only in reference DEVC TC-AG-22                              
    REAL    only in reference DEVC TC-AG-23                              
    REAL    only in reference DEVC TC-AG-24                              
    REAL    only in reference DEVC TC-AG-25                              
    REAL    only in reference DEVC TC-AG-26                              
    REAL    only in reference DEVC TC-AG-27                              
    REAL    only in reference DEVC TC-AG-28                              
    REAL    only in reference DEVC TC-AG-29                              
    REAL    only in reference DEVC TC-BG-01                              
    REAL    only in reference DEVC TC-BG-02                              
    REAL    only in reference DEVC TC-BG-03                              
    REAL    only in reference DEVC TC-BG-04                              
    REAL    only in reference DEVC TC-BG-05                              
    REAL    only in reference DEVC TC-BG-06                              
    REAL    only in reference DEVC TC-BG-07                              
    REAL    only in reference DEVC TC-BG-08                              
    REAL    only in reference DEVC TC-BG-09                              
    REAL    only in reference DEVC TC-BG-10                              
    REAL    only in reference DEVC TC-BG-11                              
    REAL    only in reference DEVC TC-BG-12                              
    REAL    only in reference DEVC TC-BG-13                              
    REAL    only in reference DEVC TC-BG-14                              
    REAL    only in reference DEVC TC-BG-15                              
    REAL    only in reference DEVC TC-BG-16                              
    REAL    only in reference DEVC TC-BG-17                              
    REAL    only in reference DEVC TC-BG-18                              
    REAL    only in reference DEVC TC-BG-19                              
    REAL    only in reference DEVC TC-BG-20                              
    REAL    only in reference DEVC TC-BG-21                              
    REAL    only in reference DEVC TC-BG-22                              
    REAL    only in reference DEVC TC-BG-23                              
    REAL    only in reference DEVC TC-BG-24                              
    REAL    only in reference DEVC TC-BG-25                              
    REAL    only in reference DEVC TC-BG-26                              
    REAL    only in reference DEVC TC-BG-27                              
    REAL    only in reference DEVC TC-BG-28                              
    REAL    only in reference DEVC TC-BG-29                              
    REAL    only in reference DEVC TC-CG-01                              
    REAL    only in reference DEVC TC-CG-02                              
    REAL    only in reference DEVC TC-CG-03                              
    REAL    only in reference DEVC TC-CG-04                              
    REAL    only in reference DEVC TC-CG-05                              
    REAL    only in reference DEVC TC-CG-06                              
    REAL    only in reference DEVC TC-CG-07                              
    REAL    only in reference DEVC TC-CG-08                              
    REAL    only in reference DEVC TC-CG-09                              
    REAL    only in reference DEVC TC-CG-10                              
    REAL    only in reference DEVC TC-CG-11                              
    REAL    only in reference DEVC TC-CG-12                              
    REAL    only in reference DEVC TC-CG-13                              
    REAL    only in reference DEVC TC-CG-14                              
    REAL    only in reference DEVC TC-CG-15                              
    REAL    only in reference DEVC TC-CG-16                              
    REAL    only in reference DEVC TC-CG-17                              
    REAL    only in reference DEVC TC-CG-18                              
    REAL    only in reference DEVC TC-CG-19                              
    REAL    only in reference DEVC TC-CG-20                              
    REAL    only in reference DEVC TC-CG-21                              
    REAL    only in reference DEVC TC-CG-22                              
    REAL    only in reference DEVC TC-CG-23                              
    REAL    only in reference DEVC TC-CG-24                              
    REAL    only in reference DEVC TC-CG-25                              
    REAL    only in reference DEVC TC-CG-26                              
    REAL    only in reference DEVC TC-CG-27                              
    REAL    only in reference DEVC TC-CG-28                              
    REAL    only in reference DEVC TC-CG-29                              
    REAL    differs           DEVC TC-WT-01                              XYZ: ref=3.6,3.6,3.75 ours=2.75,3.5,3.78
    REAL    differs           DEVC TC-WT-02                              XYZ: ref=3.6,3.6,3.5 ours=2.75,3.5,3.48
    REAL    differs           DEVC TC-WT-03                              XYZ: ref=3.6,3.6,3.2 ours=2.75,3.5,3.18
    REAL    differs           DEVC TC-WT-04                              XYZ: ref=3.6,3.6,2.9 ours=2.75,3.5,2.88
    REAL    differs           DEVC TC-WT-05                              XYZ: ref=3.6,3.6,2.6 ours=2.75,3.5,2.58
    REAL    differs           DEVC TC-WT-06                              XYZ: ref=3.6,3.6,2.3 ours=2.75,3.5,2.28
    REAL    differs           DEVC TC-WT-07                              XYZ: ref=3.6,3.6,2 ours=2.75,3.5,1.98
    REAL    differs           DEVC TC-WT-08                              XYZ: ref=3.6,3.6,1.7 ours=2.75,3.5,1.68
    REAL    differs           DEVC TC-WT-09                              XYZ: ref=3.6,3.6,1.4 ours=2.75,3.5,1.38
    REAL    differs           DEVC TC-WT-10                              XYZ: ref=3.6,3.6,1.1 ours=2.75,3.5,1.08
    REAL    differs           DEVC TC-WT-11                              XYZ: ref=3.6,3.6,0.8 ours=2.75,3.5,0.78
    REAL    differs           DEVC TC-WT-12                              XYZ: ref=3.6,3.6,0.5 ours=2.75,3.5,0.48
    REAL    differs           DEVC TC-WT-13                              XYZ: ref=3.6,3.6,0.2 ours=2.75,3.5,0.18
    REAL    differs           DEVC TC-ET-01                              XYZ: ref=7.4,3.6,3.75 ours=8.25,3.5,3.78
    REAL    differs           DEVC TC-ET-02                              XYZ: ref=7.4,3.6,3.5 ours=8.25,3.5,3.48
    REAL    differs           DEVC TC-ET-03                              XYZ: ref=7.4,3.6,3.2 ours=8.25,3.5,3.18
    REAL    differs           DEVC TC-ET-04                              XYZ: ref=7.4,3.6,2.9 ours=8.25,3.5,2.88
    REAL    differs           DEVC TC-ET-05                              XYZ: ref=7.4,3.6,2.6 ours=8.25,3.5,2.58
    REAL    differs           DEVC TC-ET-06                              XYZ: ref=7.4,3.6,2.3 ours=8.25,3.5,2.28
    REAL    differs           DEVC TC-ET-07                              XYZ: ref=7.4,3.6,2 ours=8.25,3.5,1.98
    REAL    differs           DEVC TC-ET-08                              XYZ: ref=7.4,3.6,1.7 ours=8.25,3.5,1.68
    REAL    differs           DEVC TC-ET-09                              XYZ: ref=7.4,3.6,1.4 ours=8.25,3.5,1.38
    REAL    differs           DEVC TC-ET-10                              XYZ: ref=7.4,3.6,1.1 ours=8.25,3.5,1.08
    REAL    differs           DEVC TC-ET-11                              XYZ: ref=7.4,3.6,0.8 ours=8.25,3.5,0.78
    REAL    differs           DEVC TC-ET-12                              XYZ: ref=7.4,3.6,0.5 ours=8.25,3.5,0.48
    REAL    differs           DEVC TC-ET-13                              XYZ: ref=7.4,3.6,0.2 ours=8.25,3.5,0.18
    REAL    only in reference DEVC TC-C-01                               
    REAL    only in reference DEVC TC-C-02                               
    REAL    only in reference DEVC TC-C-03                               
    REAL    only in reference DEVC TC-C-04                               
    REAL    only in reference DEVC TC-C-05                               
    REAL    only in reference DEVC TC-C-06                               
    REAL    only in reference DEVC TC-C-07                               
    REAL    only in reference DEVC TC-C-08                               
    REAL    only in reference DEVC TC-C-09                               
    REAL    only in reference DEVC TC-C-10                               
    REAL    only in reference DEVC TC-C-11                               
    REAL    differs           DEVC TC-W-01                               XYZ: ref=5.49,0.02,3.75 ours=5.5,0.02,3.78
    REAL    differs           DEVC TC-W-02                               XYZ: ref=5.49,0.02,3.5 ours=5.5,0.02,3.48
    REAL    differs           DEVC TC-W-03                               XYZ: ref=5.49,0.02,3.2 ours=5.5,0.02,3.18
    REAL    differs           DEVC TC-W-04                               XYZ: ref=5.49,0.02,2.9 ours=5.5,0.02,2.88
    REAL    differs           DEVC TC-W-05                               XYZ: ref=5.49,0.02,2.6 ours=5.5,0.02,2.58
    REAL    differs           DEVC TC-W-06                               XYZ: ref=5.49,0.02,2.3 ours=5.5,0.02,2.28
    REAL    differs           DEVC TC-W-07                               XYZ: ref=5.49,0.02,2 ours=5.5,0.02,1.98
    REAL    differs           DEVC TC-W-08                               XYZ: ref=5.49,0.02,1.7 ours=5.5,0.02,1.68
    REAL    differs           DEVC TC-W-09                               XYZ: ref=5.49,0.02,1.4 ours=5.5,0.02,1.38
    REAL    differs           DEVC TC-W-10                               XYZ: ref=5.49,0.02,1.1 ours=5.5,0.02,1.08
    REAL    differs           DEVC TC-W-11                               XYZ: ref=5.49,0.02,0.8 ours=5.5,0.02,0.78
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=20 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF PBY=3.6 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.1 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=2.7 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=3.3 QUANTITY=TEMPERATURE 
    REAL    only in reference RAMP TIMER 1                               
    REAL    only in reference RAMP TIMER 2                               
    REAL    only in reference RAMP TIMER 3                               
    REAL    only in reference RAMP TIMER 4                               
    REAL    only in reference RAMP TIMER 5                               
    REAL    only in reference RAMP TIMER 6                               
    REAL    only in reference RAMP TIMER 7                               
    REAL    only in ours      MATL WALL MATERIAL                         
    REAL    only in ours      SURF BURNER                                
    REAL    only in ours      OBST WALL XB 0,11,0,7,-0.1,0               
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,7.1,3.8,3.9    
    REAL    only in ours      OBST WALL XB -0.1,11.1,-0.1,0,0,3.8        
    REAL    only in ours      OBST WALL XB -0.1,11.1,7,7.1,0,3.8         
    REAL    only in ours      OBST WALL XB -0.1,0,0,7,0,3.8              
    REAL    only in ours      OBST WALL XB 11,11.1,0,7,0,3.8             
    REAL    only in ours      OBST WALL XB 5.2,5.8,0,0.6,0,0.54          
    REAL    only in ours      HOLE  XB 10.95,11.15,2.6,4.4,0,2.4         
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         SURF WALL                                  COLOR=GRAY
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF WALL                                  RGB=200,200,200
    benign  ours only         SURF STEEL PLATE                           GEOMETRY=CARTESIAN
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      RADI                                       
