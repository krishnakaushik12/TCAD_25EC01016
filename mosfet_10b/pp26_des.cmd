File {
 Grid= "n1_msh.tdr" Plot= "n26_des.tdr" Current= "n26_des.plt"
 Output= "n26_des.log" 
}

Electrode {
 { Name="source" Voltage=0.0 }
 { Name="drain" Voltage=0.0}
 { Name="gate" Voltage=0.0}
}

Physics {
 AreaFactor = 1.0
 Fermi
 Mobility ( DopingDependence Enormal HighFieldSaturation( GradQuasiFermi ) )
 Recombination ( SRH( DopingDependence TempDependence ) Auger )
 EffectiveIntrinsicDensity( OldSlotboom )
}

Physics(RegionInterface="R.GateOx/R.Substrate") {
  Charge (Conc = 1.59e10)
}

Plot {
 eDensity 
 hDensity 
 eCurrent/Vector 
 hCurrent/Vector
 ElectricField/Vector 
 Potential SpaceCharge
 Doping 
 DonorConcentration 
 AcceptorConcentration
 eMobility 
 eVelocity 
 ConductionBandEnergy 
 ValenceBandEnergy
}
Math {
 Method = Super 
 NumberOfThreads = 4
 Extrapolate 
 Derivatives 
 RelErrControl
 Digits = 6 
 ErrRef(electron) = 1e8 
 ErrRef(hole) = 1e8
 Iterations = 15 
 NotDamped = 8
 CDensityMin = 1e-20 
 ExitOnFailure
}
Solve {
   Coupled( Iterations=1000 LineSearchDamping=1e-2 ) { Poisson }
   Coupled( Iterations=100 ) { Poisson Electron Hole }


   Quasistationary(
        InitialStep=1e-3 MinStep=1e-6 MaxStep=0.05
        Increment=1.5 Decrement=2
        Goal { Name="gate" Voltage=1.5 }
     ) { Coupled { Poisson Electron Hole } }
     
   NewCurrentPrefix = "IdVd_"
   Quasistationary(
        InitialStep=0.01 MinStep=1e-5 MaxStep=0.05
        Increment=1.3 Decrement=2
        Goal { Name="drain" Voltage=0.4 }
   ) { Coupled { Poisson Electron Hole } }
}   


