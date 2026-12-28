# McCaffrey_Plume: FireTwins-generated vs firemodels/fds Validation input files

## McCaffrey_14_kW_11.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=37,37,40 ours=74,74,148
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_14_kW_21.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,49 ours=142,142,284
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.30543,0.30543,-0.30543,0.30543,-0.3,0.370954 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_14_kW_45.fds  -  69 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,45 ours=304,304,606
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.152715,0.152715,-0.152715,0.152715,-0.3,0.00542986 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    only in reference MESH#7                                     
    REAL    only in reference MESH#8                                     
    REAL    only in reference MESH#9                                     
    REAL    only in reference MESH#10                                    
    REAL    only in reference MESH#11                                    
    REAL    only in reference MESH#12                                    
    REAL    only in reference MESH#13                                    
    REAL    only in reference MESH#14                                    
    REAL    only in reference MESH#15                                    
    REAL    only in reference MESH#16                                    
    REAL    only in reference MESH#17                                    
    REAL    only in reference MESH#18                                    
    REAL    only in reference MESH#19                                    
    REAL    only in reference MESH#20                                    
    REAL    only in reference MESH#21                                    
    REAL    only in reference MESH#22                                    
    REAL    only in reference MESH#23                                    
    REAL    only in reference MESH#24                                    
    REAL    only in reference MESH#25                                    
    REAL    only in reference MESH#26                                    
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_14_kW_5.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=17,17,18 ours=34,34,68
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_22_kW_11.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=37,37,40 ours=64,64,126
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_22_kW_21.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,49 ours=120,120,242
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.30543,0.30543,-0.30543,0.30543,-0.3,0.370954 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_22_kW_45.fds  -  69 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,45 ours=258,258,516
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.152715,0.152715,-0.152715,0.152715,-0.3,0.00542986 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    only in reference MESH#7                                     
    REAL    only in reference MESH#8                                     
    REAL    only in reference MESH#9                                     
    REAL    only in reference MESH#10                                    
    REAL    only in reference MESH#11                                    
    REAL    only in reference MESH#12                                    
    REAL    only in reference MESH#13                                    
    REAL    only in reference MESH#14                                    
    REAL    only in reference MESH#15                                    
    REAL    only in reference MESH#16                                    
    REAL    only in reference MESH#17                                    
    REAL    only in reference MESH#18                                    
    REAL    only in reference MESH#19                                    
    REAL    only in reference MESH#20                                    
    REAL    only in reference MESH#21                                    
    REAL    only in reference MESH#22                                    
    REAL    only in reference MESH#23                                    
    REAL    only in reference MESH#24                                    
    REAL    only in reference MESH#25                                    
    REAL    only in reference MESH#26                                    
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_22_kW_5.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=17,17,18 ours=28,28,58
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_33_kW_11.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=37,37,40 ours=54,54,106
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_33_kW_21.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,49 ours=102,102,204
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.30543,0.30543,-0.30543,0.30543,-0.3,0.370954 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_33_kW_45.fds  -  69 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,45 ours=218,218,436
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.152715,0.152715,-0.152715,0.152715,-0.3,0.00542986 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    only in reference MESH#7                                     
    REAL    only in reference MESH#8                                     
    REAL    only in reference MESH#9                                     
    REAL    only in reference MESH#10                                    
    REAL    only in reference MESH#11                                    
    REAL    only in reference MESH#12                                    
    REAL    only in reference MESH#13                                    
    REAL    only in reference MESH#14                                    
    REAL    only in reference MESH#15                                    
    REAL    only in reference MESH#16                                    
    REAL    only in reference MESH#17                                    
    REAL    only in reference MESH#18                                    
    REAL    only in reference MESH#19                                    
    REAL    only in reference MESH#20                                    
    REAL    only in reference MESH#21                                    
    REAL    only in reference MESH#22                                    
    REAL    only in reference MESH#23                                    
    REAL    only in reference MESH#24                                    
    REAL    only in reference MESH#25                                    
    REAL    only in reference MESH#26                                    
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_33_kW_5.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=17,17,18 ours=24,24,48
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_45_kW_11.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=37,37,40 ours=48,48,94
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_45_kW_21.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,49 ours=90,90,180
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.30543,0.30543,-0.30543,0.30543,-0.3,0.370954 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_45_kW_45.fds  -  69 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,45 ours=192,192,386
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.152715,0.152715,-0.152715,0.152715,-0.3,0.00542986 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    only in reference MESH#7                                     
    REAL    only in reference MESH#8                                     
    REAL    only in reference MESH#9                                     
    REAL    only in reference MESH#10                                    
    REAL    only in reference MESH#11                                    
    REAL    only in reference MESH#12                                    
    REAL    only in reference MESH#13                                    
    REAL    only in reference MESH#14                                    
    REAL    only in reference MESH#15                                    
    REAL    only in reference MESH#16                                    
    REAL    only in reference MESH#17                                    
    REAL    only in reference MESH#18                                    
    REAL    only in reference MESH#19                                    
    REAL    only in reference MESH#20                                    
    REAL    only in reference MESH#21                                    
    REAL    only in reference MESH#22                                    
    REAL    only in reference MESH#23                                    
    REAL    only in reference MESH#24                                    
    REAL    only in reference MESH#25                                    
    REAL    only in reference MESH#26                                    
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_45_kW_5.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=17,17,18 ours=22,22,42
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_57_kW_11.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=37,37,40 ours=42,42,86
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_57_kW_21.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,49 ours=82,82,164
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.30543,0.30543,-0.30543,0.30543,-0.3,0.370954 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_57_kW_45.fds  -  69 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=45,45,45 ours=174,174,350
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.152715,0.152715,-0.152715,0.152715,-0.3,0.00542986 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    only in reference MESH#7                                     
    REAL    only in reference MESH#8                                     
    REAL    only in reference MESH#9                                     
    REAL    only in reference MESH#10                                    
    REAL    only in reference MESH#11                                    
    REAL    only in reference MESH#12                                    
    REAL    only in reference MESH#13                                    
    REAL    only in reference MESH#14                                    
    REAL    only in reference MESH#15                                    
    REAL    only in reference MESH#16                                    
    REAL    only in reference MESH#17                                    
    REAL    only in reference MESH#18                                    
    REAL    only in reference MESH#19                                    
    REAL    only in reference MESH#20                                    
    REAL    only in reference MESH#21                                    
    REAL    only in reference MESH#22                                    
    REAL    only in reference MESH#23                                    
    REAL    only in reference MESH#24                                    
    REAL    only in reference MESH#25                                    
    REAL    only in reference MESH#26                                    
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## McCaffrey_57_kW_5.fds  -  43 real, 11 benign

    REAL    only in reference MULT M1                                    
    REAL    differs           MESH#1                                     IJK: ref=17,17,18 ours=20,20,38
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.5,0.5,-0.5,0.5,-0.3,0.790909 ours=-0.6,0.6,-0.6,0.6,0,2.4
    REAL    differs           SURF BURNER                                COLOR: ref=RED ours=ORANGE
    REAL    only in reference OBST BURNER XB -0.15,0.15,-0.15,0.15,-0.1,0 
    REAL    only in reference SPEC LNG                                   
    REAL    only in reference REAC#1 LNG                                 
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference DEVC TMP                                   
    REAL    only in reference DEVC BDP                                   
    REAL    only in reference DEVC VEL                                   
    REAL    only in reference DEVC W-VEL                                 
    REAL    only in reference PROP TC                                    
    REAL    only in reference PROP BP                                    
    REAL    only in reference SLCF PBY=0 QUANTITY=TEMPERATURE VECTOR=True 
    REAL    only in ours      DUMP                                       
    REAL    only in ours      REAC#1 METHANE                             
    REAL    only in ours      VENT BURNER XB -0.15,0.15,-0.15,0.15,0,0   
    REAL    only in ours      DEVC TC_1                                  
    REAL    only in ours      DEVC W_1                                   
    REAL    only in ours      DEVC TC_2                                  
    REAL    only in ours      DEVC W_2                                   
    REAL    only in ours      DEVC TC_3                                  
    REAL    only in ours      DEVC W_3                                   
    REAL    only in ours      DEVC TC_4                                  
    REAL    only in ours      DEVC W_4                                   
    REAL    only in ours      DEVC TC_5                                  
    REAL    only in ours      DEVC W_5                                   
    REAL    only in ours      DEVC TC_6                                  
    REAL    only in ours      DEVC W_6                                   
    REAL    only in ours      DEVC TC_7                                  
    REAL    only in ours      DEVC W_7                                   
    REAL    only in ours      DEVC TC_8                                  
    REAL    only in ours      DEVC W_8                                   
    REAL    only in ours      DEVC TC_9                                  
    REAL    only in ours      DEVC W_9                                   
    REAL    only in ours      DEVC TC_10                                 
    REAL    only in ours      DEVC W_10                                  
    REAL    only in ours      DEVC TC_11                                 
    REAL    only in ours      DEVC W_11                                  
    REAL    only in ours      DEVC TC_12                                 
    REAL    only in ours      DEVC W_12                                  
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_ZMAX
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
