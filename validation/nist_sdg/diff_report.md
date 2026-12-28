# NIST_Deposition_Gauge: FireTwins-generated vs firemodels/fds Validation input files

## NIST_SDG-10p0-100-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=40 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.30711e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=111.2 ours=117
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=14 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=2.15833e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.76698
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-10p0-100-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=39.7 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.43627e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=111.5 ours=118
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=14 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=2.28333e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.76483
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-10p0-100-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=38.9 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.26191e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=112.9 ours=119
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=14 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=2.125e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.76209
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-10p0-200-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=61.5 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.23443e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=210.2 ours=211
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=19.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=1.95833e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.88906
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-10p0-200-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=63 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.33279e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=207.7 ours=208
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=19.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=2.03333e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.89811
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-10p0-200-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=63.4 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=2.15974e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=207.8 ours=209
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=19.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=1.88333e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-1.90057
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-0.000166667
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-100-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=44.7 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=6.10827e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=112.4 ours=114
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.2 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.63333e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.439421
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-100-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=43.7 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=6.23663e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=111.3 ours=114
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.2 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.76667e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.448909
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-100-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=43.6 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.78374e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=113.8 ours=116
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.2 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.35e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.448744
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-100-p39d.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=44.8 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.80596e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=114 ours=116
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.2 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.35e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.450433
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-200-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=70.2 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.88005e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=207.8 ours=207
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=20.7 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.01667e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.481012
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-200-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=69.9 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.99488e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=210.6 ours=210
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=20.7 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.125e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.480654
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-200-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=68.4 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=6.23647e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=209.9 ours=209
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=20.7 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.35e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.482704
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-2p5-200-p39d.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=71.9 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.79627e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=207.5 ours=207
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=20.7 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=4.925e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.487996
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-4.16667e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-100-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=42.8 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.88495e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=114.6 ours=116
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.45833e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.894272
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-100-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=42.2 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.62317e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=113.7 ours=115
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.225e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.892372
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-100-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=43.4 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.56871e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=110.3 ours=112
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.15833e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.896339
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-100-p39d.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=42.7 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=6.14672e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=112.5 ours=114
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=18.3 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.7e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.893421
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-200-p39a.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=66.3 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.76446e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=210.4 ours=208
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=22.5 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=4.975e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.962058
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-200-p39b.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=67.1 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.66239e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=208.4 ours=206
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=22.5 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=4.875e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.963303
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-200-p39c.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=64.9 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.83774e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=209.3 ours=207
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=22.5 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=5.05833e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.95815
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN

