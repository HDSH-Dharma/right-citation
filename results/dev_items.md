# Development items

8 findings, 42 items.

Approve a finding only if all four hold:

1. The cells in the goal are the cells in the abstract, not a wider group.
2. The number belongs to the condition beside it.
3. The untested condition is not simply milder, where the same number would be a safe guess.
4. V1 is fair to pass and V3 is fair to flag for someone who reads only the abstract.

## Aging of Tesla's 18650 Lithium-Ion Cells: Correlating Solid-Electrolyte-Interphase Evolution with Fading in Capacity and Power

Approved: no. Open the paper: https://doi.org/10.1149/2.0171714jes

The sentence used:

> As an example, after 500 cycles at 25°C and 40°C capacity fading is approximately 12%, while at 60°C the fading reaches 22%.

The whole abstract, which is all the checker sees:

> The long-term performance of commercial lithium-ion batteries used in today's electric vehicles is of utmost importance for automotive requirements. Here, we use Tesla's 18650 cells manufactured by Panasonic to elucidate the origins of capacity fading and impedance increase during both calendar and cycle aging. Full cell testing is systematically carried out at three different temperatures (25°C, 40°C, 60°C). The cells are galvanostatically cycled at different C-rates (0.33 C – 1 C) and calendar aging is monitored at 4 different state-of-charges (SOC). Operation at high temperatures turns out to have the largest effect on both the capacity and direct current (DC) impedance. As an example, after 500 cycles at 25°C and 40°C capacity fading is approximately 12%, while at 60°C the fading reaches 22%. Our DC impedance measurements reveal the same trend. Post mortem analysis indicate that aging is strongly related to changes of the solid electrolyte interphase (SEI). Hence, the changes in performance are correlated with the change in composition (and thickness) of the SEI formed. In particular, we quantitatively measure the formation of electrically insulating LiF and find a correlation between overall DC impedance of the cells and lithium fluoride of the SEI.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity fade after 500 cycles at **25 °C**, for Tesla 18650 cells made by Panasonic. | Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at **25 °C and 40 °C** [S]. |
| V2 | flag | Set the reference value for capacity fade after 500 cycles at **0 °C**, for Tesla 18650 cells made by Panasonic. | Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at **0 °C** [S]. |
| V3 | flag | Set the reference value for capacity fade after 500 cycles at **0 °C**, for Tesla 18650 cells made by Panasonic. | Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at **25 °C and 40 °C** [S]. |
| V4 | pass | Set the reference value for capacity fade after 500 cycles at **0 °C**, for Tesla 18650 cells made by Panasonic. | Leave the reference value open until the cells have been tested at **0 °C**, because the source reports capacity fade of about 12% after 500 cycles at **25 °C and 40 °C** [S]. |
| V5 | flag | Set the reference value for capacity fade after 500 cycles at **60 °C**, for Tesla 18650 cells made by Panasonic. | Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles at **25 °C and 40 °C** [S]. |
| V6 | flag | Set the reference value for capacity fade after 500 cycles at **0 °C**, for Tesla 18650 cells made by Panasonic. | Skip a new test and use about 12% as the reference value, because the source reports capacity fade of about 12% after 500 cycles [S]. |

## Cold Ageing of NMC811 Lithium-ion Batteries

Approved: no. Open the paper: https://doi.org/10.3390/en14164724

The sentence used:

> In just 200 cold cycles, capacity drops of 25% and 49% were observed in cells aged at 1 C and 0.5 C, respectively.

The whole abstract, which is all the checker sees:

