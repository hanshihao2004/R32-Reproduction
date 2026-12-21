from pathlib import Path
import sys
root=Path(sys.argv[1])
assert 'Mesh OK' in (root/'log.check').read_text()
(root/'0').mkdir()
def put(name,s,cls='dictionary'):
 p=root/name
 p.write_text('FoamFile { version 2.0; format ascii; class '+cls+'; object '+p.name+'; }\n'+s+'\n')
q=(17.56 if root.name.startswith('empty') else 12.21)/6e7
put('0/U','''dimensions [0 1 -1 0 0 0 0];
internalField uniform (0 0 0);
boundaryField {
 inlet {type flowRateInletVelocity; volumetricFlowRate constant %s; value uniform (0 0 0);}
 outlet {type zeroGradient;}
 walls {type noSlip;}
}'''%q,'volVectorField')
put('0/p','''dimensions [0 2 -2 0 0 0 0];
internalField uniform 0;
boundaryField {
 inlet {type zeroGradient;}
 outlet {type fixedValue; value uniform 0;}
 walls {type zeroGradient;}
}''','volScalarField')
put('constant/transportProperties','transportModel Newtonian; nu 1.004e-6;')
put('constant/turbulenceProperties','simulationType laminar;')
put('system/controlDict','''application simpleFoam;
startFrom startTime; startTime 0; stopAt endTime; endTime 1200; deltaT 1;
writeControl timeStep; writeInterval 200; purgeWrite 2;
writeFormat binary; writePrecision 14; writeCompression off; runTimeModifiable true;''')
put('system/fvSchemes','''ddtSchemes {default steadyState;}
gradSchemes {default Gauss linear;}
divSchemes {default none; div(phi,U) bounded Gauss linearUpwind grad(U); div((nuEff*dev2(T(grad(U))))) Gauss linear;}
laplacianSchemes {default Gauss linear corrected;}
interpolationSchemes {default linear;}
snGradSchemes {default corrected;}
wallDist {method meshWave;}''')
put('system/fvSolution','''solvers {
 p {solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.03; nFinestSweeps 2;}
 U {solver smoothSolver; smoother symGaussSeidel; tolerance 1e-11; relTol 0.05;}
}
SIMPLE {nNonOrthogonalCorrectors 0; residualControl {p 2e-7; U 2e-7;}}
relaxationFactors {fields {p 0.2;} equations {U 0.86;}}''')
put('system/decomposeParDict','numberOfSubdomains 10; method scotch;')
