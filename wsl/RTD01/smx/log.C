/*---------------------------------------------------------------------------*\
| =========                 |                                                 |
| \\      /  F ield         | OpenFOAM: The Open Source CFD Toolbox           |
|  \\    /   O peration     | Version:  2606                                  |
|   \\  /    A nd           | Website:  www.openfoam.com                      |
|    \\/     M anipulation  |                                                 |
\*---------------------------------------------------------------------------*/
Build  : _481094f-20260618 OPENFOAM=2606 version=2606
Arch   : "LSB;label=32;scalar=64"
Exec   : postProcess -func writeCellCentres -latestTime
Date   : Dec 14 2026
Time   : 16:28:03
Host   : markHanLaptop
PID    : 3055
I/O    : uncollated
Case   : /home/han123/Polymer-ReactorLab/RTD01/smx
nProcs : 1
trapFpe: Floating point exception trapping enabled (FOAM_SIGFPE).
memory pool : not available
fileModificationChecking : Monitoring run-time modified files using timeStampMaster (fileModificationSkew 5, maxFileModificationPolls 20)

--> FOAM Warning : allowSystemOperations : Allowing user-supplied system call operations.
                   This can be a security risk if running untrusted cases
                   through e.g. 'coded' on-the-fly-compilation functionality.

// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //
Create time

Create mesh for time = 102

Time = 102

Reading fields:

Executing functionObjects
writeCellCentres writeCellCentres write:
    writing cell-centres field C to 102
    Writing the x component field of the cell-centres Cx to 102
    Writing the y component field of the cell-centres Cy to 102
    Writing the z component field of the cell-centres Cz to 102

End