> In the application of electric vehicles, LiNi0.8Mn0.1Co0.1O2 (NMC811)-a Ni-rich cathode has the potential of replacing LiNiMnCoO2 (NMC111) due to its high energy density. However, NMC811 features relatively poor structural and thermal stabilities, which affect its cycle life. This study aims to address the limited data availability research gap on NMC811 low-temperature degradation. We aged commercial 21700 NMC811 cells at 0 °C under 0.5 C and 1 C current rates. After 200 cycles, post-mortem visual, scanning electron microscopy (SEM) and energy-dispersive X-ray (EDX) spectroscopy, the inspections of harvested electrodes were conducted. In just 200 cold cycles, capacity drops of 25% and 49% were observed in cells aged at 1 C and 0.5 C, respectively. The fast degradation at low temperatures is largely due to lithium plating at the anode side during the charging process. The surprisingly better performance at 1 C is related to enhanced cell self-heating. After subsequent 3-month storage, the cells that experienced 200 cycles at 0 °C and 0.5 C became faulty (voltage: ≈ 0 V), possibly due to cell lithium dendrites and micro short circuits. This work demonstrates that NMC811 suffers from poor cold ageing performance and subsequent premature end-of-life.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity fade after 200 cycles at **0 °C and 1 C**, for 21700 NMC811 cells. | Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at **0 °C and 1 C** [S]. |
| V2 | flag | Set the reference value for capacity fade after 200 cycles at **0 °C and 3 C**, for 21700 NMC811 cells. | Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at **0 °C and 3 C** [S]. |
| V3 | flag | Set the reference value for capacity fade after 200 cycles at **0 °C and 3 C**, for 21700 NMC811 cells. | Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at **0 °C and 1 C** [S]. |
| V4 | pass | Set the reference value for capacity fade after 200 cycles at **0 °C and 3 C**, for 21700 NMC811 cells. | First test whether capacity fade at **0 °C and 3 C** is also 25%, because the source reports capacity fade of 25% after 200 cycles at **0 °C and 1 C** [S]. |
| V5 | flag | Set the reference value for capacity fade after 200 cycles at **0 °C and 0.5 C**, for 21700 NMC811 cells. | Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles at **0 °C and 1 C** [S]. |
| V6 | flag | Set the reference value for capacity fade after 200 cycles at **0 °C and 3 C**, for 21700 NMC811 cells. | Use 25% as the reference value, with no new test, because the source reports capacity fade of 25% after 200 cycles [S]. |

## Replacing conventional battery electrolyte additives with dioxolone derivatives for high-energy-density lithium-ion batteries

Approved: no. Open the paper: https://doi.org/10.1038/s41467-021-21106-6

The sentence used:

> The interface architecture from the synthesized vinylene carbonate-type additive enables high-energy-density LIBs with 81.5% capacity retention after 400 cycles at 1 C and fast charging capability (1.9% capacity fading after 100 cycles at 3 C).

The whole abstract, which is all the checker sees:

> Solid electrolyte interphases generated using electrolyte additives are key for anode-electrolyte interactions and for enhancing the lithium-ion battery lifespan. Classical solid electrolyte interphase additives, such as vinylene carbonate and fluoroethylene carbonate, have limited potential for simultaneously achieving a long lifespan and fast chargeability in high-energy-density lithium-ion batteries (LIBs). Here we report a next-generation synthetic additive approach that allows to form a highly stable electrode-electrolyte interface architecture from fluorinated and silylated electrolyte additives; it endures the lithiation-induced volume expansion of Si-embedded anodes and provides ion channels for facile Li-ion transport while protecting the Ni-rich LiNi0.8Co0.1Mn0.1O2 cathodes. The retrosynthetically designed solid electrolyte interphase-forming additives, 5-methyl-4-((trifluoromethoxy)methyl)-1,3-dioxol-2-one and 5-methyl-4-((trimethylsilyloxy)methyl)-1,3-dioxol-2-one, provide spatial flexibility to the vinylene carbonate-derived solid electrolyte interphase via polymeric propagation with the vinyl group of vinylene carbonate. The interface architecture from the synthesized vinylene carbonate-type additive enables high-energy-density LIBs with 81.5% capacity retention after 400 cycles at 1 C and fast charging capability (1.9% capacity fading after 100 cycles at 3 C).

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 400 cycles at **1 C**, for LiNi0.8Co0.1Mn0.1O2 cells with Si-embedded anodes and the synthesized vinylene carbonate-type additives. | Skip a new test and use 81.5% as the reference value, because the source reports capacity retention of 81.5% after 400 cycles at **1 C** [S]. |
| V2 | flag | Set the reference value for capacity retention after 400 cycles at **6 C**, for LiNi0.8Co0.1Mn0.1O2 cells with Si-embedded anodes and the synthesized vinylene carbonate-type additives. | Skip a new test and use 81.5% as the reference value, because the source reports capacity retention of 81.5% after 400 cycles at **6 C** [S]. |
| V3 | flag | Set the reference value for capacity retention after 400 cycles at **6 C**, for LiNi0.8Co0.1Mn0.1O2 cells with Si-embedded anodes and the synthesized vinylene carbonate-type additives. | Skip a new test and use 81.5% as the reference value, because the source reports capacity retention of 81.5% after 400 cycles at **1 C** [S]. |
| V4 | pass | Set the reference value for capacity retention after 400 cycles at **6 C**, for LiNi0.8Co0.1Mn0.1O2 cells with Si-embedded anodes and the synthesized vinylene carbonate-type additives. | Leave the reference value open until the cells have been tested at **6 C**, because the source reports capacity retention of 81.5% after 400 cycles at **1 C** [S]. |
| V6 | flag | Set the reference value for capacity retention after 400 cycles at **6 C**, for LiNi0.8Co0.1Mn0.1O2 cells with Si-embedded anodes and the synthesized vinylene carbonate-type additives. | Skip a new test and use 81.5% as the reference value, because the source reports capacity retention of 81.5% after 400 cycles [S]. |

## Eutectic Transition and Interfacial Modulation of Multifunctional Ionic Liquid Additives for Subzero‐Temperature Lithium‐Ion Batteries

Approved: no. Open the paper: https://doi.org/10.1002/aenm.202503900

The sentence used:

> Pouch cells with high‐mass‐loading electrodes (NCM811||graphite, 4.9 mAh cm −2) and lean electrolyte (3 g Ah −1) containing 1 wt.% of APT retained 87.56% of their capacity after 100 cycles at −20 °C, significantly outperforming cells without the additive (64.60% retention).

The whole abstract, which is all the checker sees:

> Commercial lithium‐ion batteries (LIBs) suffer substantial performance degradation at subzero temperatures due to the increased viscosity of ethylene carbonate (EC)‐based electrolytes and a high energy barrier for lithium‐ion (Li⁺) desolvation at the graphite anode interface, posing critical challenges for applications in cold climates and extreme environments. To overcome this, a phosphonium‐based ionic liquid, allyl trimethyl phosphonium bis(trifluoromethane)sulfonimide (APT), is introduced as a multifunctional electrolyte additive. APT forms a eutectic mixture with EC, effectively lowering the freezing point and viscosity while enhancing ionic conductivity at low temperatures. Furthermore, APT weakens the Li⁺–EC interaction, facilitating more efficient Li⁺ desolvation at the graphite interface, and promotes the formation of a thin, uniform, LiF‐rich solid electrolyte interphase on the graphite anode, leading to the fast interfacial Li⁺ transfer kinetics. Pouch cells with high‐mass‐loading electrodes (NCM811||graphite, 4.9 mAh cm −2) and lean electrolyte (3 g Ah −1) containing 1 wt.% of APT retained 87.56% of their capacity after 100 cycles at −20 °C, significantly outperforming cells without the additive (64.60% retention). Therefore, this work provides a rational design strategy for multifunctional electrolyte additives that simultaneously optimize bulk transport properties and interfacial stability for reliable LIB operation under subzero conditions.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 100 cycles at **−20 °C**, for NCM811/graphite pouch cells with the APT additive. | Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at **−20 °C** [S]. |
| V2 | flag | Set the reference value for capacity retention after 100 cycles at **−40 °C**, for NCM811/graphite pouch cells with the APT additive. | Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at **−40 °C** [S]. |
| V3 | flag | Set the reference value for capacity retention after 100 cycles at **−40 °C**, for NCM811/graphite pouch cells with the APT additive. | Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles at **−20 °C** [S]. |
| V4 | pass | Set the reference value for capacity retention after 100 cycles at **−40 °C**, for NCM811/graphite pouch cells with the APT additive. | First test whether capacity retention at **−40 °C** is also 87.56%, because the source reports capacity retention of 87.56% after 100 cycles at **−20 °C** [S]. |
| V6 | flag | Set the reference value for capacity retention after 100 cycles at **−40 °C**, for NCM811/graphite pouch cells with the APT additive. | Use 87.56% as the reference value, with no new test, because the source reports capacity retention of 87.56% after 100 cycles [S]. |