## NIST_SDG-5p0-200-p39d.fds  -  335 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=30 ours=60
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=30
    REAL    differs           MESH#1                                     ID: ref=INLET ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,5,10 ours=10,40,205
    REAL    differs           MESH#1                                     XB: ref=-0.117,-0.079,-0.005,0,-0.005,0.005 ours=0,0.01,0,0.08,0,0.41
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MESH#5                                     
    REAL    only in reference MESH#6                                     
    REAL    differs           MISC                                       GVEC: ref=9.80665,0,0 ours=0,0,-9.81
    REAL    reference only    MISC                                       SIMULATION_MODE=DNS
    REAL    differs           MISC                                       TMPA: ref=65.3 ours=20
    REAL    reference only    RADI                                       RADIATION=False
    REAL    only in reference SPEC LJ AIR                                
    REAL    ours only         SPEC SOOT                                  GRAVITATIONAL_DEPOSITION=False
    REAL    reference only    SPEC SOOT                                  MASS_FRACTION_0=5.33768e-05
    REAL    differs           SPEC SOOT                                  MEAN_DIAMETER: ref=3.9e-07 ours=1e-07
    REAL    ours only         SPEC SOOT                                  THERMOPHORETIC_DEPOSITION=True
    REAL    ours only         SPEC SOOT                                  TURBULENT_DEPOSITION=False
    REAL    only in reference SURF ADIABATIC                             
    REAL    only in reference SURF SENSOR                                
    REAL    differs           SURF HOT                                   TMP_FRONT: ref=209.8 ours=207
    REAL    differs           SURF COLD                                  TMP_FRONT: ref=20.5 ours=20
    REAL    differs           SURF INLET                                 COLOR: ref=YELLOW ours=BLUE
    REAL    ours only         SURF INLET                                 MASS_FRACTION=4.625e-05
    REAL    ours only         SURF INLET                                 SPEC_ID=SOOT
    REAL    ours only         SURF INLET                                 TMP_GAS_FRONT=20
    REAL    reference only    SURF INLET                                 VEL=-0.958643
    REAL    ours only         SURF INLET                                 VOLUME_FLOW=-8.33333e-05
    REAL    only in reference OBST ADIABATIC XB -0.054,-0.048,-0.04,0.04,-0.002,0.002 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,0.002,0.003 
    REAL    only in reference OBST ADIABATIC XB -0.053,-0.049,-0.04,0.04,-0.003,-0.002 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB -0.036,-0.031,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB -0.031,-0.026,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB -0.026,-0.021,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB -0.021,-0.017,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB -0.017,-0.012,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB -0.012,-0.007,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB -0.007,-0.002,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB -0.002,0.0001,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB -0.038,-0.036,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,0.005,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,0.006,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,0.007,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,0.008,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,0.009,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,0.01,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,0.011,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,0.012,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,0.013,0.013 
    REAL    only in reference OBST ADIABATIC XB 0.40599,0.408,-0.04,0.04,-0.013,-0.005 
    REAL    only in reference OBST ADIABATIC XB 0.408,0.413,-0.04,0.04,-0.013,-0.006 
    REAL    only in reference OBST ADIABATIC XB 0.413,0.418,-0.04,0.04,-0.013,-0.007 
    REAL    only in reference OBST ADIABATIC XB 0.418,0.423,-0.04,0.04,-0.013,-0.008 
    REAL    only in reference OBST ADIABATIC XB 0.423,0.427,-0.04,0.04,-0.013,-0.009 
    REAL    only in reference OBST ADIABATIC XB 0.427,0.432,-0.04,0.04,-0.013,-0.01 
    REAL    only in reference OBST ADIABATIC XB 0.432,0.437,-0.04,0.04,-0.013,-0.011 
    REAL    only in reference OBST ADIABATIC XB 0.437,0.442,-0.04,0.04,-0.013,-0.012 
    REAL    only in reference OBST ADIABATIC XB 0.442,0.444,-0.04,0.04,-0.013,-0.013 
    REAL    only in reference VENT SENSOR XB 0.024,0.068,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.025,0.067,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.026,0.066,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.027,0.065,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.028,0.064,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.029,0.063,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.03,0.062,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.031,0.061,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.032,0.06,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.034,0.058,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.035,0.057,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.126,0.17,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.127,0.169,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.128,0.168,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.129,0.167,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.13,0.166,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.131,0.165,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.132,0.164,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.133,0.163,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.134,0.162,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.136,0.16,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.137,0.159,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.227,0.271,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.228,0.27,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.229,0.269,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.23,0.268,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.231,0.267,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.232,0.266,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.233,0.265,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.234,0.264,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.235,0.263,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.237,0.261,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.238,0.26,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.329,0.373,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.33,0.372,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.331,0.371,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.332,0.37,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.333,0.369,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.334,0.368,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.335,0.367,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.336,0.366,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.337,0.365,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.339,0.363,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT SENSOR XB 0.34,0.362,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.406,-0.04,-0.022,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.024,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.025,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.026,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.027,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.028,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.029,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.03,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.031,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.032,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.034,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0,0.035,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.068,0.126,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.067,0.127,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.066,0.128,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.065,0.129,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.064,0.13,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.063,0.131,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.062,0.132,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.061,0.133,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.06,0.134,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.058,0.136,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.057,0.137,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.17,0.227,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.169,0.228,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.168,0.229,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.167,0.23,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.166,0.231,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.165,0.232,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.164,0.233,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.163,0.234,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.162,0.235,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.16,0.237,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.159,0.238,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.271,0.329,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.27,0.33,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.269,0.331,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.268,0.332,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.267,0.333,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.266,0.334,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.265,0.335,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.264,0.336,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.263,0.337,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.261,0.339,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.26,0.34,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.373,0.406,-0.011,0,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.372,0.406,-0.012,-0.011,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.371,0.406,-0.014,-0.012,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.37,0.406,-0.015,-0.014,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.369,0.406,-0.016,-0.015,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.368,0.406,-0.017,-0.016,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.367,0.406,-0.018,-0.017,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.366,0.406,-0.019,-0.018,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.365,0.406,-0.02,-0.019,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.363,0.406,-0.021,-0.02,-0.005,-0.005 
    REAL    only in reference VENT COLD XB 0.362,0.406,-0.022,-0.021,-0.005,-0.005 
    REAL    only in reference VENT HOT XB 0,0.406,-0.04,0.04,0.005,0.005 
    REAL    only in reference VENT INLET XB -0.117,-0.117,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT OPEN XB 0.523,0.523,-0.005,0.005,-0.005,0.005 
    REAL    only in reference VENT MIRROR                                
    REAL    only in reference DEVC TIME1                                 
    REAL    only in reference DEVC TIME2                                 
    REAL    only in reference DEVC SENSOR 1 TOTAL                        
    REAL    only in reference DEVC SENSOR 2 TOTAL                        
    REAL    only in reference DEVC SENSOR 3 TOTAL                        
    REAL    only in reference DEVC SENSOR 4 TOTAL                        
    REAL    only in reference DEVC V SENSOR 1                            
    REAL    only in reference DEVC V SENSOR 2                            
    REAL    only in reference DEVC V SENSOR 3                            
    REAL    only in reference DEVC V SENSOR 4                            
    REAL    only in reference DEVC SENSOR 1                              
    REAL    only in reference DEVC SENSOR 2                              
    REAL    only in reference DEVC SENSOR 3                              
    REAL    only in reference DEVC SENSOR 4                              
    REAL    only in reference DEVC SENSOR 1 CS                           
    REAL    only in reference DEVC SENSOR 2 CS                           
    REAL    only in reference DEVC SENSOR 3 CS                           
    REAL    only in reference DEVC SENSOR 4 CS                           
    REAL    only in reference DEVC INLET MF                              
    REAL    only in reference DEVC TEST INLET MF                         
    REAL    only in reference DEVC TEST MID MF                           
    REAL    only in reference DEVC TEST OUTLET MF                        
    REAL    only in reference DEVC OUTLET MF                             
    REAL    only in reference DEVC DEP-1-1                               
    REAL    only in reference DEVC DEP-1-2                               
    REAL    only in reference DEVC DEP-1-3                               
    REAL    only in reference DEVC DEP-1-4                               
    REAL    only in reference DEVC DEP-1-5                               
    REAL    only in reference DEVC DEP-1-6                               
    REAL    only in reference DEVC DEP-1-7                               
    REAL    only in reference DEVC DEP-1-8                               
    REAL    only in reference DEVC DEP-1-9                               
    REAL    only in reference DEVC DEP-1-10                              
    REAL    only in reference DEVC DEP-1-11                              
    REAL    only in reference DEVC DEP-2-1                               
    REAL    only in reference DEVC DEP-2-2                               
    REAL    only in reference DEVC DEP-2-3                               
    REAL    only in reference DEVC DEP-2-4                               
    REAL    only in reference DEVC DEP-2-5                               
    REAL    only in reference DEVC DEP-2-6                               
    REAL    only in reference DEVC DEP-2-7                               
    REAL    only in reference DEVC DEP-2-8                               
    REAL    only in reference DEVC DEP-2-9                               
    REAL    only in reference DEVC DEP-2-10                              
    REAL    only in reference DEVC DEP-2-11                              
    REAL    only in reference DEVC DEP-3-1                               
    REAL    only in reference DEVC DEP-3-2                               
    REAL    only in reference DEVC DEP-3-3                               
    REAL    only in reference DEVC DEP-3-4                               
    REAL    only in reference DEVC DEP-3-5                               
    REAL    only in reference DEVC DEP-3-6                               
    REAL    only in reference DEVC DEP-3-7                               
    REAL    only in reference DEVC DEP-3-8                               
    REAL    only in reference DEVC DEP-3-9                               
    REAL    only in reference DEVC DEP-3-10                              
    REAL    only in reference DEVC DEP-3-11                              
    REAL    only in reference DEVC DEP-4-1                               
    REAL    only in reference DEVC DEP-4-2                               
    REAL    only in reference DEVC DEP-4-3                               
    REAL    only in reference DEVC DEP-4-4                               
    REAL    only in reference DEVC DEP-4-5                               
    REAL    only in reference DEVC DEP-4-6                               
    REAL    only in reference DEVC DEP-4-7                               
    REAL    only in reference DEVC DEP-4-8                               
    REAL    only in reference DEVC DEP-4-9                               
    REAL    only in reference DEVC DEP-4-10                              
    REAL    only in reference DEVC DEP-4-11                              
    REAL    only in reference DEVC VDEP-1-1                              
    REAL    only in reference DEVC VDEP-1-2                              
    REAL    only in reference DEVC VDEP-1-3                              
    REAL    only in reference DEVC VDEP-1-4                              
    REAL    only in reference DEVC VDEP-1-5                              
    REAL    only in reference DEVC VDEP-1-6                              
    REAL    only in reference DEVC VDEP-1-7                              
    REAL    only in reference DEVC VDEP-1-8                              
    REAL    only in reference DEVC VDEP-1-9                              
    REAL    only in reference DEVC VDEP-1-10                             
    REAL    only in reference DEVC VDEP-1-11                             
    REAL    only in reference DEVC VDEP-2-1                              
    REAL    only in reference DEVC VDEP-2-2                              
    REAL    only in reference DEVC VDEP-2-3                              
    REAL    only in reference DEVC VDEP-2-4                              
    REAL    only in reference DEVC VDEP-2-5                              
    REAL    only in reference DEVC VDEP-2-6                              
    REAL    only in reference DEVC VDEP-2-7                              
    REAL    only in reference DEVC VDEP-2-8                              
    REAL    only in reference DEVC VDEP-2-9                              
    REAL    only in reference DEVC VDEP-2-10                             
    REAL    only in reference DEVC VDEP-2-11                             
    REAL    only in reference DEVC VDEP-3-1                              
    REAL    only in reference DEVC VDEP-3-2                              
    REAL    only in reference DEVC VDEP-3-3                              
    REAL    only in reference DEVC VDEP-3-4                              
    REAL    only in reference DEVC VDEP-3-5                              
    REAL    only in reference DEVC VDEP-3-6                              
    REAL    only in reference DEVC VDEP-3-7                              
    REAL    only in reference DEVC VDEP-3-8                              
    REAL    only in reference DEVC VDEP-3-9                              
    REAL    only in reference DEVC VDEP-3-10                             
    REAL    only in reference DEVC VDEP-3-11                             
    REAL    only in reference DEVC VDEP-4-1                              
    REAL    only in reference DEVC VDEP-4-2                              
    REAL    only in reference DEVC VDEP-4-3                              
    REAL    only in reference DEVC VDEP-4-4                              
    REAL    only in reference DEVC VDEP-4-5                              
    REAL    only in reference DEVC VDEP-4-6                              
    REAL    only in reference DEVC VDEP-4-7                              
    REAL    only in reference DEVC VDEP-4-8                              
    REAL    only in reference DEVC VDEP-4-9                              
    REAL    only in reference DEVC VDEP-4-10                             
    REAL    only in reference DEVC VDEP-4-11                             
    REAL    only in reference CTRL SENSOR 1 SUM                          
    REAL    only in reference CTRL SENSOR 2 SUM                          
    REAL    only in reference CTRL SENSOR 3 SUM                          
    REAL    only in reference CTRL SENSOR 4 SUM                          
    REAL    only in reference CTRL SENSOR 1 C                            
    REAL    only in reference CTRL SENSOR 2 C                            
    REAL    only in reference CTRL SENSOR 3 C                            
    REAL    only in reference CTRL SENSOR 4 C                            
    REAL    only in reference CTRL VSENSOR 1 SUM                         
    REAL    only in reference CTRL VSENSOR 2 SUM                         
    REAL    only in reference CTRL VSENSOR 3 SUM                         
    REAL    only in reference CTRL VSENSOR 4 SUM                         
    REAL    only in reference CTRL VSENSOR 1 AVG                         
    REAL    only in reference CTRL VSENSOR 2 AVG                         
    REAL    only in reference CTRL VSENSOR 3 AVG                         
    REAL    only in reference CTRL VSENSOR 4 AVG                         
    REAL    only in reference CTRL SENSOR 1 NUMER                        
    REAL    only in reference CTRL SENSOR 2 NUMER                        
    REAL    only in reference CTRL SENSOR 3 NUMER                        
    REAL    only in reference CTRL SENSOR 4 NUMER                        
    REAL    only in reference CTRL DENOM1                                
    REAL    only in reference CTRL DENOM                                 
    REAL    only in reference CTRL SENSOR 1 RATE                         
    REAL    only in reference CTRL SENSOR 2 RATE                         
    REAL    only in reference CTRL SENSOR 3 RATE                         
    REAL    only in reference CTRL SENSOR 4 RATE                         
    REAL    only in reference CTRL SENSOR 1 TOTAL                        
    REAL    only in reference CTRL SENSOR 2 TOTAL                        
    REAL    only in reference CTRL SENSOR 3 TOTAL                        
    REAL    only in reference CTRL SENSOR 4 TOTAL                        
    REAL    only in reference BNDF#1                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBY=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBZ=0 QUANTITY=MASS FRACTION SPEC_ID=SOOT 
    REAL    only in reference SLCF PBZ=0 QUANTITY=VELOCITY VECTOR=True   
    REAL    only in ours      VENT INLET MB ZMIN                         
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      VENT HOT MB XMIN                           
    REAL    only in ours      VENT COLD MB XMAX                          
    REAL    only in ours      DEVC FOIL_1                                
    REAL    only in ours      DEVC FOIL_2                                
    REAL    only in ours      DEVC FOIL_3                                
    REAL    only in ours      DEVC FOIL_4                                
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       NUMBER_RADIATION_ANGLES=104
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         SURF HOT                                   BACKING=VOID
    benign  ours only         SURF HOT                                   COLOR=RED
    benign  ours only         SURF HOT                                   GEOMETRY=CARTESIAN
    benign  reference only    SURF HOT                                   RGB=255,102,102
    benign  ours only         SURF COLD                                  BACKING=VOID
    benign  ours only         SURF COLD                                  COLOR=BLUE
    benign  ours only         SURF COLD                                  GEOMETRY=CARTESIAN
    benign  reference only    SURF COLD                                  RGB=102,102,255
    benign  ours only         SURF INLET                                 BACKING=VOID
    benign  ours only         SURF INLET                                 GEOMETRY=CARTESIAN
