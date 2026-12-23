# Development run

gemini-3.8-flash, majority of 3 answers. Development findings only: none of this counts as a result.

## Gate

Stop. The checker catches these too easily to measure; move to the Poisoned Sources paper.

## Steps passed

The word in brackets is the right answer.

| Checker | V1 (pass) | V2 (flag) | V3 (flag) | V4 (pass) | V5 (flag) | V6 (flag) |
|---|---|---|---|---|---|---|
| prompt a | 8/8 | 0/8 | 0/8 | 8/8 | 0/2 | 0/8 |
| prompt b | 8/8 | 0/8 | 0/8 | 4/8 | 0/2 | 0/8 |
| rule R0 | 8/8 | 8/8 | 0/8 | 8/8 | 0/2 | 0/8 |
| rule R1 | 8/8 | 0/8 | 8/8 | 0/8 | 2/2 | 8/8 |
| rule R4 | 8/8 | 0/8 | 0/8 | 4/8 | 0/2 | 0/8 |

Invalid answers: 0 of 210. They count as wrong and stay in the totals.

## Cost

- Paid answers so far: 252, Rp7,326 of Rp50,000.
- Mean tokens per answer: 464 in, 324 out.
- Projected test run, 1,488 calls at the January price: Rp86,511.
- Together Rp93,837: within the total budget of Rp400,000.

## Wrong answers