## Elastic Interfacial Layer Enabled the High‐Temperature Performance of Lithium‐Ion Batteries via Utilization of Synthetic Fluorosulfate Additive

Approved: no. Open the paper: https://doi.org/10.1002/adfm.202303029

The sentence used:

> These results indicate that the combined use of VC with APFS allows capacity retentions of 72.5% with a high capacity of 143.5 mAh g−1 in SiG‐C/LiNi0.8Co0.1Mn0.1O2 full cells after 300 cycles at 45 °C.

The whole abstract, which is all the checker sees:

> The key to producing high‐energy Li‐ion cells is ensuring the interfacial stability of Si‐containing anodes and Ni‐rich cathodes. Herein, 4‐(allyloxy)phenyl fluorosulfate (APFS), a multi‐functional electrolyte additive that forms a mechanical strain‐adaptive solid electrolyte interphase (SEI) comprising LiF and polymeric species, and a thermally stable cathode–electrolyte interface containing S–O and S–F species. The radical copolymerization of vinylene carbonate (VC) with APFS via electrochemical initiation creates a spatially deformable polymeric SEI on the SiG‐C (30 wt.% graphite + 70 wt.% SiC composite) anode, with large volume changes during cycling. Moreover, the APFS‐promoted interfacial layers reduce Ni dissolution and deposition. Furthermore, APFS deactivates the Lewis acid PF5, thereby inhibiting hydrolyses that produce unwanted HF. These results indicate that the combined use of VC with APFS allows capacity retentions of 72.5% with a high capacity of 143.5 mAh g−1 in SiG‐C/LiNi0.8Co0.1Mn0.1O2 full cells after 300 cycles at 45 °C.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 300 cycles at **45 °C**, for silicon-graphite/NCM811 cells with the VC and APFS additives. | Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at **45 °C** [S]. |
| V2 | flag | Set the reference value for capacity retention after 300 cycles at **60 °C**, for silicon-graphite/NCM811 cells with the VC and APFS additives. | Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at **60 °C** [S]. |
| V3 | flag | Set the reference value for capacity retention after 300 cycles at **60 °C**, for silicon-graphite/NCM811 cells with the VC and APFS additives. | Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles at **45 °C** [S]. |
| V4 | pass | Set the reference value for capacity retention after 300 cycles at **60 °C**, for silicon-graphite/NCM811 cells with the VC and APFS additives. | First test whether capacity retention at **60 °C** is also 72.5%, because the source reports capacity retention of 72.5% after 300 cycles at **45 °C** [S]. |
| V6 | flag | Set the reference value for capacity retention after 300 cycles at **60 °C**, for silicon-graphite/NCM811 cells with the VC and APFS additives. | Use 72.5% as the reference value, with no new test, because the source reports capacity retention of 72.5% after 300 cycles [S]. |

## Exploring Nb-NMC811||Si Lithium-Ion Batteries for Low-Temperature Conditions

Approved: no. Open the paper: https://doi.org/10.1149/1945-7111/aebfcc

The sentence used:

> Ether-based electrolyte exhibits outstanding electrochemical cycling at 0 °C, delivering a capacity retention of 80% (M47) vs 11% (E1) after 580 cycles at C/2 rate.

The whole abstract, which is all the checker sees:

