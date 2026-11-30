
File {
 Grid= "n1_msh.tdr" Plot= "n21_des.tdr" Current= "n21_des.plt"
 Output= "n21_des.log" 
}
Electrode {
 { Name="source" Voltage=0.0 }
 { Name="drain" Voltage=(0 at 0, 10 at 1) }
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

Physics(RegionInterface="R.GateOx/R.Substrate") {
  Charge (Conc = 1.59e10)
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
    Transient (
         InitialTime=0 FinalTime=1
         InitialStep= 1e-06
         MinStep = 1e-14
         MaxStep = 0.5
         Increment=1.5 Decrement=2
         BreakCriteria { Current( Contact="drain" Absval=1e-4 ) }
 ) { Coupled { Poisson Electron Hole } }
}

