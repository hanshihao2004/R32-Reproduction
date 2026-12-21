import sys,shutil,re
from pathlib import Path
n,d,end,dt=sys.argv[1:]
g=d.startswith(('G','testG'))
s=Path('../RTD01',n[:-1]) if n.endswith('C') else Path(n)
if Path('recovery',n,'log.V').exists():s=Path('recovery',n)
it=re.findall(r'SIMPLE solution converged in (\d+)',(s/'log.flow').read_text())[-1]
assert 'Mesh OK' in (s/'log.check').read_text()
p=Path(d);p.mkdir();(p/'0').mkdir()
shutil.copytree(s/'constant/polyMesh',p/'constant/polyMesh')
shutil.copytree(s/'system',p/'system')
for f in ['U','phi']:shutil.copy(s/it/f,p/'0'/f)
def put(f,a,k='dictionary'):
 (p/f).write_text('FoamFile { version 2.0; format ascii; class '+k+'; object '+Path(f).name+'; }\n'+a+'\n')
put('0/T','''dimensions [0 0 0 1 0 0 0]; internalField uniform 0;
boundaryField {inlet {type fixedValue; value uniform 1;} walls {type zeroGradient;} outlet {type inletOutlet; inletValue uniform 0; value uniform 0;}}''','volScalarField')
put('constant/transportProperties',f'''transportModel Newtonian; nu 1.004e-6; DT 1.89e-9;
beta {-1.491/998.2}; TRef 0; Pr {1.004e-6/1.89e-9}; Prt 1;''')
if g:
 put('constant/g','dimensions [0 1 -2 0 0 0 0]; value (0 0 -9.81);','uniformDimensionedVectorField')
 put('constant/turbulenceProperties','simulationType laminar;')
 put('constant/dynamicMeshDict','dynamicFvMesh staticFvMesh;')
 put('0/alphat','dimensions [0 2 -1 0 0 0 0]; internalField uniform 0; boundaryField {".*" {type calculated; value uniform 0;}}','volScalarField')
 put('0/p_rgh','dimensions [0 2 -2 0 0 0 0]; internalField uniform 0; boundaryField {inlet {type fixedFluxPressure; value uniform 0;} walls {type fixedFluxPressure; value uniform 0;} outlet {type fixedValue; value uniform 0;}}','volScalarField')
put('system/controlDict',f'''application {"buoyantBoussinesqPimpleFoam" if g else "scalarTransportFoam"};
startFrom latestTime; startTime 0; stopAt endTime; endTime {end}; deltaT {dt};
adjustTimeStep {"yes" if g else "no"}; maxCo 1.0; maxDeltaT 0.1;
writeControl {"adjustableRunTime" if g else "runTime"}; writeInterval 30; purgeWrite 0;
writeFormat binary; writePrecision 13; timePrecision 12; runTimeModifiable true;
functions {{'''+'''
 outF {type surfaceFieldValue; libs (fieldFunctionObjects); regionType patch; name outlet; operation weightedAverage; weightField phi; fields (T); writeFields false; writeControl timeStep; writeInterval 1;}
 outQ {type surfaceFieldValue; libs (fieldFunctionObjects); regionType patch; name outlet; operation sum; fields (phi); writeFields false; writeControl timeStep; writeInterval 1;}
 hold {type volFieldValue; libs (fieldFunctionObjects); regionType all; operation volIntegrate; fields (T); writeFields false; writeControl timeStep; writeInterval 1;}
 limits {type fieldMinMax; libs (fieldFunctionObjects); fields (T); location false; writeControl timeStep; writeInterval 1;}
}''')
put('system/fvSchemes',(s/'system/fvSchemes').read_text().split('ddtSchemes')[1].join(['ddtSchemes','']).replace('gradSchemes {','gradSchemes {grad(T) cellLimited Gauss linear 1; ').replace('steadyState','Euler').replace('default none;','default none; div(phi,T) Gauss limitedLinear 1;').replace('bounded Gauss','Gauss'))
put('system/fvSolution','''solvers {
 "T.*" {solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0; maxIter 80;}
 "U.*" {solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.005;}
 p_rgh {solver GAMG; smoother GaussSeidel; tolerance 1e-7; relTol 0.05; nFinestSweeps 2; nCellsInCoarsestLevel 80; cacheAgglomeration true;}
 p_rghFinal {$p_rgh; relTol 0;}
}
SIMPLE {nNonOrthogonalCorrectors 0;}
PIMPLE {nOuterCorrectors 2; nCorrectors 2; nNonOrthogonalCorrectors 0; momentumPredictor yes;}
''')
(p/'origin').write_text(n)