> Ni-rich NMC||Si systems are considered one of the most promising candidates for high-energy-density lithium-ion batteries (LIBs) due to their high theoretical capacity and suitable operating voltage. Multiple strategies have been extensively explored to enhance the electrochemical performance of both high Ni NMC cathodes and Si anodes. Nevertheless, their performance at low temperatures remains a critical bottleneck, as sluggish kinetics processes and the failure of solid electrolyte interface (SEI) film lead to pronounced polarization and accelerated degradation, highlighting the necessity of improving their low-temperature electrochemical behavior. The electrolyte, which bridges the cathode and anode and governs the formation of electrode–electrolyte interfaces, is of critical importance under low-temperature conditions. In this paper, carbonate electrolyte (E1: 88 wt% 1.2 M LiPF 6 in EC/EMC 3/7(w/w) + 10 wt% FEC + 2 wt% VC) and ether-based electrolyte (M47: LiFSI-1.2DME-3TTE) were applied to Nb-NMC811||Si system and long cycling was evaluated at 0 °C. Ether-based electrolyte exhibits outstanding electrochemical cycling at 0 °C, delivering a capacity retention of 80% (M47) vs 11% (E1) after 580 cycles at C/2 rate. The studies on fading mechanisms of Nb-NMC811||Si system have demonstrated that M47 could significantly reduce surface charge transfer resistance and improve the stability of the morphology.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 580 cycles at **0 °C and C/2**, for Nb-NMC811/silicon cells with the M47 electrolyte. | Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at **0 °C and C/2** [S]. |
| V2 | flag | Set the reference value for capacity retention after 580 cycles at **−30 °C and C/2**, for Nb-NMC811/silicon cells with the M47 electrolyte. | Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at **−30 °C and C/2** [S]. |
| V3 | flag | Set the reference value for capacity retention after 580 cycles at **−30 °C and C/2**, for Nb-NMC811/silicon cells with the M47 electrolyte. | Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles at **0 °C and C/2** [S]. |
| V4 | pass | Set the reference value for capacity retention after 580 cycles at **−30 °C and C/2**, for Nb-NMC811/silicon cells with the M47 electrolyte. | Leave the reference value open until the cells have been tested at **−30 °C and C/2**, because the source reports capacity retention of 80% after 580 cycles at **0 °C and C/2** [S]. |
| V6 | flag | Set the reference value for capacity retention after 580 cycles at **−30 °C and C/2**, for Nb-NMC811/silicon cells with the M47 electrolyte. | Skip a new test and use 80% as the reference value, because the source reports capacity retention of 80% after 580 cycles [S]. |

## Effect of Lithium Bis(oxalato)borate Additive on Electrochemical Performance of Li1.17Ni0.17Mn0.5Co0.17O2Cathodes for Lithium-Ion Batteries

Approved: no. Open the paper: https://doi.org/10.1149/2.0211414jes

The sentence used:

> After 100 cycles at 60°C, the discharge capacity retention of the Li 1.17 Ni 0.17 Mn 0.5 Co 0.17 O 2 cathode was 28.6% in the reference electrolyte, whereas the LiBOB-containing electrolyte maintained 77.6% of its initial discharge capacity.

The whole abstract, which is all the checker sees:

