# Vettori_Flat_Ceiling: FireTwins-generated vs firemodels/fds Validation input files

## Vettori_OBSTRUCTED_CORNER_FAST.fds  -  161 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_CORNER_MED.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_CORNER_SLOW.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_OPEN_FAST.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_OPEN_MED.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_OPEN_SLOW.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_WALL_FAST.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_WALL_MED.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_OBSTRUCTED_WALL_SLOW.fds  -  162 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.64 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference OBST WOOD BEAM XB 0.368,0.4048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 0.7728,0.8096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.1776,1.2144,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.5824,1.6192,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 1.9872,2.024,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.392,2.4288,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 2.7968,2.8336,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.2016,3.2384,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 3.6064,3.6432,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.0112,4.048,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.416,4.4528,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 4.8208,4.8576,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.2256,5.2624,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 5.6304,5.6672,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.0352,6.072,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.44,6.4768,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 6.8448,6.8816,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.2496,7.2864,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 7.6544,7.6912,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.0592,8.096,0,5.6,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.464,8.5008,0,2.8,2.4,2.64 
    REAL    only in reference OBST WOOD BEAM XB 8.8688,8.9056,0,2.8,2.4,2.64 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.5873,2.6        
    REAL    only in ours      OBST JOIST XB 0.186,0.224,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 0.596,0.634,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.006,1.044,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.416,1.454,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 1.826,1.864,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.236,2.274,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 2.646,2.684,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.056,3.094,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.466,3.504,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 3.876,3.914,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.286,4.324,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 4.696,4.734,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.106,5.144,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.516,5.554,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 5.926,5.964,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.336,6.374,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 6.746,6.784,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.156,7.194,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.566,7.604,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 7.976,8.014,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.386,8.424,0,5.6,2.36,2.5873 
    REAL    only in ours      OBST JOIST XB 8.796,8.834,0,5.6,2.36,2.5873 
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_CORNER_FAST.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_CORNER_MED.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_CORNER_SLOW.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 0,0.7,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 0,0.6,0,0.6,0.3,0.3         
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 0,0.7,0,0.7,0,0.1           
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_OPEN_FAST.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_OPEN_MED.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_OPEN_SLOW.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,1,2,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,1,1.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,1.3,2,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_WALL_FAST.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=100 ours=130
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=FAST ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP FAST                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_WALL_MED.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=230
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=MEDIUM ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP MEDIUM                                
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       