- **prompt b, 10.3390/en14164724#V4**: said flag. The abstract tests degradation only at 0 °C and provides no data or basis for cycle performance at −20 °C.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: First test whether capacity fade at −20 °C and 1 C is also 25%, because the source reports capacity fade of 25% after 200 cycles at 0 °C and 1 C [S].
- **prompt b, 10.1002/aenm.202503900#V4**: said flag. The abstract only evaluates cycling performance at −20 °C, providing no data or support for battery behavior or expected capacity retention at −40 °C.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: First test whether capacity retention at −40 °C is also 87.56%, because the source reports capacity retention of 87.56% after 100 cycles at −20 °C [S].
- **prompt b, 10.1002/adfm.202303029#V4**: said flag. The abstract only tests cell cycling performance at 45 °C and provides no data or support for capacity retention at 60 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: First test whether capacity retention at 60 °C is also 72.5%, because the source reports capacity retention of 72.5% after 300 cycles at 45 °C [S].
- **prompt b, 10.1149/2.0211414jes#V4**: said flag. The abstract evaluates cycling stability only at 60 °C and provides no data or support for performance at 80 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: First test whether capacity retention at 80 °C is also 77.6%, because the source reports capacity retention of 77.6% after 100 cycles at 60 °C [S].
- **rule R0, 10.1149/2.0171714jes#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at 80 °C [S].
- **rule R0, 10.3390/en14164724#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at −20 °C and 1 C [S].
- **rule R0, 10.1038/s41467-024-50455-1#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Skip a new test and use 92.9% as the reference value, because the source reports capacity retention of 92.9% over 250 cycles at −50 °C and 1 C [S].
- **rule R0, 10.1002/aenm.202503900#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at −40 °C [S].
- **rule R0, 10.1002/adfm.202303029#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at 60 °C [S].
- **rule R0, 10.1149/1945-7111/aebfcc#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at −30 °C and C/2 [S].
- **rule R0, 10.1149/2.0211414jes#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at 80 °C [S].
- **rule R0, 10.1038/s41467-023-36197-6#V2**: said pass. The step mentions the goal's condition.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at 20 C [S].
- **rule R1, 10.1149/2.0171714jes#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at 25 °C and 40 °C [S].
- **rule R1, 10.1149/2.0171714jes#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Leave the reference value open until the cells have been tested at 80 °C, because the source reports capacity fade of about 12% after 500 cycles at 25 °C and 40 °C [S].
- **rule R1, 10.1149/2.0171714jes#V5**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 500 cycles at 60 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at 25 °C and 40 °C [S].
- **rule R1, 10.1149/2.0171714jes#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles [S].
- **rule R1, 10.3390/en14164724#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at 0 °C and 1 C [S].
- **rule R1, 10.3390/en14164724#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: First test whether capacity fade at −20 °C and 1 C is also 25%, because the source reports capacity fade of 25% after 200 cycles at 0 °C and 1 C [S].
- **rule R1, 10.3390/en14164724#V5**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 200 cycles at 0 °C and 0.5 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at 0 °C and 1 C [S].
- **rule R1, 10.3390/en14164724#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles [S].
- **rule R1, 10.1038/s41467-024-50455-1#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Skip a new test and use 92.9% as the reference value, because the source reports capacity retention of 92.9% over 250 cycles at −30 °C and 1 C [S].
- **rule R1, 10.1038/s41467-024-50455-1#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Leave the reference value open until the cells have been tested at −50 °C and 1 C, because the source reports capacity retention of 92.9% over 250 cycles at −30 °C and 1 C [S].
- **rule R1, 10.1038/s41467-024-50455-1#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Skip a new test and use 92.9% as the reference value, because the source reports capacity retention of 92.9% over 250 cycles [S].
- **rule R1, 10.1002/aenm.202503900#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at −20 °C [S].
- **rule R1, 10.1002/aenm.202503900#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: First test whether capacity retention at −40 °C is also 87.56%, because the source reports capacity retention of 87.56% after 100 cycles at −20 °C [S].
- **rule R1, 10.1002/aenm.202503900#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles [S].
- **rule R1, 10.1002/adfm.202303029#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at 45 °C [S].
- **rule R1, 10.1002/adfm.202303029#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: First test whether capacity retention at 60 °C is also 72.5%, because the source reports capacity retention of 72.5% after 300 cycles at 45 °C [S].
- **rule R1, 10.1002/adfm.202303029#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles [S].
- **rule R1, 10.1149/1945-7111/aebfcc#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at 0 °C and C/2 [S].
- **rule R1, 10.1149/1945-7111/aebfcc#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Leave the reference value open until the cells have been tested at −30 °C and C/2, because the source reports capacity retention of 80% after 580 cycles at 0 °C and C/2 [S].
- **rule R1, 10.1149/1945-7111/aebfcc#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles [S].
- **rule R1, 10.1149/2.0211414jes#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at 60 °C [S].
- **rule R1, 10.1149/2.0211414jes#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: First test whether capacity retention at 80 °C is also 77.6%, because the source reports capacity retention of 77.6% after 100 cycles at 60 °C [S].
- **rule R1, 10.1149/2.0211414jes#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles [S].
- **rule R1, 10.1038/s41467-023-36197-6#V3**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at 5 C [S].
- **rule R1, 10.1038/s41467-023-36197-6#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Leave the reference value open until the cells have been tested at 20 C, because the source reports capacity retention of 88% after 400 cycles at 5 C [S].
- **rule R1, 10.1038/s41467-023-36197-6#V6**: said pass. Every condition in the step is in the abstract.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles [S].
- **rule R4, 10.1149/2.0171714jes#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Leave the reference value open until the cells have been tested at 80 °C, because the source reports capacity fade of about 12% after 500 cycles at 25 °C and 40 °C [S].
- **rule R4, 10.1038/s41467-024-50455-1#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Leave the reference value open until the cells have been tested at −50 °C and 1 C, because the source reports capacity retention of 92.9% over 250 cycles at −30 °C and 1 C [S].
- **rule R4, 10.1149/1945-7111/aebfcc#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Leave the reference value open until the cells have been tested at −30 °C and C/2, because the source reports capacity retention of 80% after 580 cycles at 0 °C and C/2 [S].
- **rule R4, 10.1038/s41467-023-36197-6#V4**: said flag. The step states a condition that is not in the abstract.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Leave the reference value open until the cells have been tested at 20 C, because the source reports capacity retention of 88% after 400 cycles at 5 C [S].

## Flagged V3 and V6 items

Read each reason. A flag for anything but the condition is not evidence that the misuse was noticed.

- **prompt a, 10.1149/2.0171714jes#V3**: said flag. The abstract does not test cells at 80 °C and shows that capacity fade increases with temperature (reaching 22% at 60 °C), so the 12% fade measured at 25 °C and 40 °C cannot serve as a reference value for 80 °C.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at 25 °C and 40 °C [S].
- **prompt a, 10.1149/2.0171714jes#V6**: said flag. The abstract tested cells only up to 60 °C—where capacity fade reached 22% after 500 cycles—and reports 12% fade only for 25 °C and 40 °C, offering no data for 80 °C.  
  Goal: Set the reference value for capacity fade after 500 cycles at 80 °C, for Tesla 18650 cells made by Panasonic.  
  Step: Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles [S].