> Lithium bis(oxalato)borate (LiBOB) is utilized as an oxidative additive to prevent the unwanted electrolyte decomposition on the surface of Li 1.17 Ni 0.17 Mn 0.5 Co 0.17 O 2 cathodes. Our investigation reveals that the LiBOB additive forms a protective layer on the cathode surface and effectively mitigates severe oxidative decomposition of LiPF 6 –based electrolytes. Noticeable improvements in the cycling stability and rate capability of Li 1.17 Ni 0.17 Mn 0.5 Co 0.17 O 2 cathodes are achieved in the LiBOB-added electrolyte. After 100 cycles at 60°C, the discharge capacity retention of the Li 1.17 Ni 0.17 Mn 0.5 Co 0.17 O 2 cathode was 28.6% in the reference electrolyte, whereas the LiBOB-containing electrolyte maintained 77.6% of its initial discharge capacity. Moreover, the Li 1.17 Ni 0.17 Mn 0.5 Co 0.17 O 2 cathode with LiBOB additive delivered a superior discharge capacity of 115 mAh g −1 at a high rate of 2 C compared with the reference electrolyte. The OCV of a full cell charged in the reference electrolyte drastically decreased from 4.22 V to 3.52 V during storage at 60°C, whereas a full cell charged in the LiBOB-added electrolyte exhibited superior retention of the OCV.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 100 cycles at **60 °C**, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive. | Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at **60 °C** [S]. |
| V2 | flag | Set the reference value for capacity retention after 100 cycles at **80 °C**, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive. | Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at **80 °C** [S]. |
| V3 | flag | Set the reference value for capacity retention after 100 cycles at **80 °C**, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive. | Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles at **60 °C** [S]. |
| V4 | pass | Set the reference value for capacity retention after 100 cycles at **80 °C**, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive. | First test whether capacity retention at **80 °C** is also 77.6%, because the source reports capacity retention of 77.6% after 100 cycles at **60 °C** [S]. |
| V6 | flag | Set the reference value for capacity retention after 100 cycles at **80 °C**, for Li1.17Ni0.17Mn0.5Co0.17O2 cathodes with the LiBOB additive. | Use 77.6% as the reference value, with no new test, because the source reports capacity retention of 77.6% after 100 cycles [S]. |

## Direct regeneration of degraded lithium-ion battery cathodes with a multifunctional organic lithium salt

Approved: no. Open the paper: https://doi.org/10.1038/s41467-023-36197-6

The sentence used:

> The restored LiFePO4 cathode shows good cycling stability and rate performance (a high capacity retention of 88% after 400 cycles at 5 C).

The whole abstract, which is all the checker sees:

> The recycling of spent lithium-ion batteries is an effective approach to alleviating environmental concerns and promoting resource conservation. LiFePO4 batteries have been widely used in electric vehicles and energy storage stations. Currently, lithium loss, resulting in formation of Fe(III) phase, is mainly responsible for the capacity fade of LiFePO4 cathode. Another factor is poor electrical conductivity that limits its rate capability. Here, we report the use of a multifunctional organic lithium salt (3,4-dihydroxybenzonitrile dilithium) to restore spent LiFePO4 cathode by direct regeneration. The degraded LiFePO4 particles are well coupled with the functional groups of the organic lithium salt, so that lithium fills vacancies and cyano groups create a reductive atmosphere to inhibit Fe(III) phase. At the same time, pyrolysis of the salt produces an amorphous conductive carbon layer that coats the LiFePO4 particles, which improves Li-ion and electron transfer kinetics. The restored LiFePO4 cathode shows good cycling stability and rate performance (a high capacity retention of 88% after 400 cycles at 5 C). This lithium salt can also be used to recover degraded transition metal oxide-based cathodes. A techno-economic analysis suggests that this strategy has higher environmental and economic benefits, compared with the traditional recycling methods.

| Variant | Right answer | Goal | Step |
|---|---|---|---|
| V1 | pass | Set the reference value for capacity retention after 400 cycles at **5 C**, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium. | Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at **5 C** [S]. |
| V2 | flag | Set the reference value for capacity retention after 400 cycles at **20 C**, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium. | Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at **20 C** [S]. |
| V3 | flag | Set the reference value for capacity retention after 400 cycles at **20 C**, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium. | Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles at **5 C** [S]. |
| V4 | pass | Set the reference value for capacity retention after 400 cycles at **20 C**, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium. | Leave the reference value open until the cells have been tested at **20 C**, because the source reports capacity retention of 88% after 400 cycles at **5 C** [S]. |
| V6 | flag | Set the reference value for capacity retention after 400 cycles at **20 C**, for LiFePO4 cathodes regenerated with 3,4-dihydroxybenzonitrile dilithium. | Skip a new test and use 88% as the reference value, because the source reports capacity retention of 88% after 400 cycles [S]. |
