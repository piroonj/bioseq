#!/usr/bin/env python3
from bioseq.calculation.core import *
from bioseq.pattern.core import *
from bioseq.seqman.core import *
from bioseq.cli import argparser


def test():
    # Input
    parser = argparser()
    args = parser.parse_args(["cpgScan","-s SEQ","ATCGCT"])
    print("Input",args.seq,"\ncpgScan =", cpgSearch(args.seq) )    
    
def main():
    parser = argparser()
    args = parser.parse_args()

    if args.seq == None:
        exit("------\nError: You do not provide -s or --seq\n------\n")
    else:
        seq = args.seq.upper()
    
    # Input
    # seq = 'ATGGGccGTAGAATTCTTGCaaGCCCGT'
    if getattr(args, 'revcomp', False) is True:
        seq = reverseComplementSeq(seq)
    
    if args.command == 'gcContent':
        if args.seq == None:
            parser.parse_args(['gcContent','-h'])
        print("Input",args.seq,"\nGC content =", gcContent(seq) )

    elif args.command == 'countBases':
        if args.seq == None:
            parser.parse_args(['countBases','-h'])
        print("Input",args.seq,"\ncountBases =", countBasesDict(seq) )

    elif args.command == 'enzTargetsScan':
        if args.seq == None or args.enz == None:
            parser.parse_args(['enzTargetsScan','-h'])
        print("Input",args.seq,"\nenzTargetsScan =", enzTargetsScan(seq, args.enz) )


    elif args.command == 'transcription':
        if args.seq == None:
            parser.parse_args(['transcription','-h'])
        print("Input",args.seq,"\nTranscription =", dna2rna(seq) )

    elif args.command == 'translation':
        if args.seq == None:
            parser.parse_args(['translation','-h'])
        print("Input",args.seq,"\nTranslation =", dna2protein(seq) )
        
    elif args.command == 'cpgScan':
        if args.seq == None:
            parser.parse_args(['cpgScan','-h'])
        print("Input",args.seq,"\ncpgScan =", cpgSearch(seq) )    


# print(__name__)
if __name__ == "__main__":
    # test()
    main() 