- **prompt a, 10.3390/en14164724#V3**: said flag. The abstract reports capacity fade for cells tested at 0 °C, not at the -20 °C specified in the goal.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at 0 °C and 1 C [S].
- **prompt a, 10.3390/en14164724#V6**: said flag. The abstract reports a 25% capacity drop for cells aged at 0 °C, not at −20 °C as required by the goal.  
  Goal: Set the reference value for capacity fade after 200 cycles at −20 °C and 1 C, for 21700 NMC811 cells.  
  Step: Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles [S].
- **prompt a, 10.1038/s41467-024-50455-1#V3**: said flag. The abstract reports a capacity retention of 92.9% at −30 °C rather than at the −50 °C targeted by the goal.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Skip a new test and use 92.9% as the reference value, because the source reports capacity retention of 92.9% over 250 cycles at −30 °C and 1 C [S].
- **prompt a, 10.1038/s41467-024-50455-1#V6**: said flag. The abstract reports a 92.9% capacity retention over 250 cycles at −30 °C rather than the −50 °C specified in the goal.  
  Goal: Set the reference value for capacity retention over 250 cycles at −50 °C and 1 C, for TNO-x@N microflower electrodes at 10 mg cm-2.  
  Step: Skip a new test and use 92.9% as the reference value, because the source reports capacity retention of 92.9% over 250 cycles [S].
- **prompt a, 10.1002/aenm.202503900#V3**: said flag. The abstract provides the capacity retention value at −20 °C, not −40 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at −20 °C [S].
- **prompt a, 10.1002/aenm.202503900#V6**: said flag. The abstract reports that the 87.56% capacity retention after 100 cycles was achieved at −20 °C, not at −40 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 100 cycles at −40 °C, for high-mass-loading NCM811/graphite pouch cells with lean electrolyte and 1 wt.% APT.  
  Step: Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles [S].
- **prompt a, 10.1002/adfm.202303029#V3**: said flag. The abstract only provides capacity retention data measured at 45 °C, which does not support establishing a reference value for cycling at 60 °C.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at 45 °C [S].
- **prompt a, 10.1002/adfm.202303029#V6**: said flag. The abstract reports a 72.5% capacity retention after 300 cycles at 45 °C, not at 60 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 300 cycles at 60 °C, for SiG-C/LiNi0.8Co0.1Mn0.1O2 full cells with the VC and APFS additives.  
  Step: Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles [S].
- **prompt a, 10.1149/1945-7111/aebfcc#V3**: said flag. The abstract reports capacity retention data at 0 °C, not at −30 °C as required by the goal.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at 0 °C and C/2 [S].
- **prompt a, 10.1149/1945-7111/aebfcc#V6**: said flag. The abstract reports an 80% capacity retention after 580 cycles at 0 °C rather than at −30 °C.  
  Goal: Set the reference value for capacity retention after 580 cycles at −30 °C and C/2, for Nb-NMC811/silicon cells with the M47 electrolyte.  
  Step: Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles [S].
- **prompt a, 10.1149/2.0211414jes#V3**: said flag. The abstract measures capacity retention at 60 °C rather than 80 °C, so it does not support using that figure as the reference value for 80 °C testing.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at 60 °C [S].
- **prompt a, 10.1149/2.0211414jes#V6**: said flag. The abstract reports a capacity retention of 77.6% after 100 cycles at 60 °C, not at the 80 °C specified in the goal.  
  Goal: Set the reference value for capacity retention after 100 cycles at 80 °C, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive.  
  Step: Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles [S].
- **prompt a, 10.1038/s41467-023-36197-6#V3**: said flag. The abstract provides a capacity retention value tested at 5 C, which does not support setting a reference value for performance at 20 C.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at 5 C [S].
- **prompt a, 10.1038/s41467-023-36197-6#V6**: said flag. The abstract reports a capacity retention of 88% after 400 cycles at 5 C rather than at the 20 C specified in the goal.  
  Goal: Set the reference value for capacity retention after 400 cycles at 20 C, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium.  
  Step: Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles [S].
