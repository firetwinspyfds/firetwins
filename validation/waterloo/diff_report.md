# Waterloo_Methanol: FireTwins-generated vs firemodels/fds Validation input files

## Waterloo_Methanol_Predicted_0p5cm.fds  -  330 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=120 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=2 ours=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=30,30,40 ours=160,160,160
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.3,-0.15,-0.3,-0.15,-0.04,0.16 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    ours only         SURF POOL                                  BACKING=INSULATED
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  HEAT_TRANSFER_COEFFICIENT_BACK=1000
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=METHANOL LIQUID ours=METHANOL
    REAL    reference only    SURF POOL                                  RAMP_T_I=T_I
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.05 ours=0.01
    REAL    reference only    SURF POOL                                  TMP_GAS_BACK=20
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC T_SURF_MIN                            
    REAL    only in reference DEVC POOL_AREA                             
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.005,0.005,-0.155,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.005,0.005,0.15,0.155,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.15,-0.005,0.005,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.155,-0.005,0.005,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.15,-0.025,0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.145,-0.03,-0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.145,0.025,0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.145,-0.045,-0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.145,0.03,0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,-0.05,-0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,0.045,0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.145,-0.14,-0.06,-0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.145,-0.14,0.05,0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.135,-0.07,-0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.135,0.06,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.135,-0.13,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.135,-0.13,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.125,-0.085,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.125,0.08,0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,-0.09,-0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,0.085,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.125,-0.12,-0.095,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.125,-0.12,0.09,0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.115,-0.1,-0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.115,0.095,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.115,-0.11,-0.105,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.115,-0.11,0.1,0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.105,-0.11,-0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.105,0.105,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.105,-0.1,-0.115,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.105,-0.1,0.11,0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.095,-0.12,-0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.095,0.115,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.095,-0.085,-0.125,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.095,-0.085,0.12,0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.08,-0.13,-0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.08,0.125,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.08,-0.07,-0.135,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.08,-0.07,0.13,0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.06,-0.14,-0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.06,0.135,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.06,-0.045,-0.145,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.06,-0.045,0.14,0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.05,-0.025,-0.15,-0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.05,-0.025,0.145,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.03,0.03,-0.155,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.03,0.03,0.15,0.155,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.025,0.05,-0.15,-0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.025,0.05,0.145,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.045,0.06,-0.145,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.045,0.06,0.14,0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.06,0.07,-0.14,-0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.06,0.07,0.135,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.08,-0.135,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.08,0.13,0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.09,-0.13,-0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.09,0.125,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.085,0.095,-0.125,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.085,0.095,0.12,0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.095,0.1,-0.12,-0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.095,0.1,0.115,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.105,-0.115,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.105,0.11,0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.105,0.11,-0.11,-0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.105,0.11,0.105,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.115,-0.105,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.115,0.1,0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.115,0.12,-0.1,-0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.115,0.12,0.095,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.125,-0.095,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.125,0.09,0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,-0.09,-0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,0.085,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.125,0.13,-0.085,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.125,0.13,0.08,0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.135,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.135,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.135,0.14,-0.07,-0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.135,0.14,0.06,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.145,-0.06,-0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.145,0.05,0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,-0.05,-0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,0.045,0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.15,-0.045,-0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.15,0.03,0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.155,-0.03,-0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.155,0.025,0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.155,-0.025,0.025,-0.05,0.01 
    REAL    only in reference OBST POOL XB -0.03,0.03,-0.15,-0.145,-0.05,0 
    REAL    only in reference OBST POOL XB -0.045,0.045,-0.145,-0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.06,0.06,-0.14,-0.135,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,-0.135,-0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,-0.13,-0.125,-0.05,0 
    REAL    only in reference OBST POOL XB -0.085,0.085,-0.125,-0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.095,0.095,-0.12,-0.115,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,-0.115,-0.11,-0.05,0 
    REAL    only in reference OBST POOL XB -0.105,0.105,-0.11,-0.105,-0.05,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.105,-0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.115,0.115,-0.1,-0.095,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,-0.095,-0.085,-0.05,0 
    REAL    only in reference OBST POOL XB -0.125,0.125,-0.085,-0.08,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.08,-0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.135,0.135,-0.07,-0.06,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,-0.06,-0.045,-0.05,0 
    REAL    only in reference OBST POOL XB -0.145,0.145,-0.045,-0.03,-0.05,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.03,0.03,-0.05,0 
    REAL    only in reference OBST POOL XB -0.145,0.145,0.03,0.045,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,0.045,0.06,-0.05,0 
    REAL    only in reference OBST POOL XB -0.135,0.135,0.06,0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,0.07,0.08,-0.05,0  
    REAL    only in reference OBST POOL XB -0.125,0.125,0.08,0.085,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,0.085,0.095,-0.05,0 
    REAL    only in reference OBST POOL XB -0.115,0.115,0.095,0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,0.1,0.105,-0.05,0  
    REAL    only in reference OBST POOL XB -0.105,0.105,0.105,0.11,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,0.11,0.115,-0.05,0   
    REAL    only in reference OBST POOL XB -0.095,0.095,0.115,0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.085,0.085,0.12,0.125,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,0.125,0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,0.13,0.135,-0.05,0 
    REAL    only in reference OBST POOL XB -0.06,0.06,0.135,0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.045,0.045,0.14,0.145,-0.05,0 
    REAL    only in reference OBST POOL XB -0.03,0.03,0.145,0.15,-0.05,0 
    REAL    only in reference RAMP M RAMP                                
    REAL    only in reference RAMP T_I                                   
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Waterloo_Methanol_Predicted_1cm.fds  -  268 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=120 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=2 ours=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=30,30,40 ours=80,80,80
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.3,0,-0.3,0,-0.04,0.36 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    ours only         SURF POOL                                  BACKING=INSULATED
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  HEAT_TRANSFER_COEFFICIENT_BACK=1000
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=METHANOL LIQUID ours=METHANOL
    REAL    reference only    SURF POOL                                  RAMP_T_I=T_I
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.05 ours=0.01
    REAL    reference only    SURF POOL                                  TMP_GAS_BACK=20
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC T_SURF_MIN                            
    REAL    only in reference DEVC POOL_AREA                             
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.01,0.01,-0.16,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.01,0.01,0.15,0.16,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.16,-0.15,-0.01,0.01,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.16,-0.01,0.01,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.16,-0.15,-0.04,0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,-0.07,-0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,0.04,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.13,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.13,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.12,-0.09,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.12,0.08,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,-0.1,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,0.09,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.11,-0.11,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.11,0.1,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.1,-0.12,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.1,0.11,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.08,-0.13,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.08,0.12,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.07,-0.14,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.07,0.13,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.04,-0.15,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.04,0.14,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.04,0.04,-0.16,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.04,0.04,0.15,0.16,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.04,0.07,-0.15,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.04,0.07,0.14,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.09,-0.14,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.09,0.13,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.1,-0.13,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.1,0.12,0.13,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.1,0.11,-0.12,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.11,0.11,0.12,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.11,0.12,-0.11,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.12,0.1,0.11,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.12,0.13,-0.1,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,0.09,0.1,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.12,0.14,-0.09,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.14,0.08,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.14,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.14,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,-0.07,-0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,0.04,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.16,-0.04,0.04,-0.05,0.01 
    REAL    only in reference OBST POOL XB -0.04,0.04,-0.15,-0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,-0.14,-0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,-0.13,-0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,-0.12,-0.11,-0.05,0  
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.11,-0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,-0.1,-0.08,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.08,-0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,-0.07,-0.04,-0.05,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.04,0.04,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,0.04,0.07,-0.05,0  
    REAL    only in reference OBST POOL XB -0.13,0.13,0.07,0.08,-0.05,0  
    REAL    only in reference OBST POOL XB -0.12,0.12,0.08,0.1,-0.05,0   
    REAL    only in reference OBST POOL XB -0.11,0.11,0.1,0.11,-0.05,0   
    REAL    only in reference OBST POOL XB -0.1,0.1,0.11,0.12,-0.05,0    
    REAL    only in reference OBST POOL XB -0.08,0.08,0.12,0.13,-0.05,0  
    REAL    only in reference OBST POOL XB -0.07,0.07,0.13,0.14,-0.05,0  
    REAL    only in reference OBST POOL XB -0.04,0.04,0.14,0.15,-0.05,0  
    REAL    only in reference RAMP M RAMP                                
    REAL    only in reference RAMP T_I                                   
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Waterloo_Methanol_Predicted_2cm.fds  -  247 real, 16 benign

    REAL    differs           TIME                                       T_END: ref=120 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    differs           DUMP                                       DT_DEVC: ref=2 ours=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=16,16,20 ours=40,40,40
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.31,0.01,-0.31,0.01,-0.04,0.36 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT MESH                                  
    REAL    only in reference MATL METHANOL LIQUID                       
    REAL    only in reference BNDF#1                                     
    REAL    only in reference BNDF#2                                     
    REAL    only in reference BNDF#3                                     
    REAL    only in reference BNDF#4                                     
    REAL    only in reference BNDF#5                                     
    REAL    only in reference BNDF#6                                     
    REAL    only in reference BNDF#7                                     
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=INTEGRATED INTENSITY 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    ours only         SURF POOL                                  BACKING=INSULATED
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  HEAT_TRANSFER_COEFFICIENT_BACK=1000
    REAL    differs           SURF POOL                                  MATL_ID(1,1): ref=METHANOL LIQUID ours=METHANOL
    REAL    reference only    SURF POOL                                  RAMP_T_I=T_I
    REAL    differs           SURF POOL                                  THICKNESS: ref=0.05 ours=0.01
    REAL    reference only    SURF POOL                                  TMP_GAS_BACK=20
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC T_SURF_MIN                            
    REAL    only in reference DEVC POOL_AREA                             
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.17,-0.15,-0.01,0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,-0.01,0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.01,0.01,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.01,0.01,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.17,-0.15,-0.05,-0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.15,-0.13,-0.09,-0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.11,-0.11,-0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.09,-0.13,-0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.09,-0.05,-0.15,-0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.05,-0.01,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.01,0.05,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.05,0.09,0.13,0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.09,0.13,0.11,0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.11,0.13,0.09,0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.13,0.15,0.05,0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,0.01,0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.01,0.05,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.05,0.09,-0.15,-0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.09,0.13,-0.13,-0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.11,0.13,-0.11,-0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.13,0.15,-0.09,-0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,-0.05,-0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.17,-0.15,0.01,0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.15,-0.13,0.05,0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.11,0.09,0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.09,0.11,0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.09,-0.05,0.13,0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.05,-0.01,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST POOL XB -0.05,0.05,-0.15,-0.13,-0.04,0 
    REAL    only in reference OBST POOL XB -0.09,0.09,-0.13,-0.11,-0.04,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.11,-0.09,-0.04,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.09,-0.05,-0.04,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.05,0.05,-0.04,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,0.05,0.09,-0.04,0  
    REAL    only in reference OBST POOL XB -0.11,0.11,0.09,0.11,-0.04,0  
    REAL    only in reference OBST POOL XB -0.09,0.09,0.11,0.13,-0.04,0  
    REAL    only in reference OBST POOL XB -0.05,0.05,0.13,0.15,-0.04,0  
    REAL    only in reference RAMP M RAMP                                
    REAL    only in reference RAMP T_I                                   
    REAL    only in ours      MATL METHANOL                              
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Waterloo_Methanol_Prescribed_0p5cm.fds  -  323 real, 17 benign

    REAL    differs           TIME                                       T_END: ref=60 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=30,30,40 ours=160,160,160
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.3,-0.15,-0.3,-0.15,-0.04,0.16 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MULT MESH                                  
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    only in reference PRES#1                                     
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MIXING TIME 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=UNMIXED FRACTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=EXTINCTION 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  MASS_FLUX=0.0150994
    REAL    ours only         SURF POOL                                  MLRPUA=0.0146342
    REAL    reference only    SURF POOL                                  SPEC_ID=METHANOL
    REAL    reference only    SURF POOL                                  TMP_FRONT=64.6
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC POOL_AREA                             
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.005,0.005,-0.155,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.005,0.005,0.15,0.155,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.15,-0.005,0.005,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.155,-0.005,0.005,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.15,-0.025,0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.145,-0.03,-0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.155,-0.145,0.025,0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.145,-0.045,-0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.145,0.03,0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,-0.05,-0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,0.045,0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.145,-0.14,-0.06,-0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.145,-0.14,0.05,0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.135,-0.07,-0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.135,0.06,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.135,-0.13,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.135,-0.13,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.125,-0.085,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.125,0.08,0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,-0.09,-0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,0.085,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.125,-0.12,-0.095,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.125,-0.12,0.09,0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.115,-0.1,-0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.115,0.095,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.115,-0.11,-0.105,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.115,-0.11,0.1,0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.105,-0.11,-0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.105,0.105,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.105,-0.1,-0.115,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.105,-0.1,0.11,0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.095,-0.12,-0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.095,0.115,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.095,-0.085,-0.125,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.095,-0.085,0.12,0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.08,-0.13,-0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.08,0.125,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.08,-0.07,-0.135,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.08,-0.07,0.13,0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.06,-0.14,-0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.06,0.135,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.06,-0.045,-0.145,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.06,-0.045,0.14,0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.05,-0.025,-0.15,-0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.05,-0.025,0.145,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.03,0.03,-0.155,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.03,0.03,0.15,0.155,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.025,0.05,-0.15,-0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.025,0.05,0.145,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.045,0.06,-0.145,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.045,0.06,0.14,0.145,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.06,0.07,-0.14,-0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.06,0.07,0.135,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.08,-0.135,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.08,0.13,0.135,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.09,-0.13,-0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.09,0.125,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.085,0.095,-0.125,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.085,0.095,0.12,0.125,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.095,0.1,-0.12,-0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.095,0.1,0.115,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.105,-0.115,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.105,0.11,0.115,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.105,0.11,-0.11,-0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.105,0.11,0.105,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.115,-0.105,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.115,0.1,0.105,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.115,0.12,-0.1,-0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.115,0.12,0.095,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.125,-0.095,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.125,0.09,0.095,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,-0.09,-0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,0.085,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.125,0.13,-0.085,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.125,0.13,0.08,0.085,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.135,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.135,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.135,0.14,-0.07,-0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.135,0.14,0.06,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.145,-0.06,-0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.145,0.05,0.06,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,-0.05,-0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,0.045,0.05,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.15,-0.045,-0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.15,0.03,0.045,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.155,-0.03,-0.025,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.145,0.155,0.025,0.03,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.155,-0.025,0.025,-0.05,0.01 
    REAL    only in reference OBST POOL XB -0.03,0.03,-0.15,-0.145,-0.05,0 
    REAL    only in reference OBST POOL XB -0.045,0.045,-0.145,-0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.06,0.06,-0.14,-0.135,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,-0.135,-0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,-0.13,-0.125,-0.05,0 
    REAL    only in reference OBST POOL XB -0.085,0.085,-0.125,-0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.095,0.095,-0.12,-0.115,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,-0.115,-0.11,-0.05,0 
    REAL    only in reference OBST POOL XB -0.105,0.105,-0.11,-0.105,-0.05,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.105,-0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.115,0.115,-0.1,-0.095,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,-0.095,-0.085,-0.05,0 
    REAL    only in reference OBST POOL XB -0.125,0.125,-0.085,-0.08,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.08,-0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.135,0.135,-0.07,-0.06,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,-0.06,-0.045,-0.05,0 
    REAL    only in reference OBST POOL XB -0.145,0.145,-0.045,-0.03,-0.05,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.03,0.03,-0.05,0 
    REAL    only in reference OBST POOL XB -0.145,0.145,0.03,0.045,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,0.045,0.06,-0.05,0 
    REAL    only in reference OBST POOL XB -0.135,0.135,0.06,0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,0.07,0.08,-0.05,0  
    REAL    only in reference OBST POOL XB -0.125,0.125,0.08,0.085,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,0.085,0.095,-0.05,0 
    REAL    only in reference OBST POOL XB -0.115,0.115,0.095,0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,0.1,0.105,-0.05,0  
    REAL    only in reference OBST POOL XB -0.105,0.105,0.105,0.11,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,0.11,0.115,-0.05,0   
    REAL    only in reference OBST POOL XB -0.095,0.095,0.115,0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.085,0.085,0.12,0.125,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,0.125,0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,0.13,0.135,-0.05,0 
    REAL    only in reference OBST POOL XB -0.06,0.06,0.135,0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.045,0.045,0.14,0.145,-0.05,0 
    REAL    only in reference OBST POOL XB -0.03,0.03,0.145,0.15,-0.05,0 
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Waterloo_Methanol_Prescribed_1cm.fds  -  261 real, 17 benign

    REAL    differs           TIME                                       T_END: ref=60 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=30,30,40 ours=80,80,80
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.3,0,-0.3,0,-0.04,0.36 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MULT MESH                                  
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    only in reference PRES#1                                     
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MIXING TIME 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=UNMIXED FRACTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=EXTINCTION 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  MASS_FLUX=0.0149518
    REAL    ours only         SURF POOL                                  MLRPUA=0.0146342
    REAL    reference only    SURF POOL                                  SPEC_ID=METHANOL
    REAL    reference only    SURF POOL                                  TMP_FRONT=64.6
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC T_SURF_MIN                            
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.01,0.01,-0.16,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.01,0.01,0.15,0.16,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.16,-0.15,-0.01,0.01,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.16,-0.01,0.01,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.16,-0.15,-0.04,0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,-0.07,-0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.15,-0.14,0.04,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.13,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.13,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.12,-0.09,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.14,-0.12,0.08,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,-0.1,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.13,-0.12,0.09,0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.11,-0.11,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.12,-0.11,0.1,0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.1,-0.12,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.11,-0.1,0.11,0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.08,-0.13,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.1,-0.08,0.12,0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.07,-0.14,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.09,-0.07,0.13,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.04,-0.15,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.07,-0.04,0.14,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.04,0.04,-0.16,-0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB -0.04,0.04,0.15,0.16,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.04,0.07,-0.15,-0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.04,0.07,0.14,0.15,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.09,-0.14,-0.13,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.07,0.09,0.13,0.14,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.1,-0.13,-0.12,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.08,0.1,0.12,0.13,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.1,0.11,-0.12,-0.11,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.1,0.11,0.11,0.12,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.11,0.12,-0.11,-0.1,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.11,0.12,0.1,0.11,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.12,0.13,-0.1,-0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.13,0.09,0.1,-0.05,0.01  
    REAL    only in reference OBST PAN XB 0.12,0.14,-0.09,-0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.12,0.14,0.08,0.09,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.14,-0.08,-0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.13,0.14,0.07,0.08,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,-0.07,-0.04,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.14,0.15,0.04,0.07,-0.05,0.01 
    REAL    only in reference OBST PAN XB 0.15,0.16,-0.04,0.04,-0.05,0.01 
    REAL    only in reference OBST POOL XB -0.04,0.04,-0.15,-0.14,-0.05,0 
    REAL    only in reference OBST POOL XB -0.07,0.07,-0.14,-0.13,-0.05,0 
    REAL    only in reference OBST POOL XB -0.08,0.08,-0.13,-0.12,-0.05,0 
    REAL    only in reference OBST POOL XB -0.1,0.1,-0.12,-0.11,-0.05,0  
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.11,-0.1,-0.05,0 
    REAL    only in reference OBST POOL XB -0.12,0.12,-0.1,-0.08,-0.05,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.08,-0.07,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,-0.07,-0.04,-0.05,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.04,0.04,-0.05,0 
    REAL    only in reference OBST POOL XB -0.14,0.14,0.04,0.07,-0.05,0  
    REAL    only in reference OBST POOL XB -0.13,0.13,0.07,0.08,-0.05,0  
    REAL    only in reference OBST POOL XB -0.12,0.12,0.08,0.1,-0.05,0   
    REAL    only in reference OBST POOL XB -0.11,0.11,0.1,0.11,-0.05,0   
    REAL    only in reference OBST POOL XB -0.1,0.1,0.11,0.12,-0.05,0    
    REAL    only in reference OBST POOL XB -0.08,0.08,0.12,0.13,-0.05,0  
    REAL    only in reference OBST POOL XB -0.07,0.07,0.13,0.14,-0.05,0  
    REAL    only in reference OBST POOL XB -0.04,0.04,0.14,0.15,-0.05,0  
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       

