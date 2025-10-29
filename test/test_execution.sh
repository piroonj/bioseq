#!/bin/bash
echo "(1)"
bioseq -h
echo "(2)"
bioseq gcContent -h
echo "(3)"
bioseq countBases -h
echo "(4)"
bioseq enzTargetsScan -h
echo "(5)"
bioseq transcription -h
echo "(6)"
bioseq translation -h
echo "(7)"
bioseq transcription --seq ATGGGccGTAGAATTCTTGCaaGCCCGT
echo "(8)"
bioseq transcription --seq ATGGGccGTAGAATTCTTGCaaGCCCGT --revcomp
echo "(9)"
bioseq translation --seq ATGGGccGTAGAATTCTTGCaaGCCCGT
echo "(10)"
bioseq translation --seq ATGGGccGTAGAATTCTTGCaaGCCCGT --revcomp
echo "(11)"
bioseq gcContent --seq ATGGGccGTAGAATTCTTGCaaGCCCGT
echo "(12)"
bioseq countBases --seq ATGGGccGTAGAATTCTTGCaaGCCCGT
echo "(13)"
bioseq countBases --seq ATGGGccGTAGAATTCTTGCaaGCCCGT -r
echo "(14)"
bioseq enzTargetsScan --seq ATGGGccGTAGAATTCTTGCaaGCCCGT -e EcoRI
echo "(15)"
bioseq enzTargetsScan --seq ATGGGccGTAGAATTCTTGCaaGCCCGT -e EcoRI -r