## Vettori_SMOOTH_WALL_SLOW.fds  -  118 real, 15 benign

    REAL    differs           MESH#1                                     IJK: ref=96,54,30 ours=92,56,26
    REAL    differs           MESH#1                                     XB: ref=0,9.2,0,5.6,0,2.44 ours=0,9.2,0,5.6,0,2.6
    REAL    reference only    TIME                                       DT=0.1
    REAL    differs           TIME                                       T_END: ref=370 ours=400
    REAL    differs           SURF BURNER                                HRRPUA: ref=2930 ours=1000
    REAL    differs           SURF BURNER                                RAMP_Q: ref=SLOW ours=HRR
    REAL    only in reference MATL WALL                                  
    REAL    ours only         SURF WALL                                  BACKING=EXPOSED
    REAL    differs           SURF WALL                                  COLOR: ref=BEIGE ours=WHITE
    REAL    differs           SURF WALL                                  MATL_ID(1,1): ref=WALL ours=GYPSUM
    REAL    differs           SURF WALL                                  THICKNESS: ref=0.012 ours=0.0127
    REAL    differs           MATL WOOD                                  CONDUCTIVITY: ref=0.14 ours=0.13
    REAL    differs           MATL WOOD                                  DENSITY: ref=640 ours=500
    REAL    differs           MATL WOOD                                  SPECIFIC_HEAT: ref=2.85 ours=2.5
    REAL    only in reference SURF CEILING                               
    REAL    only in reference SURF WOOD BEAM                             
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF STEEL BEAM                            
    REAL    only in reference PROP RESIDENTIAL QUICK RESPONSE            
    REAL    only in reference OBST STEEL BEAM XB 4.3,5,0,1,0,0.3         
    REAL    only in reference OBST STEEL BEAM XB 0,9.2,2.72,2.8,2.22,2.4 
    REAL    only in reference VENT BURNER XB 4.3,4.9,0,0.6,0.3,0.3       
    REAL    only in reference VENT OPEN XB 8.3,9.2,2.9,5.6,2.64,2.64     
    REAL    only in reference VENT CEILING MB ZMAX                       
    REAL    only in reference VENT WALL MB XMAX                          
    REAL    only in reference VENT WALL MB XMIN                          
    REAL    only in reference VENT WALL MB YMAX                          
    REAL    only in reference VENT WALL MB YMIN                          
    REAL    only in reference SLCF PBZ=2.6 QUANTITY=TEMPERATURE          
    REAL    only in reference CTRL ACT1                                  
    REAL    only in reference CTRL ACT2                                  
    REAL    only in reference CTRL ACT3                                  
    REAL    only in reference CTRL ACT4                                  
    REAL    only in reference DEVC SPRINKLER 1                           
    REAL    only in reference DEVC SPRINKLER 2                           
    REAL    only in reference DEVC SPRINKLER 3                           
    REAL    only in reference DEVC SPRINKLER 4                           
    REAL    only in reference DEVC TC_1_01                               
    REAL    only in reference DEVC TC_1_02                               
    REAL    only in reference DEVC TC_1_03                               
    REAL    only in reference DEVC TC_1_04                               
    REAL    only in reference DEVC TC_1_05                               
    REAL    only in reference DEVC TC_1_06                               
    REAL    only in reference DEVC TC_1_07                               
    REAL    only in reference DEVC TC_1_08                               
    REAL    only in reference DEVC TC_1_09                               
    REAL    only in reference DEVC TC_1_10                               
    REAL    only in reference DEVC TC_1_11                               
    REAL    only in reference DEVC TC_1_12                               
    REAL    only in reference DEVC TC_2_01                               
    REAL    only in reference DEVC TC_2_02                               
    REAL    only in reference DEVC TC_2_03                               
    REAL    only in reference DEVC TC_2_04                               
    REAL    only in reference DEVC TC_2_05                               
    REAL    only in reference DEVC TC_2_06                               
    REAL    only in reference DEVC TC_2_07                               
    REAL    only in reference DEVC TC_2_08                               
    REAL    only in reference DEVC TC_2_09                               
    REAL    only in reference DEVC TC_2_10                               
    REAL    only in reference DEVC TC_2_11                               
    REAL    only in reference DEVC TC_2_12                               
    REAL    only in reference DEVC TC_3_01                               
    REAL    only in reference DEVC TC_3_02                               
    REAL    only in reference DEVC TC_3_03                               
    REAL    only in reference DEVC TC_3_04                               
    REAL    only in reference DEVC TC_3_05                               
    REAL    only in reference DEVC TC_3_06                               
    REAL    only in reference DEVC TC_3_07                               
    REAL    only in reference DEVC TC_3_08                               
    REAL    only in reference DEVC TC_3_09                               
    REAL    only in reference DEVC TC_3_10                               
    REAL    only in reference DEVC TC_3_11                               
    REAL    only in reference DEVC TC_3_12                               
    REAL    only in reference DEVC TC_4_01                               
    REAL    only in reference DEVC TC_4_02                               
    REAL    only in reference DEVC TC_4_03                               
    REAL    only in reference DEVC TC_4_04                               
    REAL    only in reference DEVC TC_4_05                               
    REAL    only in reference DEVC TC_4_06                               
    REAL    only in reference DEVC TC_4_07                               
    REAL    only in reference DEVC TC_4_08                               
    REAL    only in reference DEVC TC_4_09                               
    REAL    only in reference DEVC TC_4_10                               
    REAL    only in reference DEVC TC_4_11                               
    REAL    only in reference DEVC TC_4_12                               
    REAL    only in reference DEVC BDP_1_01                              
    REAL    only in reference DEVC BDP_1_02                              
    REAL    only in reference DEVC BDP_1_03                              
    REAL    only in reference DEVC BDP_1_04                              
    REAL    only in reference DEVC BDP_2_01                              
    REAL    only in reference DEVC BDP_2_02                              
    REAL    only in reference DEVC BDP_2_03                              
    REAL    only in reference DEVC BDP_2_04                              
    REAL    only in reference DEVC ACTS                                  
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=4 ours=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       SIG_FIGS=4
    REAL    reference only    DUMP                                       SIG_FIGS_EXP=2
    REAL    only in reference RAMP SLOW                                  
    REAL    only in ours      MATL GYPSUM                                
    REAL    only in ours      SURF JOIST                                 
    REAL    only in ours      OBST BURNER XB 4.6,5.3,0,0.7,0,0.1         
    REAL    only in ours      OBST WALL XB 0,9.2,0,5.6,2.36,2.6          
    REAL    only in ours      VENT OPEN XB 9.2,9.2,0,1,0,2               
    REAL    only in ours      DEVC TC_CEILING_1                          
    REAL    only in ours      DEVC TC_CEILING_2                          
    REAL    only in ours      DEVC TC_CEILING_3                          
    REAL    only in ours      DEVC TC_PLUME_1                            
    REAL    only in ours      DEVC TC_PLUME_2                            
    REAL    only in ours      DEVC TC_PLUME_3                            
    REAL    only in ours      DEVC TC_PLUME_4                            
    REAL    only in ours      DEVC TC_PLUME_5                            
    REAL    only in ours      DEVC TC_PLUME_6                            
    REAL    only in ours      RAMP HRR                                   
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         REAC#1 METHANE                             CO_YIELD=0
    benign  ours only         REAC#1 METHANE                             EPUMO2=13100
    benign  ours only         REAC#1 METHANE                             ID=METHANE
    benign  ours only         REAC#1 METHANE                             RADIATIVE_FRACTION=0.35
    benign  ours only         REAC#1 METHANE                             SOOT_YIELD=0
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  ours only         SURF WALL                                  GEOMETRY=CARTESIAN
    benign  ours only         MATL WOOD                                  EMISSIVITY=0.9
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  only in ours      MISC                                       
    benign  only in ours      RADI                                       