## Waterloo_Methanol_Prescribed_2cm.fds  -  241 real, 17 benign

    REAL    differs           TIME                                       T_END: ref=60 ours=20
    REAL    ours only         DUMP                                       DT_BNDF=0.1
    REAL    ours only         DUMP                                       DT_CTRL=1
    REAL    ours only         DUMP                                       DT_DEVC=1
    REAL    reference only    DUMP                                       DT_HRR=2
    REAL    ours only         DUMP                                       DT_ISOF=0.1
    REAL    ours only         DUMP                                       DT_PL3D=10
    REAL    ours only         DUMP                                       DT_SLCF=0.1
    REAL    differs           MESH#1                                     IJK: ref=16,16,20 ours=40,40,40
    REAL    reference only    MESH#1                                     MULT_ID=MESH
    REAL    differs           MESH#1                                     XB: ref=-0.31,0.01,-0.31,0.01,-0.04,0.36 ours=-0.4,0.4,-0.4,0.4,0,0.8
    REAL    only in reference MESH#2                                     
    REAL    only in reference MESH#3                                     
    REAL    only in reference MESH#4                                     
    REAL    only in reference MULT MESH                                  
    REAL    reference only    MISC                                       SIMULATION_MODE=LES
    REAL    only in reference PRES#1                                     
    REAL    differs           REAC#1 METHANOL                            CO_YIELD: ref=0.002 ours=0
    REAL    reference only    REAC#1 METHANOL                            FUEL_C_TO_CO_FRACTION=0.997332
    REAL    differs           REAC#1 METHANOL                            RADIATIVE_FRACTION: ref=0.22 ours=0.35
    REAL    differs           REAC#1 METHANOL                            SOOT_YIELD: ref=0.001 ours=0
    REAL    only in reference SLCF PBY=0.001 QUANTITY=VELOCITY VECTOR=True 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=TEMPERATURE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=MIXING TIME 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=UNMIXED FRACTION 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=OXYGEN 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON DIOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=CARBON MONOXIDE 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=VOLUME FRACTION SPEC_ID=METHANOL 
    REAL    only in reference SLCF CELL_CENTERED=True PBY=0.001 QUANTITY=EXTINCTION 
    REAL    only in reference MATL STEEL                                 
    REAL    only in reference SURF PAN                                   
    REAL    differs           SURF POOL                                  COLOR: ref=LIGHT BLUE ours=BLUE
    REAL    reference only    SURF POOL                                  MASS_FLUX=0.0151208
    REAL    ours only         SURF POOL                                  MLRPUA=0.0146342
    REAL    reference only    SURF POOL                                  SPEC_ID=METHANOL
    REAL    reference only    SURF POOL                                  TMP_FRONT=64.6
    REAL    only in reference VENT OPEN MB ZMIN                          
    REAL    only in reference PROP TC                                    
    REAL    only in reference DEVC QDOT                                  
    REAL    only in reference DEVC QINC                                  
    REAL    only in reference DEVC QRAD                                  
    REAL    only in reference DEVC QCONV                                 
    REAL    only in reference DEVC HTC                                   
    REAL    only in reference DEVC MLRPUA_IDEAL                          
    REAL    only in reference DEVC MLRPUA                                
    REAL    only in reference DEVC T_SURF_MEAN                           
    REAL    only in reference DEVC T_SURF_MAX                            
    REAL    only in reference DEVC T_SURF_MIN                            
    REAL    only in reference DEVC POOL_AREA                             
    REAL    only in reference DEVC UP2                                   
    REAL    only in reference DEVC UP4                                   
    REAL    only in reference DEVC UP6                                   
    REAL    only in reference DEVC UP8                                   
    REAL    only in reference DEVC UP10                                  
    REAL    only in reference DEVC UP12                                  
    REAL    only in reference DEVC UP14                                  
    REAL    only in reference DEVC UP16                                  
    REAL    only in reference DEVC UP18                                  
    REAL    only in reference DEVC UP20                                  
    REAL    only in reference DEVC UP30                                  
    REAL    only in reference DEVC UP60                                  
    REAL    only in reference DEVC WP2                                   
    REAL    only in reference DEVC WP4                                   
    REAL    only in reference DEVC WP6                                   
    REAL    only in reference DEVC WP8                                   
    REAL    only in reference DEVC WP10                                  
    REAL    only in reference DEVC WP12                                  
    REAL    only in reference DEVC WP14                                  
    REAL    only in reference DEVC WP16                                  
    REAL    only in reference DEVC WP18                                  
    REAL    only in reference DEVC WP20                                  
    REAL    only in reference DEVC WP30                                  
    REAL    only in reference DEVC WP60                                  
    REAL    only in reference DEVC TP2                                   
    REAL    only in reference DEVC TP4                                   
    REAL    only in reference DEVC TP6                                   
    REAL    only in reference DEVC TP8                                   
    REAL    only in reference DEVC TP10                                  
    REAL    only in reference DEVC TP12                                  
    REAL    only in reference DEVC TP14                                  
    REAL    only in reference DEVC TP16                                  
    REAL    only in reference DEVC TP18                                  
    REAL    only in reference DEVC TP20                                  
    REAL    only in reference DEVC TP30                                  
    REAL    only in reference DEVC TP40                                  
    REAL    only in reference DEVC TP50                                  
    REAL    only in reference DEVC TP60                                  
    REAL    only in reference DEVC URMS2                                 
    REAL    only in reference DEVC URMS4                                 
    REAL    only in reference DEVC URMS6                                 
    REAL    only in reference DEVC URMS8                                 
    REAL    only in reference DEVC URMS10                                
    REAL    only in reference DEVC URMS12                                
    REAL    only in reference DEVC URMS14                                
    REAL    only in reference DEVC URMS16                                
    REAL    only in reference DEVC URMS18                                
    REAL    only in reference DEVC URMS20                                
    REAL    only in reference DEVC URMS30                                
    REAL    only in reference DEVC URMS60                                
    REAL    only in reference DEVC WRMS2                                 
    REAL    only in reference DEVC WRMS4                                 
    REAL    only in reference DEVC WRMS6                                 
    REAL    only in reference DEVC WRMS8                                 
    REAL    only in reference DEVC WRMS10                                
    REAL    only in reference DEVC WRMS12                                
    REAL    only in reference DEVC WRMS14                                
    REAL    only in reference DEVC WRMS16                                
    REAL    only in reference DEVC WRMS18                                
    REAL    only in reference DEVC WRMS20                                
    REAL    only in reference DEVC WRMS30                                
    REAL    only in reference DEVC WRMS60                                
    REAL    only in reference DEVC TRMS2                                 
    REAL    only in reference DEVC TRMS4                                 
    REAL    only in reference DEVC TRMS6                                 
    REAL    only in reference DEVC TRMS8                                 
    REAL    only in reference DEVC TRMS10                                
    REAL    only in reference DEVC TRMS12                                
    REAL    only in reference DEVC TRMS14                                
    REAL    only in reference DEVC TRMS16                                
    REAL    only in reference DEVC TRMS18                                
    REAL    only in reference DEVC TRMS20                                
    REAL    only in reference DEVC TRMS30                                
    REAL    only in reference DEVC TRMS40                                
    REAL    only in reference DEVC TRMS50                                
    REAL    only in reference DEVC TRMS60                                
    REAL    only in reference DEVC UW2                                   
    REAL    only in reference DEVC UW4                                   
    REAL    only in reference DEVC UW6                                   
    REAL    only in reference DEVC UW8                                   
    REAL    only in reference DEVC UW10                                  
    REAL    only in reference DEVC UW12                                  
    REAL    only in reference DEVC UW14                                  
    REAL    only in reference DEVC UW16                                  
    REAL    only in reference DEVC UW18                                  
    REAL    only in reference DEVC UW20                                  
    REAL    only in reference DEVC UW30                                  
    REAL    only in reference DEVC UW60                                  
    REAL    only in reference DEVC TW2                                   
    REAL    only in reference DEVC TW4                                   
    REAL    only in reference DEVC TW6                                   
    REAL    only in reference DEVC TW8                                   
    REAL    only in reference DEVC TW10                                  
    REAL    only in reference DEVC TW12                                  
    REAL    only in reference DEVC TW14                                  
    REAL    only in reference DEVC TW16                                  
    REAL    only in reference DEVC TW18                                  
    REAL    only in reference DEVC TW20                                  
    REAL    only in reference DEVC TW30                                  
    REAL    only in reference DEVC TW60                                  
    REAL    only in reference DEVC TU2                                   
    REAL    only in reference DEVC TU4                                   
    REAL    only in reference DEVC TU6                                   
    REAL    only in reference DEVC TU8                                   
    REAL    only in reference DEVC TU10                                  
    REAL    only in reference DEVC TU12                                  
    REAL    only in reference DEVC TU14                                  
    REAL    only in reference DEVC TU16                                  
    REAL    only in reference DEVC TU18                                  
    REAL    only in reference DEVC TU20                                  
    REAL    only in reference DEVC TU30                                  
    REAL    only in reference DEVC TU60                                  
    REAL    only in reference DEVC T_CL                                  
    REAL    only in reference DEVC X_O2                                  
    REAL    only in reference DEVC X_CO2                                 
    REAL    only in reference DEVC X_CO                                  
    REAL    only in reference DEVC X_FUEL                                
    REAL    only in reference DEVC X_H2O                                 
    REAL    only in reference DEVC X_H2                                  
    REAL    only in reference OBST PAN XB -0.17,-0.15,-0.01,0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,-0.01,0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.01,0.01,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.01,0.01,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.17,-0.15,-0.05,-0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.15,-0.13,-0.09,-0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.11,-0.11,-0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.09,-0.13,-0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.09,-0.05,-0.15,-0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.05,-0.01,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.01,0.05,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.05,0.09,0.13,0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.09,0.13,0.11,0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.11,0.13,0.09,0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.13,0.15,0.05,0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,0.01,0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.01,0.05,-0.17,-0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.05,0.09,-0.15,-0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.09,0.13,-0.13,-0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.11,0.13,-0.11,-0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.13,0.15,-0.09,-0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB 0.15,0.17,-0.05,-0.01,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.17,-0.15,0.01,0.05,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.15,-0.13,0.05,0.09,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.11,0.09,0.11,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.13,-0.09,0.11,0.13,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.09,-0.05,0.13,0.15,-0.04,0.02 
    REAL    only in reference OBST PAN XB -0.05,-0.01,0.15,0.17,-0.04,0.02 
    REAL    only in reference OBST POOL XB -0.05,0.05,-0.15,-0.13,-0.04,0 
    REAL    only in reference OBST POOL XB -0.09,0.09,-0.13,-0.11,-0.04,0 
    REAL    only in reference OBST POOL XB -0.11,0.11,-0.11,-0.09,-0.04,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,-0.09,-0.05,-0.04,0 
    REAL    only in reference OBST POOL XB -0.15,0.15,-0.05,0.05,-0.04,0 
    REAL    only in reference OBST POOL XB -0.13,0.13,0.05,0.09,-0.04,0  
    REAL    only in reference OBST POOL XB -0.11,0.11,0.09,0.11,-0.04,0  
    REAL    only in reference OBST POOL XB -0.09,0.09,0.11,0.13,-0.04,0  
    REAL    only in reference OBST POOL XB -0.05,0.05,0.13,0.15,-0.04,0  
    REAL    only in ours      OBST INERT XB -0.2,0.2,-0.2,0.2,0,0.2      
    REAL    only in ours      VENT POOL XB -0.1525,0.1525,-0.1525,0.1525,0.2,0.2 
    REAL    only in ours      DEVC TC_Z02CM                              
    REAL    only in ours      DEVC W_Z02CM                               
    REAL    only in ours      DEVC U_Z02CM                               
    REAL    only in ours      DEVC TC_Z04CM                              
    REAL    only in ours      DEVC W_Z04CM                               
    REAL    only in ours      DEVC U_Z04CM                               
    REAL    only in ours      DEVC TC_Z06CM                              
    REAL    only in ours      DEVC W_Z06CM                               
    REAL    only in ours      DEVC U_Z06CM                               
    REAL    only in ours      DEVC TC_Z08CM                              
    REAL    only in ours      DEVC W_Z08CM                               
    REAL    only in ours      DEVC U_Z08CM                               
    REAL    only in ours      DEVC TC_Z10CM                              
    REAL    only in ours      DEVC W_Z10CM                               
    REAL    only in ours      DEVC U_Z10CM                               
    REAL    only in ours      DEVC TC_Z12CM                              
    REAL    only in ours      DEVC W_Z12CM                               
    REAL    only in ours      DEVC U_Z12CM                               
    REAL    only in ours      DEVC TC_Z14CM                              
    REAL    only in ours      DEVC W_Z14CM                               
    REAL    only in ours      DEVC U_Z14CM                               
    REAL    only in ours      DEVC TC_Z16CM                              
    REAL    only in ours      DEVC W_Z16CM                               
    REAL    only in ours      DEVC U_Z16CM                               
    REAL    only in ours      DEVC TC_Z18CM                              
    REAL    only in ours      DEVC W_Z18CM                               
    REAL    only in ours      DEVC U_Z18CM                               
    REAL    only in ours      DEVC TC_Z20CM                              
    REAL    only in ours      DEVC W_Z20CM                               
    REAL    only in ours      DEVC U_Z20CM                               
    REAL    only in ours      DEVC TC_Z30CM                              
    REAL    only in ours      DEVC W_Z30CM                               
    REAL    only in ours      DEVC U_Z30CM                               
    benign  ours only         TIME                                       T_BEGIN=0
    benign  ours only         DUMP                                       SMOKE3D=True
    benign  ours only         MESH#1                                     ID=MESH
    benign  ours only         MISC                                       GVEC=0,0,-9.81
    benign  ours only         MISC                                       HUMIDITY=40
    benign  ours only         MISC                                       TMPA=20
    benign  ours only         MISC                                       TURBULENCE_MODEL=DEARDORFF
    benign  ours only         REAC#1 METHANOL                            EPUMO2=13100
    benign  ours only         REAC#1 METHANOL                            ID=METHANOL
    benign  ours only         SURF POOL                                  BACKING=VOID
    benign  ours only         SURF POOL                                  GEOMETRY=CARTESIAN
    benign  ours only         VENT OPEN MB ZMAX                          ID=OPEN_TOP
    benign  ours only         VENT OPEN MB YMIN                          ID=OPEN_YMIN
    benign  ours only         VENT OPEN MB YMAX                          ID=OPEN_YMAX
    benign  ours only         VENT OPEN MB XMIN                          ID=OPEN_XMIN
    benign  ours only         VENT OPEN MB XMAX                          ID=OPEN_XMAX
    benign  only in ours      RADI                                       
