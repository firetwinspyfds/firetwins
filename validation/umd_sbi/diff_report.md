# UMD_SBI: FireTwins-generated vs firemodels/fds Validation input files

## UMD_SBI_1_cm.fds  -  431 real, 11 benign

    REAL    differs           TIME                                       T_END: ref=200 ours=900
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=80
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    only in reference PROP HFG                                   
    REAL    reference only    RADI                                       ANGLE_INCREMENT=8
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=5
    REAL    differs           MESH#1                                     ID: ref=SBI ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=38,18,56 ours=120,120,200
    REAL    reference only    MESH#1                                     MULT_ID=M1
    REAL    differs           MESH#1                                     XB: ref=-0.04,0.34,-0.04,0.14,-0.18,0.38 ours=0,1.2,0,1.2,0,2
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT M1                                    
    REAL    only in reference MESH#5                                     
    REAL    only in reference MULT M2                                    
    REAL    only in reference MESH#6                                     
    REAL    only in reference MULT M3                                    
    REAL    only in reference MESH#7                                     
    REAL    only in reference MULT M4                                    
    REAL    only in reference MESH#8                                     
    REAL    only in reference MULT M5                                    
    REAL    only in reference MESH#9                                     
    REAL    only in reference MULT M6                                    
    REAL    only in reference SPEC MMA                                   
    REAL    only in reference REAC#1 MMA                                 
    REAL    only in reference REAC#2 PROPANE                             
    REAL    only in reference MATL CURTAIN                               
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         MATL MARINITE                              CONDUCTIVITY=0.12
    REAL    reference only    MATL MARINITE                              CONDUCTIVITY_RAMP=MK RAMP
    REAL    ours only         MATL MARINITE                              SPECIFIC_HEAT=1.2
    REAL    reference only    MATL MARINITE                              SPECIFIC_HEAT_RAMP=MC RAMP
    REAL    only in reference MATL PMMA1                                 
    REAL    only in reference MATL PMMA2                                 
    REAL    only in reference MATL PMMA3                                 
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF CURTAIN                               
    REAL    only in reference SURF HOOD                                  
    REAL    only in reference SURF MARINITE                              
    REAL    only in reference SURF PMMA FRONT                            
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF PMMA BACK                             
    REAL    only in reference SURF U-CHANNEL                             
    REAL    ours only         SURF BURNER                                HRRPUA=960
    REAL    reference only    SURF BURNER                                MATL_ID(1,1)=STEEL
    REAL    reference only    SURF BURNER                                THICKNESS=0.003
    REAL    only in reference SURF U-CHANNEL-FLOOR                       
    REAL    only in reference SURF U-CHANNEL-PMMA                        
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST MARINITE XB -0.02,-0.01,0.5,0.6,-0.04,1.42 
    REAL    only in reference OBST MARINITE XB 0.5,0.6,-0.02,-0.01,-0.04,1.42 
    REAL    only in reference OBST U-CHANNEL XB 0.5,0.7,0,0.003,-0.04,-0.02 
    REAL    only in reference OBST U-CHANNEL XB 0,0.003,0.5,0.7,-0.04,-0.02 
    REAL    only in reference OBST FIRE XB 0.04,0.05,0.28,0.29,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.06,0.27,0.28,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.07,0.26,0.27,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.08,0.25,0.26,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.09,0.24,0.25,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.1,0.23,0.24,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.11,0.22,0.23,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.12,0.21,0.22,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.13,0.2,0.21,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.14,0.19,0.2,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.15,0.18,0.19,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.16,0.17,0.18,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.17,0.16,0.17,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.18,0.15,0.16,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.19,0.14,0.15,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.2,0.13,0.14,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.21,0.12,0.13,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.22,0.11,0.12,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.23,0.1,0.11,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.24,0.09,0.1,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.25,0.08,0.09,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.26,0.07,0.08,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.27,0.06,0.07,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.28,0.05,0.06,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.29,0.04,0.05,-0.08,0   
    REAL    only in reference OBST PMMA FRONT XB -0.01,0,0,0.5,-0.02,1.42 
    REAL    only in reference OBST PMMA FRONT XB -0.01,0.5,-0.01,0,-0.02,1.42 
    REAL    only in reference OBST PMMA BACK XB -0.02,-0.01,-0.01,0.5,-0.04,1.42 
    REAL    only in reference OBST PMMA BACK XB -0.02,0.5,-0.02,-0.01,-0.04,1.42 
    REAL    only in reference OBST U-CHANNEL-FLOOR XB 0.04,0.7,0.04,0.7,-0.04,-0.03 
    REAL    only in reference OBST U-CHANNEL XB 0.04,0.7,0.04,0.04,-0.03,-0.02 
    REAL    only in reference OBST U-CHANNEL XB 0.04,0.04,0.04,0.7,-0.03,-0.02 
    REAL    only in reference OBST U-CHANNEL-PMMA XB -0.01,0,0,0.5,-0.04,-0.02 
    REAL    only in reference OBST U-CHANNEL-PMMA XB -0.01,0.5,-0.01,0,-0.04,-0.02 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.04,0.04,0.6,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.6,-0.04,0,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.7,0,0.04,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0,0.04,0.6,0.66,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0,0.7,0.66,0.7,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0.66,0.7,0.04,0.66,-0.08,-0.04 
    REAL    only in reference OBST HOOD XB -0.62,-0.6,-0.8,1.16,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.62,1.38,-0.82,-0.8,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.62,1.38,1.16,1.18,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.6,-0.58,-0.78,1.14,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.6,1.36,-0.8,-0.78,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.6,1.36,1.14,1.16,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.58,-0.54,-0.74,1.1,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.58,1.34,-0.78,-0.74,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.58,1.34,1.1,1.14,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.54,-0.52,-0.72,1.08,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.54,1.32,-0.74,-0.72,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.54,1.32,1.08,1.1,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.52,-0.5,-0.7,1.06,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.52,1.28,-0.72,-0.7,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.52,1.28,1.06,1.08,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.5,-0.46,-0.66,1.02,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.5,1.26,-0.7,-0.66,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.5,1.26,1.02,1.06,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.46,-0.44,-0.64,1,2.14,2.62 
    REAL    only in reference OBST HOOD XB -0.46,1.22,-0.66,-0.64,2.14,2.62 
    REAL    only in reference OBST HOOD XB -0.46,1.22,1,1.02,2.14,2.62   
    REAL    only in reference OBST HOOD XB -0.44,-0.4,-0.6,0.96,2.16,2.62 
    REAL    only in reference OBST HOOD XB -0.44,1.2,-0.64,-0.6,2.16,2.62 
    REAL    only in reference OBST HOOD XB -0.44,1.2,0.96,1,2.16,2.62    
    REAL    only in reference OBST HOOD XB -0.4,-0.38,-0.58,0.94,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.4,1.18,-0.6,-0.58,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.4,1.18,0.94,0.96,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.38,-0.36,-0.56,0.92,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.38,1.14,-0.58,-0.56,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.38,1.14,0.92,0.94,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.36,-0.32,-0.52,0.88,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.36,1.12,-0.56,-0.52,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.36,1.12,0.88,0.92,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.32,-0.3,-0.5,0.86,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.32,1.08,-0.52,-0.5,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.32,1.08,0.86,0.88,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.3,-0.26,-0.46,0.82,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.3,1.06,-0.5,-0.46,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.3,1.06,0.82,0.86,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.26,-0.24,-0.44,0.8,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.26,1.04,-0.46,-0.44,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.26,1.04,0.8,0.82,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.24,-0.22,-0.42,0.78,2.3,2.62 
    REAL    only in reference OBST HOOD XB -0.24,1,-0.44,-0.42,2.3,2.62  
    REAL    only in reference OBST HOOD XB -0.24,1,0.78,0.8,2.3,2.62     
    REAL    only in reference OBST HOOD XB -0.22,-0.18,-0.38,0.74,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.22,0.98,-0.42,-0.38,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.22,0.98,0.74,0.78,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.18,-0.16,-0.36,0.72,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.18,0.94,-0.38,-0.36,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.18,0.94,0.72,0.74,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.16,-0.12,-0.32,0.68,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.16,0.92,-0.36,-0.32,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.16,0.92,0.68,0.72,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.12,-0.1,-0.3,0.66,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.12,0.9,-0.32,-0.3,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.12,0.9,0.66,0.68,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.1,-0.08,-0.28,0.64,2.4,2.62 
    REAL    only in reference OBST HOOD XB -0.1,0.86,-0.3,-0.28,2.4,2.62 
    REAL    only in reference OBST HOOD XB -0.1,0.86,0.64,0.66,2.4,2.62  
    REAL    only in reference OBST HOOD XB -0.08,-0.04,-0.24,0.6,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.08,0.84,-0.28,-0.24,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.08,0.84,0.6,0.64,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.04,-0.02,-0.22,0.58,2.44,2.62 
    REAL    only in reference OBST HOOD XB -0.04,0.8,-0.24,-0.22,2.44,2.62 
    REAL    only in reference OBST HOOD XB -0.04,0.8,0.58,0.6,2.44,2.62  
    REAL    only in reference OBST HOOD XB -0.02,0.02,-0.18,0.54,2.46,2.62 
    REAL    only in reference OBST HOOD XB -0.02,0.78,-0.22,-0.18,2.46,2.62 
    REAL    only in reference OBST HOOD XB -0.02,0.78,0.54,0.58,2.46,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.04,-0.16,0.52,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.76,-0.18,-0.16,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.76,0.52,0.54,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.04,0.06,-0.14,0.5,2.5,2.62  
    REAL    only in reference OBST HOOD XB 0.04,0.72,-0.16,-0.14,2.5,2.62 
    REAL    only in reference OBST HOOD XB 0.04,0.72,0.5,0.52,2.5,2.62   
    REAL    only in reference OBST HOOD XB 0.06,0.1,-0.1,0.46,2.52,2.62  
    REAL    only in reference OBST HOOD XB 0.06,0.7,-0.14,-0.1,2.52,2.62 
    REAL    only in reference OBST HOOD XB 0.06,0.7,0.46,0.5,2.52,2.62   
    REAL    only in reference OBST HOOD XB 0.1,0.12,-0.08,0.44,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.1,0.66,-0.1,-0.08,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.1,0.66,0.44,0.46,2.54,2.62  
    REAL    only in reference OBST HOOD XB 0.12,0.16,-0.04,0.4,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.12,0.64,-0.08,-0.04,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.12,0.64,0.4,0.44,2.56,2.62  
    REAL    only in reference OBST HOOD XB 0.16,0.18,-0.02,0.38,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.16,0.62,-0.04,-0.02,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.16,0.62,0.38,0.4,2.58,2.62  
    REAL    only in reference OBST HOOD XB 0.18,0.2,0,0.36,2.6,2.62      
    REAL    only in reference OBST HOOD XB 0.18,0.58,-0.02,0,2.6,2.62    
    REAL    only in reference OBST HOOD XB 0.18,0.58,0.36,0.38,2.6,2.62  
    REAL    only in reference OBST HOOD XB 0.56,0.58,0,0.36,2.6,2.62     
    REAL    only in reference OBST HOOD XB 0.58,0.62,-0.02,0.38,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.62,0.64,-0.04,0.4,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.64,0.66,-0.08,0.44,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.66,0.7,-0.1,0.46,2.52,2.62  
    REAL    only in reference OBST HOOD XB 0.7,0.72,-0.14,0.5,2.5,2.62   
    REAL    only in reference OBST HOOD XB 0.72,0.76,-0.16,0.52,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.76,0.78,-0.18,0.54,2.46,2.62 
    REAL    only in reference OBST HOOD XB 0.78,0.8,-0.22,0.58,2.44,2.62 
    REAL    only in reference OBST HOOD XB 0.8,0.84,-0.24,0.6,2.42,2.62  
    REAL    only in reference OBST HOOD XB 0.84,0.86,-0.28,0.64,2.4,2.62 
    REAL    only in reference OBST HOOD XB 0.86,0.9,-0.3,0.66,2.38,2.62  
    REAL    only in reference OBST HOOD XB 0.9,0.92,-0.32,0.68,2.36,2.62 
    REAL    only in reference OBST HOOD XB 0.92,0.94,-0.36,0.72,2.34,2.62 
    REAL    only in reference OBST HOOD XB 0.94,0.98,-0.38,0.74,2.32,2.62 
    REAL    only in reference OBST HOOD XB 0.98,1,-0.42,0.78,2.3,2.62    
    REAL    only in reference OBST HOOD XB 1,1.04,-0.44,0.8,2.28,2.62    
    REAL    only in reference OBST HOOD XB 1.04,1.06,-0.46,0.82,2.26,2.62 
    REAL    only in reference OBST HOOD XB 1.06,1.08,-0.5,0.86,2.24,2.62 
    REAL    only in reference OBST HOOD XB 1.08,1.12,-0.52,0.88,2.22,2.62 
    REAL    only in reference OBST HOOD XB 1.12,1.14,-0.56,0.92,2.2,2.62 
    REAL    only in reference OBST HOOD XB 1.14,1.18,-0.58,0.94,2.18,2.62 
    REAL    only in reference OBST HOOD XB 1.18,1.2,-0.6,0.96,2.16,2.62  
    REAL    only in reference OBST HOOD XB 1.2,1.22,-0.64,1,2.14,2.62    
    REAL    only in reference OBST HOOD XB 1.22,1.26,-0.66,1.02,2.12,2.62 
    REAL    only in reference OBST HOOD XB 1.26,1.28,-0.7,1.06,2.1,2.62  
    REAL    only in reference OBST HOOD XB 1.28,1.32,-0.72,1.08,2.08,2.62 
    REAL    only in reference OBST HOOD XB 1.32,1.34,-0.74,1.1,2.06,2.62 
    REAL    only in reference OBST HOOD XB 1.34,1.36,-0.78,1.14,2.04,2.62 
    REAL    only in reference OBST HOOD XB 1.36,1.38,-0.8,1.16,2.02,2.62 
    REAL    only in reference OBST HOOD XB 0.2,0.22,0.02,0.34,2.62,2.62  
    REAL    only in reference OBST HOOD XB 0.2,0.56,0,0.02,2.62,2.62     
    REAL    only in reference OBST HOOD XB 0.2,0.56,0.34,0.36,2.62,2.62  
    REAL    only in reference OBST HOOD XB 0.54,0.56,0.02,0.34,2.62,2.62 
    REAL    only in reference HOLE  XB -0.622,0.12,0.1,0.26,2.14,2.48    
    REAL    only in reference HOLE  XB -0.622,0.12,0.08,0.1,2.16,2.46    
    REAL    only in reference HOLE  XB -0.622,0.12,0.26,0.28,2.16,2.46   
    REAL    only in reference HOLE  XB -0.622,0.12,0.06,0.08,2.18,2.44   
    REAL    only in reference HOLE  XB -0.622,0.12,0.28,0.3,2.18,2.44    
    REAL    only in reference HOLE  XB -0.622,0.12,0.04,0.06,2.2,2.42    
    REAL    only in reference HOLE  XB -0.622,0.12,0.3,0.32,2.2,2.42     
    REAL    only in reference HOLE  XB -0.622,0.12,0.02,0.04,2.22,2.4    
    REAL    only in reference HOLE  XB -0.622,0.12,0.32,0.34,2.22,2.4    
    REAL    only in reference HOLE  XB -0.622,0.12,0,0.02,2.28,2.34      
    REAL    only in reference HOLE  XB -0.622,0.12,0.34,0.36,2.28,2.34   
    REAL    only in reference VENT HOOD MB ZMAX                          
    REAL    only in reference VENT CURTAIN XB -0.62,-0.62,-0.82,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB 1.38,1.38,-0.82,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB -0.62,1.38,1.18,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB -0.62,1.38,-0.82,-0.82,0.42,2.02 
    REAL    only in reference VENT OPEN XB -0.62,-0.62,-0.82,1.18,-0.18,0.42 
    REAL    only in reference VENT OPEN XB 1.38,1.38,-0.82,1.18,-0.18,0.42 
    REAL    only in reference VENT OPEN XB -0.62,1.38,-0.82,-0.82,-0.18,0.42 
    REAL    only in reference VENT OPEN XB -0.62,1.38,1.18,1.18,-0.18,0.42 
    REAL    only in reference VENT FLOOR MB ZMIN                         
    REAL    only in reference VENT HVAC XB -0.62,-0.62,0,0.36,2.14,2.48  
    REAL    only in reference DEVC DC HRR                                
    REAL    only in reference DEVC NIST HRR                              
    REAL    only in reference DEVC FDS HRR                               
    REAL    only in reference DEVC HFG_Y10                               
    REAL    only in reference DEVC HFG_Y35                               
    REAL    only in reference DEVC HFG_Y60                               
    REAL    only in reference DEVC HFG_Y85                               
    REAL    only in reference DEVC HFG_Y110                              
    REAL    only in reference DEVC HFG_Y135                              
    REAL    only in reference DEVC HFG_X5_Y10                            
    REAL    only in reference DEVC HFG_X10_Y10                           
    REAL    only in reference DEVC HFG_X15_Y10                           
    REAL    only in reference DEVC HFG_X22_Y10                           
    REAL    only in reference DEVC HFG_X5_Y30                            
    REAL    only in reference DEVC HFG_X10_Y30                           
    REAL    only in reference DEVC HFG_X15_Y30                           
    REAL    only in reference DEVC HFG_X22_Y30                           
    REAL    only in reference DEVC HFG_X5_Y50                            
    REAL    only in reference DEVC HFG_X10_Y50                           
    REAL    only in reference DEVC HFG_X15_Y50                           
    REAL    only in reference DEVC HFG_X22_Y50                           
    REAL    only in reference DEVC HFG_X5_Y70                            
    REAL    only in reference DEVC HFG_X10_Y70                           
    REAL    only in reference DEVC HFG_X15_Y70                           
    REAL    only in reference DEVC HFG_X22_Y70                           
    REAL    only in reference DEVC HFG_X5_Y90                            
    REAL    only in reference DEVC HFG_X10_Y90                           
    REAL    only in reference DEVC HFG_X15_Y90                           
    REAL    only in reference DEVC HFG_X22_Y90                           
    REAL    only in reference DEVC HFG_X5_Y110                           
    REAL    only in reference DEVC HFG_X10_Y110                          
    REAL    only in reference DEVC HFG_X15_Y110                          
    REAL    only in reference DEVC HFG_X22_Y110                          
    REAL    only in reference DEVC HFG_X5_Y130                           
    REAL    only in reference DEVC HFG_X10_Y130                          
    REAL    only in reference DEVC HFG_X15_Y130                          
    REAL    only in reference DEVC HFG_X22_Y130                          
    REAL    only in reference HVAC EXHAUST                               
    REAL    only in reference HVAC OUT                                   
    REAL    only in reference HVAC EXHAUST D                             
    REAL    only in reference DEVC O2AMB                                 
    REAL    only in reference DEVC CO2AMB                                
    REAL    only in reference DEVC N2WAMB                                
    REAL    only in reference DEVC O2WAMB                                
    REAL    only in reference DEVC CO2WAMB                               
    REAL    only in reference DEVC H2OAMB                                
    REAL    only in reference DEVC O2                                    
    REAL    only in reference DEVC CO                                    
    REAL    only in reference DEVC CO2                                   
    REAL    only in reference DEVC SOOT                                  
    REAL    only in reference DEVC H2O                                   
    REAL    only in reference DEVC True                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC CO_MF                                 
    REAL    only in reference CTRL SCOCO2                                
    REAL    only in reference CTRL O2_SCOCO2                             
    REAL    only in reference CTRL OMCO2                                 
    REAL    only in reference CTRL O2OMCO2                               
    REAL    only in reference CTRL ODFNUM                                
    REAL    only in reference CTRL SALL                                  
    REAL    only in reference CTRL ODFDEN                                
    REAL    only in reference CTRL ODF1                                  
    REAL    only in reference CTRL ODF                                   
    REAL    only in reference CTRL N2D                                   
    REAL    only in reference CTRL O2D                                   
    REAL    only in reference CTRL CO2D                                  
    REAL    only in reference CTRL H2OD                                  
    REAL    only in reference CTRL MW                                    
    REAL    only in reference CTRL MWRAT                                 
    REAL    only in reference CTRL DHO2TERM                              
    REAL    only in reference CTRL OMODF                                 
    REAL    only in reference CTRL OMODFO2                               
    REAL    only in reference CTRL COOO2                                 
    REAL    only in reference CTRL COTERM                                
    REAL    only in reference CTRL DHO2                                  
    REAL    only in reference CTRL OMH2O                                 
    REAL    only in reference CTRL ODFAM1                                
    REAL    only in reference CTRL ODFDEN2                               
    REAL    only in reference CTRL MFODFDEN                              
    REAL    only in reference CTRL HOODQ                                 
    REAL    only in reference CTRL OMCCOCO2                              
    REAL    only in reference CTRL O2ADJ                                 
    REAL    only in reference CTRL OMCO2AMB                              
    REAL    only in reference CTRL O2AMBADJ                              
    REAL    only in reference CTRL OMO2AMB                               
    REAL    only in reference CTRL 1MO2PO2                               
    REAL    only in reference CTRL O2OO2                                 
    REAL    only in reference CTRL O2TPAR                                
    REAL    only in reference CTRL O2TGAM                                
    REAL    only in reference CTRL RH2OO2                                
    REAL    only in reference CTRL O2TDE                                 
    REAL    only in reference CTRL O2T                                   
    REAL    only in reference CTRL RDENOM                                
    REAL    only in reference CTRL RH2O                                  
    REAL    only in reference CTRL RH2OO2AMB                             
    REAL    only in reference CTRL OPRH2OO2AMB                           
    REAL    only in reference CTRL O2AMBRAT                              
    REAL    only in reference CTRL O2SUB1                                
    REAL    only in reference CTRL O2SUB                                 
    REAL    only in reference CTRL HOODQD                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=HRRPUV 
    REAL    only in reference SLCF PBY=0.05 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference RAMP MC RAMP                               
    REAL    only in reference RAMP MK RAMP                               
    REAL    only in reference RAMP PMMA K                                
    REAL    only in reference RAMP PMMA C                                
    REAL    only in reference RAMP A RAMP                                
    REAL    only in reference RAMP F RAMP                                
    REAL    only in ours      MATL PMMA                                  
    REAL    only in ours      REAC#1 PROPANE                             
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      SURF STAND                                 
    REAL    only in ours      OBST STAND XB 0,0.6,0,0.6,0,0.15           
    REAL    only in ours      OBST INERT XB 0,0.5,0,0.0185,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0,0.0185,0,0.5,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0.0585,0.3085,0.0585,0.0685,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2985,0.0685,0.0785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2885,0.0785,0.0885,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2785,0.0885,0.0985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2685,0.0985,0.1085,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2585,0.1085,0.1185,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2485,0.1185,0.1285,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2385,0.1285,0.1385,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2285,0.1385,0.1485,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2185,0.1485,0.1585,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2085,0.1585,0.1685,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1985,0.1685,0.1785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1885,0.1785,0.1885,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1785,0.1885,0.1985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1685,0.1985,0.2085,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1585,0.2085,0.2185,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1485,0.2185,0.2285,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1385,0.2285,0.2385,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1285,0.2385,0.2485,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1185,0.2485,0.2585,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1085,0.2585,0.2685,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0985,0.2685,0.2785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0885,0.2785,0.2885,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0785,0.2885,0.2985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0685,0.2985,0.3085,0.15,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.3085,0.0585,0.0685,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2985,0.0685,0.0785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2885,0.0785,0.0885,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2785,0.0885,0.0985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2685,0.0985,0.1085,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2585,0.1085,0.1185,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2485,0.1185,0.1285,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2385,0.1285,0.1385,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2285,0.1385,0.1485,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2185,0.1485,0.1585,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2085,0.1585,0.1685,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1985,0.1685,0.1785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1885,0.1785,0.1885,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1785,0.1885,0.1985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1685,0.1985,0.2085,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1585,0.2085,0.2185,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1485,0.2185,0.2285,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1385,0.2285,0.2385,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1285,0.2385,0.2485,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1185,0.2485,0.2585,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1085,0.2585,0.2685,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0985,0.2685,0.2785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0885,0.2785,0.2885,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0785,0.2885,0.2985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0685,0.2985,0.3085,0.185,0.185 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      DEVC HRR_OFF                               
    REAL    only in ours      DEVC HF_Y010                               
    REAL    only in ours      DEVC HF_Y030                               
    REAL    only in ours      DEVC HF_Y050                               
    REAL    only in ours      DEVC HF_Y070                               
    REAL    only in ours      DEVC HF_Y090                               
    REAL    only in ours      DEVC HF_Y110                               
    REAL    only in ours      CTRL BURNER_ON                             
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         MATL MARINITE                              EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  reference only    SURF BURNER                                RGB=0,51,102

