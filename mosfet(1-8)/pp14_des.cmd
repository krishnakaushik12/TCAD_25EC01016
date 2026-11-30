
File {
 Grid= "n1_msh.tdr" Plot= "n14_des.tdr" Current= "n14_des.plt"
 Output= "n14_des.log" 
}
Electrode {
 { Name="source" Voltage=0.0 }
 { Name="drain" Voltage=0.0 }
 { Name="gate" Voltage=0.0 }
}
Physics {
 AreaFactor = 1.0
 Fermi
 Mobility ( DopingDependence Enormal HighFieldSaturation( GradQuasiFermi ) )
 Recombination ( SRH( DopingDependence TempDependence ) 
 Auger 
 Avalanche( vanOverstraeten Eparallel )
 )
 EffectiveIntrinsicDensity( OldSlotboom )
}
Plot {
 eDensity hDensity eCurrent/Vector hCurrent/Vector
 ElectricField/Vector Potential SpaceCharge
 Doping DonorConcentration AcceptorConcentration
 eMobility eVelocity ConductionBandEnergy ValenceBandEnergy
 eAvalancheGeneration hAvalancheGeneration AvalancheGeneration
}


Math {
 Method = Super 
 NumberOfThreads = 4
 Derivatives 
 RelErrControl
 Digits = 6
 ErrRef(electron) = 1e8 
 ErrRef(hole) = 1e8
 Iterations = 25 
 NotDamped = 12
 CDensityMin = 1e-20 
 ExitOnFailure
}
Solve {
   Coupled( Iterations=1000 LineSearchDamping=1e-2 ) { Poisson }
   Coupled( Iterations=100 ) { Poisson Electron Hole }

   NewCurrentPrefix = "BV_"
   Quasistationary(
     InitialStep=1e-3 MinStep=1e-8 MaxStep=0.05
     Increment=1.3 Decrement=2
     Goal { Name="drain" Voltage=10 }
   ) {
     Coupled { Poisson Electron Hole }
   }
}