## UMD_SBI_2_cm.fds  -  378 real, 11 benign

    REAL    differs           TIME                                       T_END: ref=200 ours=900
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=80
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    only in reference PROP HFG                                   
    REAL    reference only    RADI                                       ANGLE_INCREMENT=8
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=5
    REAL    differs           MESH#1                                     ID: ref=HOOD ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=50,50,35 ours=60,60,100
    REAL    reference only    MESH#1                                     MULT_ID=M
    REAL    differs           MESH#1                                     XB: ref=-0.62,0.38,-0.82,0.18,-0.18,0.52 ours=0,1.2,0,1.2,0,2
    REAL    only in reference MULT M                                     
    REAL    only in reference SPEC MMA                                   
    REAL    only in reference REAC#1 MMA                                 
    REAL    only in reference REAC#2 PROPANE                             
    REAL    only in reference MATL CURTAIN                               
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         MATL MARINITE                              CONDUCTIVITY=0.12
    REAL    reference only    MATL MARINITE                              CONDUCTIVITY_RAMP=MK RAMP
    REAL    ours only         MATL MARINITE                              SPECIFIC_HEAT=1.2
    REAL    reference only    MATL MARINITE                              SPECIFIC_HEAT_RAMP=MC RAMP
    REAL    only in reference MATL PMMA1                                 
    REAL    only in reference MATL PMMA2                                 
    REAL    only in reference MATL PMMA3                                 
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF CURTAIN                               
    REAL    only in reference SURF HOOD                                  
    REAL    only in reference SURF MARINITE                              
    REAL    only in reference SURF PMMA FRONT                            
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF PMMA BACK                             
    REAL    only in reference SURF U-CHANNEL                             
    REAL    ours only         SURF BURNER                                HRRPUA=960
    REAL    reference only    SURF BURNER                                MATL_ID(1,1)=STEEL
    REAL    reference only    SURF BURNER                                THICKNESS=0.003
    REAL    only in reference SURF U-CHANNEL-PMMA                        
    REAL    only in reference SURF U-CHANNEL-FLOOR                       
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST MARINITE XB -0.02,0,0.5,0.6,-0.02,1.42 
    REAL    only in reference OBST MARINITE XB 0.5,0.6,-0.02,0,-0.02,1.42 
    REAL    only in reference OBST U-CHANNEL XB 0,0.003,0.6,0.7,-0.04,-0.02 
    REAL    only in reference OBST U-CHANNEL XB 0.6,0.7,0,0.003,-0.04,-0.02 
    REAL    only in reference OBST FIRE XB 0.04,0.06,0.28,0.3,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.08,0.26,0.28,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.1,0.24,0.26,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.12,0.22,0.24,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.14,0.2,0.22,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.16,0.18,0.2,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.18,0.16,0.18,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.2,0.14,0.16,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.22,0.12,0.14,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.24,0.1,0.12,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.26,0.08,0.1,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.28,0.06,0.08,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.3,0.04,0.06,-0.08,0    
    REAL    only in reference OBST PMMA BACK XB -0.02,0,0,0.5,-0.02,1.42 
    REAL    only in reference OBST PMMA BACK XB -0.02,0.5,-0.02,0,-0.02,1.42 
    REAL    only in reference OBST U-CHANNEL-FLOOR XB 0.04,0.7,0.04,0.7,-0.04,-0.02 
    REAL    only in reference OBST PMMA BACK XB -0.02,0,0,0.6,-0.04,-0.02 
    REAL    only in reference OBST PMMA BACK XB -0.02,0.6,-0.02,0,-0.04,-0.02 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.04,0.04,0.6,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.6,-0.04,0,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.7,0,0.04,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0,0.04,0.6,0.66,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0,0.7,0.66,0.7,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0.66,0.7,0.04,0.66,-0.08,-0.04 
    REAL    only in reference OBST HOOD XB -0.62,-0.6,-0.8,1.16,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.62,1.38,-0.82,-0.8,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.62,1.38,1.16,1.18,2.02,2.62 
    REAL    only in reference OBST HOOD XB -0.6,-0.58,-0.78,1.14,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.6,1.36,-0.8,-0.78,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.6,1.36,1.14,1.16,2.04,2.62 
    REAL    only in reference OBST HOOD XB -0.58,-0.54,-0.74,1.1,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.58,1.34,-0.78,-0.74,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.58,1.34,1.1,1.14,2.06,2.62 
    REAL    only in reference OBST HOOD XB -0.54,-0.52,-0.72,1.08,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.54,1.32,-0.74,-0.72,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.54,1.32,1.08,1.1,2.08,2.62 
    REAL    only in reference OBST HOOD XB -0.52,-0.5,-0.7,1.06,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.52,1.28,-0.72,-0.7,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.52,1.28,1.06,1.08,2.1,2.62 
    REAL    only in reference OBST HOOD XB -0.5,-0.46,-0.66,1.02,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.5,1.26,-0.7,-0.66,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.5,1.26,1.02,1.06,2.12,2.62 
    REAL    only in reference OBST HOOD XB -0.46,-0.44,-0.64,1,2.14,2.62 
    REAL    only in reference OBST HOOD XB -0.46,1.22,-0.66,-0.64,2.14,2.62 
    REAL    only in reference OBST HOOD XB -0.46,1.22,1,1.02,2.14,2.62   
    REAL    only in reference OBST HOOD XB -0.44,-0.4,-0.6,0.96,2.16,2.62 
    REAL    only in reference OBST HOOD XB -0.44,1.2,-0.64,-0.6,2.16,2.62 
    REAL    only in reference OBST HOOD XB -0.44,1.2,0.96,1,2.16,2.62    
    REAL    only in reference OBST HOOD XB -0.4,-0.38,-0.58,0.94,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.4,1.18,-0.6,-0.58,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.4,1.18,0.94,0.96,2.18,2.62 
    REAL    only in reference OBST HOOD XB -0.38,-0.36,-0.56,0.92,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.38,1.14,-0.58,-0.56,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.38,1.14,0.92,0.94,2.2,2.62 
    REAL    only in reference OBST HOOD XB -0.36,-0.32,-0.52,0.88,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.36,1.12,-0.56,-0.52,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.36,1.12,0.88,0.92,2.22,2.62 
    REAL    only in reference OBST HOOD XB -0.32,-0.3,-0.5,0.86,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.32,1.08,-0.52,-0.5,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.32,1.08,0.86,0.88,2.24,2.62 
    REAL    only in reference OBST HOOD XB -0.3,-0.26,-0.46,0.82,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.3,1.06,-0.5,-0.46,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.3,1.06,0.82,0.86,2.26,2.62 
    REAL    only in reference OBST HOOD XB -0.26,-0.24,-0.44,0.8,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.26,1.04,-0.46,-0.44,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.26,1.04,0.8,0.82,2.28,2.62 
    REAL    only in reference OBST HOOD XB -0.24,-0.22,-0.42,0.78,2.3,2.62 
    REAL    only in reference OBST HOOD XB -0.24,1,-0.44,-0.42,2.3,2.62  
    REAL    only in reference OBST HOOD XB -0.24,1,0.78,0.8,2.3,2.62     
    REAL    only in reference OBST HOOD XB -0.22,-0.18,-0.38,0.74,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.22,0.98,-0.42,-0.38,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.22,0.98,0.74,0.78,2.32,2.62 
    REAL    only in reference OBST HOOD XB -0.18,-0.16,-0.36,0.72,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.18,0.94,-0.38,-0.36,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.18,0.94,0.72,0.74,2.34,2.62 
    REAL    only in reference OBST HOOD XB -0.16,-0.12,-0.32,0.68,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.16,0.92,-0.36,-0.32,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.16,0.92,0.68,0.72,2.36,2.62 
    REAL    only in reference OBST HOOD XB -0.12,-0.1,-0.3,0.66,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.12,0.9,-0.32,-0.3,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.12,0.9,0.66,0.68,2.38,2.62 
    REAL    only in reference OBST HOOD XB -0.1,-0.08,-0.28,0.64,2.4,2.62 
    REAL    only in reference OBST HOOD XB -0.1,0.86,-0.3,-0.28,2.4,2.62 
    REAL    only in reference OBST HOOD XB -0.1,0.86,0.64,0.66,2.4,2.62  
    REAL    only in reference OBST HOOD XB -0.08,-0.04,-0.24,0.6,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.08,0.84,-0.28,-0.24,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.08,0.84,0.6,0.64,2.42,2.62 
    REAL    only in reference OBST HOOD XB -0.04,-0.02,-0.22,0.58,2.44,2.62 
    REAL    only in reference OBST HOOD XB -0.04,0.8,-0.24,-0.22,2.44,2.62 
    REAL    only in reference OBST HOOD XB -0.04,0.8,0.58,0.6,2.44,2.62  
    REAL    only in reference OBST HOOD XB -0.02,0.02,-0.18,0.54,2.46,2.62 
    REAL    only in reference OBST HOOD XB -0.02,0.78,-0.22,-0.18,2.46,2.62 
    REAL    only in reference OBST HOOD XB -0.02,0.78,0.54,0.58,2.46,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.04,-0.16,0.52,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.76,-0.18,-0.16,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.02,0.76,0.52,0.54,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.04,0.06,-0.14,0.5,2.5,2.62  
    REAL    only in reference OBST HOOD XB 0.04,0.72,-0.16,-0.14,2.5,2.62 
    REAL    only in reference OBST HOOD XB 0.04,0.72,0.5,0.52,2.5,2.62   
    REAL    only in reference OBST HOOD XB 0.06,0.1,-0.1,0.46,2.52,2.62  
    REAL    only in reference OBST HOOD XB 0.06,0.7,-0.14,-0.1,2.52,2.62 
    REAL    only in reference OBST HOOD XB 0.06,0.7,0.46,0.5,2.52,2.62   
    REAL    only in reference OBST HOOD XB 0.1,0.12,-0.08,0.44,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.1,0.66,-0.1,-0.08,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.1,0.66,0.44,0.46,2.54,2.62  
    REAL    only in reference OBST HOOD XB 0.12,0.16,-0.04,0.4,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.12,0.64,-0.08,-0.04,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.12,0.64,0.4,0.44,2.56,2.62  
    REAL    only in reference OBST HOOD XB 0.16,0.18,-0.02,0.38,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.16,0.62,-0.04,-0.02,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.16,0.62,0.38,0.4,2.58,2.62  
    REAL    only in reference OBST HOOD XB 0.18,0.2,0,0.36,2.6,2.62      
    REAL    only in reference OBST HOOD XB 0.18,0.58,-0.02,0,2.6,2.62    
    REAL    only in reference OBST HOOD XB 0.18,0.58,0.36,0.38,2.6,2.62  
    REAL    only in reference OBST HOOD XB 0.56,0.58,0,0.36,2.6,2.62     
    REAL    only in reference OBST HOOD XB 0.58,0.62,-0.02,0.38,2.58,2.62 
    REAL    only in reference OBST HOOD XB 0.62,0.64,-0.04,0.4,2.56,2.62 
    REAL    only in reference OBST HOOD XB 0.64,0.66,-0.08,0.44,2.54,2.62 
    REAL    only in reference OBST HOOD XB 0.66,0.7,-0.1,0.46,2.52,2.62  
    REAL    only in reference OBST HOOD XB 0.7,0.72,-0.14,0.5,2.5,2.62   
    REAL    only in reference OBST HOOD XB 0.72,0.76,-0.16,0.52,2.48,2.62 
    REAL    only in reference OBST HOOD XB 0.76,0.78,-0.18,0.54,2.46,2.62 
    REAL    only in reference OBST HOOD XB 0.78,0.8,-0.22,0.58,2.44,2.62 
    REAL    only in reference OBST HOOD XB 0.8,0.84,-0.24,0.6,2.42,2.62  
    REAL    only in reference OBST HOOD XB 0.84,0.86,-0.28,0.64,2.4,2.62 
    REAL    only in reference OBST HOOD XB 0.86,0.9,-0.3,0.66,2.38,2.62  
    REAL    only in reference OBST HOOD XB 0.9,0.92,-0.32,0.68,2.36,2.62 
    REAL    only in reference OBST HOOD XB 0.92,0.94,-0.36,0.72,2.34,2.62 
    REAL    only in reference OBST HOOD XB 0.94,0.98,-0.38,0.74,2.32,2.62 
    REAL    only in reference OBST HOOD XB 0.98,1,-0.42,0.78,2.3,2.62    
    REAL    only in reference OBST HOOD XB 1,1.04,-0.44,0.8,2.28,2.62    
    REAL    only in reference OBST HOOD XB 1.04,1.06,-0.46,0.82,2.26,2.62 
    REAL    only in reference OBST HOOD XB 1.06,1.08,-0.5,0.86,2.24,2.62 
    REAL    only in reference OBST HOOD XB 1.08,1.12,-0.52,0.88,2.22,2.62 
    REAL    only in reference OBST HOOD XB 1.12,1.14,-0.56,0.92,2.2,2.62 
    REAL    only in reference OBST HOOD XB 1.14,1.18,-0.58,0.94,2.18,2.62 
    REAL    only in reference OBST HOOD XB 1.18,1.2,-0.6,0.96,2.16,2.62  
    REAL    only in reference OBST HOOD XB 1.2,1.22,-0.64,1,2.14,2.62    
    REAL    only in reference OBST HOOD XB 1.22,1.26,-0.66,1.02,2.12,2.62 
    REAL    only in reference OBST HOOD XB 1.26,1.28,-0.7,1.06,2.1,2.62  
    REAL    only in reference OBST HOOD XB 1.28,1.32,-0.72,1.08,2.08,2.62 
    REAL    only in reference OBST HOOD XB 1.32,1.34,-0.74,1.1,2.06,2.62 
    REAL    only in reference OBST HOOD XB 1.34,1.36,-0.78,1.14,2.04,2.62 
    REAL    only in reference OBST HOOD XB 1.36,1.38,-0.8,1.16,2.02,2.62 
    REAL    only in reference OBST HOOD XB 0.2,0.22,0.02,0.34,2.62,2.62  
    REAL    only in reference OBST HOOD XB 0.2,0.56,0,0.02,2.62,2.62     
    REAL    only in reference OBST HOOD XB 0.2,0.56,0.34,0.36,2.62,2.62  
    REAL    only in reference OBST HOOD XB 0.54,0.56,0.02,0.34,2.62,2.62 
    REAL    only in reference HOLE  XB -0.622,0.12,0,0.02,2.28,2.34      
    REAL    only in reference HOLE  XB -0.622,0.12,0.02,0.04,2.22,2.4    
    REAL    only in reference HOLE  XB -0.622,0.12,0.04,0.06,2.2,2.42    
    REAL    only in reference HOLE  XB -0.622,0.12,0.06,0.08,2.18,2.44   
    REAL    only in reference HOLE  XB -0.622,0.12,0.08,0.1,2.16,2.46    
    REAL    only in reference HOLE  XB -0.622,0.12,0.1,0.26,2.14,2.48    
    REAL    only in reference HOLE  XB -0.622,0.12,0.26,0.28,2.16,2.46   
    REAL    only in reference HOLE  XB -0.622,0.12,0.28,0.3,2.18,2.44    
    REAL    only in reference HOLE  XB -0.622,0.12,0.3,0.32,2.2,2.42     
    REAL    only in reference HOLE  XB -0.622,0.12,0.32,0.34,2.22,2.4    
    REAL    only in reference HOLE  XB -0.622,0.12,0.34,0.36,2.28,2.34   
    REAL    only in reference VENT HOOD XB -0.62,1.38,-0.82,1.18,2.62,2.62 
    REAL    only in reference VENT CURTAIN XB -0.62,-0.62,-0.82,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB 1.38,1.38,-0.82,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB -0.62,1.38,1.18,1.18,0.42,2.02 
    REAL    only in reference VENT CURTAIN XB -0.62,1.38,-0.82,-0.82,0.42,2.02 
    REAL    only in reference VENT OPEN XB -0.62,-0.62,-0.82,1.18,-0.18,0.42 
    REAL    only in reference VENT OPEN XB 1.38,1.38,-0.82,1.18,-0.18,0.42 
    REAL    only in reference VENT OPEN XB -0.62,1.38,-0.82,-0.82,-0.18,0.42 
    REAL    only in reference VENT OPEN XB -0.62,1.38,1.18,1.18,-0.18,0.42 
    REAL    only in reference VENT FLOOR XB -0.62,1.38,-0.82,1.18,-0.18,-0.18 
    REAL    only in reference VENT HVAC XB -0.62,-0.62,0,0.36,2.14,2.48  
    REAL    only in reference DEVC DC HRR                                
    REAL    only in reference DEVC NIST HRR                              
    REAL    only in reference DEVC FDS HRR                               
    REAL    only in reference DEVC HFG_Y10                               
    REAL    only in reference DEVC HFG_Y35                               
    REAL    only in reference DEVC HFG_Y60                               
    REAL    only in reference DEVC HFG_Y85                               
    REAL    only in reference DEVC HFG_Y110                              
    REAL    only in reference DEVC HFG_Y135                              
    REAL    only in reference DEVC HFG_X5_Y10                            
    REAL    only in reference DEVC HFG_X10_Y10                           
    REAL    only in reference DEVC HFG_X15_Y10                           
    REAL    only in reference DEVC HFG_X22_Y10                           
    REAL    only in reference DEVC HFG_X5_Y30                            
    REAL    only in reference DEVC HFG_X10_Y30                           
    REAL    only in reference DEVC HFG_X15_Y30                           
    REAL    only in reference DEVC HFG_X22_Y30                           
    REAL    only in reference DEVC HFG_X5_Y50                            
    REAL    only in reference DEVC HFG_X10_Y50                           
    REAL    only in reference DEVC HFG_X15_Y50                           
    REAL    only in reference DEVC HFG_X22_Y50                           
    REAL    only in reference DEVC HFG_X5_Y70                            
    REAL    only in reference DEVC HFG_X10_Y70                           
    REAL    only in reference DEVC HFG_X15_Y70                           
    REAL    only in reference DEVC HFG_X22_Y70                           
    REAL    only in reference DEVC HFG_X5_Y90                            
    REAL    only in reference DEVC HFG_X10_Y90                           
    REAL    only in reference DEVC HFG_X15_Y90                           
    REAL    only in reference DEVC HFG_X22_Y90                           
    REAL    only in reference DEVC HFG_X5_Y110                           
    REAL    only in reference DEVC HFG_X10_Y110                          
    REAL    only in reference DEVC HFG_X15_Y110                          
    REAL    only in reference DEVC HFG_X22_Y110                          
    REAL    only in reference DEVC HFG_X5_Y130                           
    REAL    only in reference DEVC HFG_X10_Y130                          
    REAL    only in reference DEVC HFG_X15_Y130                          
    REAL    only in reference DEVC HFG_X22_Y130                          
    REAL    only in reference HVAC EXHAUST                               
    REAL    only in reference HVAC OUT                                   
    REAL    only in reference HVAC EXHAUST D                             
    REAL    only in reference DEVC O2AMB                                 
    REAL    only in reference DEVC CO2AMB                                
    REAL    only in reference DEVC N2WAMB                                
    REAL    only in reference DEVC O2WAMB                                
    REAL    only in reference DEVC CO2WAMB                               
    REAL    only in reference DEVC H2OAMB                                
    REAL    only in reference DEVC O2                                    
    REAL    only in reference DEVC CO                                    
    REAL    only in reference DEVC CO2                                   
    REAL    only in reference DEVC SOOT                                  
    REAL    only in reference DEVC H2O                                   
    REAL    only in reference DEVC True                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC CO_MF                                 
    REAL    only in reference CTRL SCOCO2                                
    REAL    only in reference CTRL O2_SCOCO2                             
    REAL    only in reference CTRL OMCO2                                 
    REAL    only in reference CTRL O2OMCO2                               
    REAL    only in reference CTRL ODFNUM                                
    REAL    only in reference CTRL SALL                                  
    REAL    only in reference CTRL ODFDEN                                
    REAL    only in reference CTRL ODF1                                  
    REAL    only in reference CTRL ODF                                   
    REAL    only in reference CTRL N2D                                   
    REAL    only in reference CTRL O2D                                   
    REAL    only in reference CTRL CO2D                                  
    REAL    only in reference CTRL H2OD                                  
    REAL    only in reference CTRL MW                                    
    REAL    only in reference CTRL MWRAT                                 
    REAL    only in reference CTRL DHO2TERM                              
    REAL    only in reference CTRL OMODF                                 
    REAL    only in reference CTRL OMODFO2                               
    REAL    only in reference CTRL COOO2                                 
    REAL    only in reference CTRL COTERM                                
    REAL    only in reference CTRL DHO2                                  
    REAL    only in reference CTRL OMH2O                                 
    REAL    only in reference CTRL ODFAM1                                
    REAL    only in reference CTRL ODFDEN2                               
    REAL    only in reference CTRL MFODFDEN                              
    REAL    only in reference CTRL HOODQ                                 
    REAL    only in reference CTRL OMCCOCO2                              
    REAL    only in reference CTRL O2ADJ                                 
    REAL    only in reference CTRL OMCO2AMB                              
    REAL    only in reference CTRL O2AMBADJ                              
    REAL    only in reference CTRL OMO2AMB                               
    REAL    only in reference CTRL 1MO2PO2                               
    REAL    only in reference CTRL O2OO2                                 
    REAL    only in reference CTRL O2TPAR                                
    REAL    only in reference CTRL O2TGAM                                
    REAL    only in reference CTRL RH2OO2                                
    REAL    only in reference CTRL O2TDE                                 
    REAL    only in reference CTRL O2T                                   
    REAL    only in reference CTRL RDENOM                                
    REAL    only in reference CTRL RH2O                                  
    REAL    only in reference CTRL RH2OO2AMB                             
    REAL    only in reference CTRL OPRH2OO2AMB                           
    REAL    only in reference CTRL O2AMBRAT                              
    REAL    only in reference CTRL O2SUB1                                
    REAL    only in reference CTRL O2SUB                                 
    REAL    only in reference CTRL HOODQD                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=HRRPUV 
    REAL    only in reference SLCF PBY=0.05 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference RAMP MC RAMP                               
    REAL    only in reference RAMP MK RAMP                               
    REAL    only in reference RAMP PMMA K                                
    REAL    only in reference RAMP PMMA C                                
    REAL    only in reference RAMP A RAMP                                
    REAL    only in reference RAMP F RAMP                                
    REAL    only in ours      MATL PMMA                                  
    REAL    only in ours      REAC#1 PROPANE                             
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      SURF STAND                                 
    REAL    only in ours      OBST STAND XB 0,0.6,0,0.6,0,0.15           
    REAL    only in ours      OBST INERT XB 0,0.5,0,0.0185,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0,0.0185,0,0.5,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0.0585,0.3085,0.0585,0.0785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2885,0.0785,0.0985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2685,0.0985,0.1185,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2485,0.1185,0.1385,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2285,0.1385,0.1585,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2085,0.1585,0.1785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1885,0.1785,0.1985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1685,0.1985,0.2185,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1485,0.2185,0.2385,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1285,0.2385,0.2585,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1085,0.2585,0.2785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0885,0.2785,0.2985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0685,0.2985,0.3185,0.15,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.3085,0.0585,0.0785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2885,0.0785,0.0985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2685,0.0985,0.1185,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2485,0.1185,0.1385,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2285,0.1385,0.1585,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2085,0.1585,0.1785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1885,0.1785,0.1985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1685,0.1985,0.2185,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1485,0.2185,0.2385,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1285,0.2385,0.2585,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1085,0.2585,0.2785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0885,0.2785,0.2985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0685,0.2985,0.3185,0.185,0.185 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      DEVC HRR_OFF                               
    REAL    only in ours      DEVC HF_Y010                               
    REAL    only in ours      DEVC HF_Y030                               
    REAL    only in ours      DEVC HF_Y050                               
    REAL    only in ours      DEVC HF_Y070                               
    REAL    only in ours      DEVC HF_Y090                               
    REAL    only in ours      DEVC HF_Y110                               
    REAL    only in ours      CTRL BURNER_ON                             
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         MATL MARINITE                              EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  reference only    SURF BURNER                                RGB=0,51,102

## UMD_SBI_4_cm.fds  -  287 real, 11 benign

    REAL    differs           TIME                                       T_END: ref=200 ours=900
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    reference only    DUMP                                       NFRAMES=80
    REAL    reference only    MISC                                       BNDF_DEFAULT=False
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           MISC                                       TMPA: ref=25 ours=20
    REAL    only in reference PROP HFG                                   
    REAL    reference only    RADI                                       ANGLE_INCREMENT=8
    REAL    differs           RADI                                       NUMBER_RADIATION_ANGLES: ref=400 ours=104
    REAL    reference only    RADI                                       TIME_STEP_INCREMENT=5
    REAL    differs           MESH#1                                     ID: ref=HOOD ours=MESH
    REAL    differs           MESH#1                                     IJK: ref=25,25,35 ours=30,30,50
    REAL    reference only    MESH#1                                     MULT_ID=M
    REAL    differs           MESH#1                                     XB: ref=-0.6,0.4,-0.8,0.2,-0.16,1.24 ours=0,1.2,0,1.2,0,2
    REAL    only in reference MULT M                                     
    REAL    only in reference SPEC MMA                                   
    REAL    only in reference REAC#1 MMA                                 
    REAL    only in reference REAC#2 PROPANE                             
    REAL    only in reference MATL CURTAIN                               
    REAL    only in reference MATL STEEL                                 
    REAL    ours only         MATL MARINITE                              CONDUCTIVITY=0.12
    REAL    reference only    MATL MARINITE                              CONDUCTIVITY_RAMP=MK RAMP
    REAL    ours only         MATL MARINITE                              SPECIFIC_HEAT=1.2
    REAL    reference only    MATL MARINITE                              SPECIFIC_HEAT_RAMP=MC RAMP
    REAL    only in reference MATL PMMA1                                 
    REAL    only in reference MATL PMMA2                                 
    REAL    only in reference MATL PMMA3                                 
    REAL    only in reference MATL CONCRETE                              
    REAL    only in reference MATL ALUMINUM                              
    REAL    only in reference SURF CURTAIN                               
    REAL    only in reference SURF HOOD                                  
    REAL    only in reference SURF MARINITE                              
    REAL    only in reference SURF PMMA FRONT                            
    REAL    only in reference SURF FLOOR                                 
    REAL    only in reference SURF PMMA BACK                             
    REAL    only in reference SURF U-CHANNEL                             
    REAL    ours only         SURF BURNER                                HRRPUA=960
    REAL    reference only    SURF BURNER                                MATL_ID(1,1)=STEEL
    REAL    reference only    SURF BURNER                                THICKNESS=0.003
    REAL    only in reference SURF U-CHANNEL-PMMA                        
    REAL    only in reference SURF U-CHANNEL-FLOOR                       
    REAL    only in reference SURF FIRE                                  
    REAL    only in reference OBST MARINITE XB -0.04,0,0.52,0.64,-0.04,1.44 
    REAL    only in reference OBST MARINITE XB 0.52,0.64,-0.04,0,-0.04,1.44 
    REAL    only in reference OBST FIRE XB 0.04,0.08,0.24,0.28,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.12,0.2,0.24,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.16,0.16,0.2,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.2,0.12,0.16,-0.08,0    
    REAL    only in reference OBST FIRE XB 0.04,0.24,0.08,0.12,-0.08,0   
    REAL    only in reference OBST FIRE XB 0.04,0.28,0.04,0.08,-0.08,0   
    REAL    only in reference OBST PMMA BACK XB -0.04,0,0,0.52,-0.04,1.44 
    REAL    only in reference OBST PMMA BACK XB -0.04,0.52,-0.04,0,-0.04,1.44 
    REAL    only in reference OBST U-CHANNEL-FLOOR XB 0.04,0.72,0.04,0.72,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0,0,0.64,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB -0.04,0.64,-0.04,0,-0.08,-0.04 
    REAL    only in reference OBST HOOD XB -0.6,-0.56,-0.76,1.16,2.04,2.64 
    REAL    only in reference OBST HOOD XB -0.6,1.4,-0.8,-0.76,2.04,2.64 
    REAL    only in reference OBST HOOD XB -0.6,1.4,1.16,1.2,2.04,2.64   
    REAL    only in reference OBST HOOD XB -0.56,-0.52,-0.72,1.12,2.08,2.64 
    REAL    only in reference OBST HOOD XB -0.56,1.36,-0.76,-0.72,2.08,2.64 
    REAL    only in reference OBST HOOD XB -0.56,1.36,1.12,1.16,2.08,2.64 
    REAL    only in reference OBST HOOD XB -0.52,-0.44,-0.64,1.08,2.12,2.64 
    REAL    only in reference OBST HOOD XB -0.52,1.32,-0.72,-0.64,2.12,2.64 
    REAL    only in reference OBST HOOD XB -0.52,1.32,1.08,1.12,2.12,2.64 
    REAL    only in reference OBST HOOD XB -0.44,-0.4,-0.6,1,2.16,2.64   
    REAL    only in reference OBST HOOD XB -0.44,1.28,-0.64,-0.6,2.16,2.64 
    REAL    only in reference OBST HOOD XB -0.44,1.28,1,1.08,2.16,2.64   
    REAL    only in reference OBST HOOD XB -0.4,-0.36,-0.56,0.96,2.2,2.64 
    REAL    only in reference OBST HOOD XB -0.4,1.2,-0.6,-0.56,2.2,2.64  
    REAL    only in reference OBST HOOD XB -0.4,1.2,0.96,1,2.2,2.64      
    REAL    only in reference OBST HOOD XB -0.36,-0.28,-0.48,0.88,2.24,2.64 
    REAL    only in reference OBST HOOD XB -0.36,1.16,-0.56,-0.48,2.24,2.64 
    REAL    only in reference OBST HOOD XB -0.36,1.16,0.88,0.96,2.24,2.64 
    REAL    only in reference OBST HOOD XB -0.28,-0.24,-0.44,0.84,2.28,2.64 
    REAL    only in reference OBST HOOD XB -0.28,1.08,-0.48,-0.44,2.28,2.64 
    REAL    only in reference OBST HOOD XB -0.28,1.08,0.84,0.88,2.28,2.64 
    REAL    only in reference OBST HOOD XB -0.24,-0.16,-0.36,0.76,2.32,2.64 
    REAL    only in reference OBST HOOD XB -0.24,1.04,-0.44,-0.36,2.32,2.64 
    REAL    only in reference OBST HOOD XB -0.24,1.04,0.76,0.84,2.32,2.64 
    REAL    only in reference OBST HOOD XB -0.16,-0.12,-0.32,0.72,2.36,2.64 
    REAL    only in reference OBST HOOD XB -0.16,1,-0.36,-0.32,2.36,2.64 
    REAL    only in reference OBST HOOD XB -0.16,1,0.72,0.76,2.36,2.64   
    REAL    only in reference OBST HOOD XB -0.12,-0.08,-0.28,0.68,2.4,2.64 
    REAL    only in reference OBST HOOD XB -0.12,0.92,-0.32,-0.28,2.4,2.64 
    REAL    only in reference OBST HOOD XB -0.12,0.92,0.68,0.72,2.4,2.64 
    REAL    only in reference OBST HOOD XB -0.08,0,-0.2,0.6,2.44,2.64    
    REAL    only in reference OBST HOOD XB -0.08,0.88,-0.28,-0.2,2.44,2.64 
    REAL    only in reference OBST HOOD XB -0.08,0.88,0.6,0.68,2.44,2.64 
    REAL    only in reference OBST HOOD XB 0,0.04,-0.16,0.56,2.48,2.64   
    REAL    only in reference OBST HOOD XB 0,0.8,-0.2,-0.16,2.48,2.64    
    REAL    only in reference OBST HOOD XB 0,0.8,0.56,0.6,2.48,2.64      
    REAL    only in reference OBST HOOD XB 0.04,0.12,-0.08,0.48,2.52,2.64 
    REAL    only in reference OBST HOOD XB 0.04,0.76,-0.16,-0.08,2.52,2.64 
    REAL    only in reference OBST HOOD XB 0.04,0.76,0.48,0.56,2.52,2.64 
    REAL    only in reference OBST HOOD XB 0.12,0.16,-0.04,0.44,2.56,2.64 
    REAL    only in reference OBST HOOD XB 0.12,0.72,-0.08,-0.04,2.56,2.64 
    REAL    only in reference OBST HOOD XB 0.12,0.72,0.44,0.48,2.56,2.64 
    REAL    only in reference OBST HOOD XB 0.16,0.2,0,0.4,2.6,2.64       
    REAL    only in reference OBST HOOD XB 0.16,0.64,-0.04,0,2.6,2.64    
    REAL    only in reference OBST HOOD XB 0.16,0.64,0.4,0.44,2.6,2.64   
    REAL    only in reference OBST HOOD XB 0.6,0.64,0,0.4,2.6,2.64       
    REAL    only in reference OBST HOOD XB 0.64,0.72,-0.04,0.44,2.56,2.64 
    REAL    only in reference OBST HOOD XB 0.72,0.76,-0.08,0.48,2.52,2.64 
    REAL    only in reference OBST HOOD XB 0.76,0.8,-0.16,0.56,2.48,2.64 
    REAL    only in reference OBST HOOD XB 0.8,0.88,-0.2,0.6,2.44,2.64   
    REAL    only in reference OBST HOOD XB 0.88,0.92,-0.28,0.68,2.4,2.64 
    REAL    only in reference OBST HOOD XB 0.92,1,-0.32,0.72,2.36,2.64   
    REAL    only in reference OBST HOOD XB 1,1.04,-0.36,0.76,2.32,2.64   
    REAL    only in reference OBST HOOD XB 1.04,1.08,-0.44,0.84,2.28,2.64 
    REAL    only in reference OBST HOOD XB 1.08,1.16,-0.48,0.88,2.24,2.64 
    REAL    only in reference OBST HOOD XB 1.16,1.2,-0.56,0.96,2.2,2.64  
    REAL    only in reference OBST HOOD XB 1.2,1.28,-0.6,1,2.16,2.64     
    REAL    only in reference OBST HOOD XB 1.28,1.32,-0.64,1.08,2.12,2.64 
    REAL    only in reference OBST HOOD XB 1.32,1.36,-0.72,1.12,2.08,2.64 
    REAL    only in reference OBST HOOD XB 1.36,1.4,-0.76,1.16,2.04,2.64 
    REAL    only in reference OBST HOOD XB 0.2,0.24,0.04,0.36,2.64,2.64  
    REAL    only in reference OBST HOOD XB 0.2,0.6,0,0.04,2.64,2.64      
    REAL    only in reference OBST HOOD XB 0.2,0.6,0.36,0.4,2.64,2.64    
    REAL    only in reference OBST HOOD XB 0.56,0.6,0.04,0.36,2.64,2.64  
    REAL    only in reference OBST U-CHANNEL XB 0,0.04,0.04,0.72,-0.08,-0.04 
    REAL    only in reference OBST U-CHANNEL XB 0,0.72,0,0.04,-0.08,-0.04 
    REAL    only in reference HOLE  XB -0.604,0.12,0.04,0.08,2.2,2.44    
    REAL    only in reference HOLE  XB -0.604,0.12,0.08,0.16,2.16,2.48   
    REAL    only in reference HOLE  XB -0.604,0.12,0.16,0.24,2.16,2.52   
    REAL    only in reference HOLE  XB -0.604,0.12,0.24,0.32,2.16,2.48   
    REAL    only in reference HOLE  XB -0.604,0.12,0.32,0.36,2.2,2.44    
    REAL    only in reference VENT HOOD XB -0.6,1.4,-0.8,1.2,2.64,2.64   
    REAL    only in reference VENT CURTAIN XB -0.6,-0.6,-0.8,1.2,0.44,2.04 
    REAL    only in reference VENT CURTAIN XB 1.4,1.4,-0.8,1.2,0.44,2.04 
    REAL    only in reference VENT CURTAIN XB -0.6,1.4,1.2,1.2,0.44,2.04 
    REAL    only in reference VENT CURTAIN XB -0.6,1.4,-0.8,-0.8,0.44,2.04 
    REAL    only in reference VENT OPEN XB -0.6,-0.6,-0.8,1.2,-0.16,0.44 
    REAL    only in reference VENT OPEN XB 1.4,1.4,-0.8,1.2,-0.16,0.44   
    REAL    only in reference VENT OPEN XB -0.6,1.4,-0.8,-0.8,-0.16,0.44 
    REAL    only in reference VENT OPEN XB -0.6,1.4,1.2,1.2,-0.16,0.44   
    REAL    only in reference VENT FLOOR XB -0.6,1.4,-0.8,1.2,-0.16,-0.16 
    REAL    only in reference VENT HVAC XB -0.6,-0.6,0.04,0.36,2.16,2.52 
    REAL    only in reference DEVC DC HRR                                
    REAL    only in reference DEVC NIST HRR                              
    REAL    only in reference DEVC FDS HRR                               
    REAL    only in reference DEVC HFG_Y10                               
    REAL    only in reference DEVC HFG_Y35                               
    REAL    only in reference DEVC HFG_Y60                               
    REAL    only in reference DEVC HFG_Y85                               
    REAL    only in reference DEVC HFG_Y110                              
    REAL    only in reference DEVC HFG_Y135                              
    REAL    only in reference DEVC HFG_X5_Y10                            
    REAL    only in reference DEVC HFG_X10_Y10                           
    REAL    only in reference DEVC HFG_X15_Y10                           
    REAL    only in reference DEVC HFG_X22_Y10                           
    REAL    only in reference DEVC HFG_X5_Y30                            
    REAL    only in reference DEVC HFG_X10_Y30                           
    REAL    only in reference DEVC HFG_X15_Y30                           
    REAL    only in reference DEVC HFG_X22_Y30                           
    REAL    only in reference DEVC HFG_X5_Y50                            
    REAL    only in reference DEVC HFG_X10_Y50                           
    REAL    only in reference DEVC HFG_X15_Y50                           
    REAL    only in reference DEVC HFG_X22_Y50                           
    REAL    only in reference DEVC HFG_X5_Y70                            
    REAL    only in reference DEVC HFG_X10_Y70                           
    REAL    only in reference DEVC HFG_X15_Y70                           
    REAL    only in reference DEVC HFG_X22_Y70                           
    REAL    only in reference DEVC HFG_X5_Y90                            
    REAL    only in reference DEVC HFG_X10_Y90                           
    REAL    only in reference DEVC HFG_X15_Y90                           
    REAL    only in reference DEVC HFG_X22_Y90                           
    REAL    only in reference DEVC HFG_X5_Y110                           
    REAL    only in reference DEVC HFG_X10_Y110                          
    REAL    only in reference DEVC HFG_X15_Y110                          
    REAL    only in reference DEVC HFG_X22_Y110                          
    REAL    only in reference DEVC HFG_X5_Y130                           
    REAL    only in reference DEVC HFG_X10_Y130                          
    REAL    only in reference DEVC HFG_X15_Y130                          
    REAL    only in reference DEVC HFG_X22_Y130                          
    REAL    only in reference HVAC EXHAUST                               
    REAL    only in reference HVAC OUT                                   
    REAL    only in reference HVAC EXHAUST D                             
    REAL    only in reference DEVC O2AMB                                 
    REAL    only in reference DEVC CO2AMB                                
    REAL    only in reference DEVC N2WAMB                                
    REAL    only in reference DEVC O2WAMB                                
    REAL    only in reference DEVC CO2WAMB                               
    REAL    only in reference DEVC H2OAMB                                
    REAL    only in reference DEVC O2                                    
    REAL    only in reference DEVC CO                                    
    REAL    only in reference DEVC CO2                                   
    REAL    only in reference DEVC SOOT                                  
    REAL    only in reference DEVC H2O                                   
    REAL    only in reference DEVC True                                  
    REAL    only in reference DEVC VF                                    
    REAL    only in reference DEVC MF                                    
    REAL    only in reference DEVC CO_MF                                 
    REAL    only in reference CTRL SCOCO2                                
    REAL    only in reference CTRL O2_SCOCO2                             
    REAL    only in reference CTRL OMCO2                                 
    REAL    only in reference CTRL O2OMCO2                               
    REAL    only in reference CTRL ODFNUM                                
    REAL    only in reference CTRL SALL                                  
    REAL    only in reference CTRL ODFDEN                                
    REAL    only in reference CTRL ODF1                                  
    REAL    only in reference CTRL ODF                                   
    REAL    only in reference CTRL N2D                                   
    REAL    only in reference CTRL O2D                                   
    REAL    only in reference CTRL CO2D                                  
    REAL    only in reference CTRL H2OD                                  
    REAL    only in reference CTRL MW                                    
    REAL    only in reference CTRL MWRAT                                 
    REAL    only in reference CTRL DHO2TERM                              
    REAL    only in reference CTRL OMODF                                 
    REAL    only in reference CTRL OMODFO2                               
    REAL    only in reference CTRL COOO2                                 
    REAL    only in reference CTRL COTERM                                
    REAL    only in reference CTRL DHO2                                  
    REAL    only in reference CTRL OMH2O                                 
    REAL    only in reference CTRL ODFAM1                                
    REAL    only in reference CTRL ODFDEN2                               
    REAL    only in reference CTRL MFODFDEN                              
    REAL    only in reference CTRL HOODQ                                 
    REAL    only in reference CTRL OMCCOCO2                              
    REAL    only in reference CTRL O2ADJ                                 
    REAL    only in reference CTRL OMCO2AMB                              
    REAL    only in reference CTRL O2AMBADJ                              
    REAL    only in reference CTRL OMO2AMB                               
    REAL    only in reference CTRL 1MO2PO2                               
    REAL    only in reference CTRL O2OO2                                 
    REAL    only in reference CTRL O2TPAR                                
    REAL    only in reference CTRL O2TGAM                                
    REAL    only in reference CTRL RH2OO2                                
    REAL    only in reference CTRL O2TDE                                 
    REAL    only in reference CTRL O2T                                   
    REAL    only in reference CTRL RDENOM                                
    REAL    only in reference CTRL RH2O                                  
    REAL    only in reference CTRL RH2OO2AMB                             
    REAL    only in reference CTRL OPRH2OO2AMB                           
    REAL    only in reference CTRL O2AMBRAT                              
    REAL    only in reference CTRL O2SUB1                                
    REAL    only in reference CTRL O2SUB                                 
    REAL    only in reference CTRL HOODQD                                
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.05 QUANTITY=HRRPUV 
    REAL    only in reference SLCF PBY=0.05 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference RAMP MC RAMP                               
    REAL    only in reference RAMP MK RAMP                               
    REAL    only in reference RAMP PMMA K                                
    REAL    only in reference RAMP PMMA C                                
    REAL    only in reference RAMP A RAMP                                
    REAL    only in reference RAMP F RAMP                                
    REAL    only in ours      MATL PMMA                                  
    REAL    only in ours      REAC#1 PROPANE                             
    REAL    only in ours      SURF PANEL                                 
    REAL    only in ours      SURF STAND                                 
    REAL    only in ours      OBST STAND XB 0,0.6,0,0.6,0,0.15           
    REAL    only in ours      OBST INERT XB 0,0.5,0,0.0185,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0,0.0185,0,0.5,0.15,1.61     
    REAL    only in ours      OBST INERT XB 0.0585,0.3085,0.0585,0.0985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2685,0.0985,0.1385,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.2285,0.1385,0.1785,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1885,0.1785,0.2185,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1485,0.2185,0.2585,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.1085,0.2585,0.2985,0.15,0.185 
    REAL    only in ours      OBST INERT XB 0.0585,0.0685,0.2985,0.3385,0.15,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.3085,0.0585,0.0985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2685,0.0985,0.1385,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.2285,0.1385,0.1785,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1885,0.1785,0.2185,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1485,0.2185,0.2585,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.1085,0.2585,0.2985,0.185,0.185 
    REAL    only in ours      VENT BURNER XB 0.0585,0.0685,0.2985,0.3385,0.185,0.185 
    REAL    only in ours      VENT OPEN MB XMAX                          
    REAL    only in ours      VENT OPEN MB YMAX                          
    REAL    only in ours      VENT OPEN MB ZMAX                          
    REAL    only in ours      DEVC HRR_OFF                               
    REAL    only in ours      DEVC HF_Y010                               
    REAL    only in ours      DEVC HF_Y030                               
    REAL    only in ours      DEVC HF_Y050                               
    REAL    only in ours      DEVC HF_Y070                               
    REAL    only in ours      DEVC HF_Y090                               
    REAL    only in ours      DEVC HF_Y110                               
    REAL    only in ours      CTRL BURNER_ON                             
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         RADI                                       RADIATION_ITERATIONS=1
    benign  ours only         MATL MARINITE                              EMISSIVITY=0.9
    benign  ours only         SURF BURNER                                BACKING=VOID
    benign  ours only         SURF BURNER                                COLOR=RED
    benign  ours only         SURF BURNER                                GEOMETRY=CARTESIAN
    benign  reference only    SURF BURNER                                RGB=0,51,102
