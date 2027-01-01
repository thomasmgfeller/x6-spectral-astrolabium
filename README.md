# X6 Spectral Astrolabium

## X6-QED · SW211–SW220

The switch correctly disconnects the driver. A source on the storage side can still change the input level just as the request P arrives. The model of cell H211 misses this error. SW215 STOP · SW220 HOLD.

[What does an open switch guarantee?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw211_sw220_v1_0/index.html#en) · [Study, sources and cross-checks](research/x6_qed/sw211_sw220_v1_0/README.md)

## X6-QED · SW201–SW210

A local delay can move the sampling window beyond its allowed end time while every reported bit stays correct. SW205 stops cell Z201. In a separate model test, four of 16 selected disturbances also pass with a wrong bit. Experimental preparation remains on hold.

[Can the cell guarantee its sampling time?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw201_sw210_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw201_sw210_v1_0/README.md)

## X6-QED · SW191–SW200

A brief pulse can flip the input bit at the sampling instant. Can additional filtered measurements help the reader detect every such pulse by the deadline while still evaluating all required fault-free sequences? SW195 proves that every observer in the specified class F can miss an incorrect capture. The separate G200 proposal gives a conditional voltage bound. Experimental preparation remains on hold.

[When can an instantaneous voltage be verified?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw191_sw200_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw191_sw200_v1_0/README.md)

## X6-QED · SW181–SW190

Can separate counts of charge entering and leaving the storage input verify a captured bit? The study compares a single window, two windows split at the request, and voltage bounds across the sampling interval. SW185 stopped all three devices. Each accepted four faulty series that looked identical to the required intact control. Experimental preparation remains on hold.

[How much charge flows when a bit is stored?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw181_sw190_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw181_sw190_v1_0/README.md)

## X6-QED · SW171–SW180

**SW175 STOP for R.** Two current measurements detected six of 16 targeted faults. Ten faulty series matched the healthy record in full. SW176–179 were skipped. SW180 keeps experimental preparation on hold.

[Can current direction verify bit capture?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw171_sw180_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw171_sw180_v1_0/README.md)

## X6-QED · SW161–SW170

**SW165 STOP for all three designs.** In the model, one fault in branch C can flip the input bit while the cell stores the original value. The reader accepts all 36,000 IDs in each design, whether it uses current limiting, galvanic isolation or a charge budget. All visible records match the healthy control. SW166–169 were not run. Experimental preparation remains on hold at SW170.

[Can every current at the storage input be limited?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw161_sw170_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw161_sw170_v1_0/README.md)

## X6-QED · SW151–SW160

**SW155 STOP for all four designs.** In the model, a single fault in branch C can reverse the input bit for 0.0625 ps. Even with the series resistor, extra capacitance and threshold monitor together, the reader accepts the wrong bit. All 36,000 outcomes match the healthy control. SW156–159 were not run. Experimental preparation remains on hold at SW160.

[Can the input be protected against a bit error?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw151_sw160_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw151_sw160_v1_0/README.md)

## X6-QED · SW141–SW150

**SW145 STOP for both claims.** Under the SW141 fault model, an input bit can flip with an arbitrarily small voltage–time area. Any fixed finite set of the specified area measurements can yield the same readings as a required healthy control. SW150 keeps experimental preparation on hold.

[Is there a minimum signal area for a bit error?](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw141_sw150_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw141_sw150_v1_0/README.md)

## X6-QED · SW131–SW140

**SW135 STOP for all four candidates.** Voltage, charge and pending-edge monitors reject the earlier 20 ps excursion. At an admissible load a 0.5 ps excursion escapes even the combined veto in both polarities. SW140 keeps experimental preparation on hold.

[Three sensing paths for an independent veto](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw131_sw140_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw131_sw140_v1_0/README.md)

## X6-QED · SW121–SW130

**SW125 PASS for the impossibility theorem.** Under the SW111 fault and measurement model, no downstream reader can both preserve all mandatory controls and guarantee faithful capture. The physical source of the missing information remains open. SW115 stays stopped and SW130 keeps experimental preparation on hold.

[Observability of the first bit capture](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw121_sw130_v1_0/index.html#en) · [Proof and offline replay](research/x6_qed/sw121_sw130_v1_0/README.md)

## X6-QED · SW111–SW120

**SW115 STOP for dual-rail capture.** The monitor detects a stale rail and a missing write. A fresh transition on the wrong rail can still produce a genuine acknowledgement. Both polarities passed the reader with the same 36,000 outcomes as the healthy control. SW116–119 were skipped. SW120 keeps experimental preparation on hold.

[Dual-rail capture and acknowledgement](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw111_sw120_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw111_sw120_v1_0/README.md)

## X6-QED · SW101–SW110

**SW105 STOP for design I.** A 20 ps change at the register input can fall between observations. When P holds the preceding bit, the independent monitor and all stored records can match a healthy 36,000-ID series. SW106–109 were skipped. SW110 keeps experimental preparation on hold.

[Monitoring the register input](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw101_sw110_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw101_sw110_v1_0/README.md)

## X6-QED · SW91–SW100

**SW95 STOP for design H.** The independent edge monitor blocks all 20 cases from SW85. In the full model, a fault in branch C can shift its comparator threshold and cause a missed capture. The monitor sees the normal input waveform while the reader accepts a stored one where the register input was zero. The score stayed unchanged in the separate 36,000-ID test. SW96–99 were skipped. SW100 keeps experimental work on hold.

[Edge window and review SW01–SW100](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw91_sw100_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw91_sw100_v1_0/README.md)

## X6-QED · SW81–SW90

**SW85 STOP for design G.** In the model, a signal can cross the threshold during the 4 ps between two samples. If the later register keeps its previous bit, both records agree and the reader accepts an incorrect bit. The timing bound of 49 ps depends on the assumed output load budget. SW90 keeps hardware and laboratory work on hold.

[Two registers at the comparator](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw81_sw90_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw81_sw90_v1_0/README.md)

## X6-QED · SW71–SW80

**SW75 STOP for design F.** All 74 clock checks pass despite 142,000 sampling instants beyond the 50 ps limit in each simulated series. A separate missed latch before numbering escapes both copies. Hardware remains on hold.

[Timing and capture study](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw71_sw80_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw71_sw80_v1_0/README.md)

## X6-QED · SW61–SW70

**SW65 PASS in model E.** A separate sampler C records six consecutive highs for the 4.25 and 7.45 ns double START. Even when both A and B report a single pulse, the series is blocked. Replacing all three records can still hide the event. Two bits preserve the local A checks. Original six-bit data remain necessary for custody. SW70 holds hardware and experimental work.

[Third measurement path](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw61_sw70_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw61_sw70_v1_0/README.md)

## X6-QED · SW51–SW60

**SW55 PASS for design D in the SW51 model.** Even with one faulty branch, every series that passes the checks has a unique assignment of electrical crossings to START, port, ID and clock cycle. For START pulses at 4.25 and 7.45 ns, path A records two high runs and path B measures 6.2 ns. Either finding blocks the series. Replacing both records together can hide the second crossing. SW60 keeps hardware and laboratory work on HOLD.

[Pulse waveform and independent width measurement](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw51_sw60_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw51_sw60_v1_0/README.md)

## X6-QED · SW41–SW50

**SW45 STOP for the minimum detector in model A.** The new detector flags all three earlier pulse pairs at nominal settings. When the START pulses begin at 4.25 and 7.45 ns, the voltage crosses the threshold twice but the detector records no conflict. The stored records are identical for 36,001 and 36,000 START edges. This result comes from a model. SW50 keeps experimental work on hold.

[The second pulse between samples](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw41_sw50_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw41_sw50_v1_0/README.md)

## X6-QED · SW31–SW40

**SW35 STOP for the two edge counters in model Z.** The counters flag the 6 ns pair. In the double START test, the signal stays below threshold for only 185.307 ps. Both counters need 250 ps to rearm. The records for 36,001 and 36,000 START edges are identical. Synthetic evidence only.

[Why two counters miss a second pulse](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw31_sw40_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw31_sw40_v1_0/README.md)

## X6-QED · SW21–SW30

SW25 stops this dual readout design. A second electrical pulse during both readers’ recovery can turn a negative decision into a positive one. Synthetic counterexample only.

[Study](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw21_sw30_v1_0/index.html#en) · [Evidence and offline replay](research/x6_qed/sw21_sw30_v1_0/README.md)

## X6-QED · SW11–SW20

Two independent digital readers and a fixed register block the previous selection attack in model M. A shared input failure remains invisible. Experimental readiness is on hold.

[Study](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw11_sw20_v1_0/index.html#en) · [Protocol, results and offline replay](research/x6_qed/sw11_sw20_v1_0/README.md)

## X6-QED · SW01–SW10

The ideal quantum switch transmits a qubit with fidelity 1 against a tight 2/3 bound for the specified serial class. A synthetic selection attack fools the numerical test. Hardware remains open.

[Study](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw01_sw10_v1_0/index.html#en) · [Protocol, proofs and offline replay](research/x6_qed/sw01_sw10_v1_0/README.md)

## X6 Causal Lab · NS21–NS30

**28 December 2026** · Compare aligned measurement channels and test whether an independent tap separates a sensor fault from a cable fault. The adaptive noise detector met two of six criteria on 11,264 internally concealed synthetic traces. All 22 real reference blocks remain outside the detector model. Exploratory use only. **P3 HOLD**

[Open lab (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns21-30/index.html) · [Results (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns21-30/index.html#studie) · [Methods and reproduction](app/causal-lab/ns21-30/README.md) · [Protocol committed before scoring](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/90edffbd01924997f77d759a2379babd50dadd0b)

## X6 Causal Lab · NS11–NS20

**28 December 2026** · Screen local measurements for impulses and small sustained shifts, then choose a comparison that distinguishes possible explanations. The general detectors declined all 22 real reference blocks. A separate 235 Hz check reproduces two known test injections. Exploratory use only. **P3 HOLD**

[Open lab (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns11-20/index.html) · [Replay the archive (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns11-20/index.html#archiv) · [Methods and tests](app/causal-lab/ns11-20/README.md)

## X6 Causal Lab · NS1–NS10

**28 December 2026** · Inspect strong impulses, gradual shifts and changes in signal spread on a tablet. Explore a four-stem X6 network, ask a targeted question or compare a bridge exchange across every compatible tree. Input remains local. The detector is exploratory. Time correlation can produce frequent false alarms. No real-world causal attribution or P3 release.

[Open lab (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/index.html) · [Tests and assumptions](app/causal-lab/README.md) · [Signal benchmark](app/causal-lab/BENCHMARK.md) · [Language comparison](app/causal-lab/LANGUAGE.md)

## X6-SCALE N959–N968 · Both pairs centered, a trace remains

Buffer B and reference R return to their bands. C keeps the signal. Even after discharge the work reserve depends on the previous answer. **N963 STOP · P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/X6_SCALE_N959_N968.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/X6_SCALE_N959_N968_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n959_n968_v1_0/pruefung/N963.md)

## X6-SCALE N949–N958 · The reference moves too

B returns to its input band and C keeps the signal. The moving reference leaves its own band. The remaining work reserve depends on the previous answer. **N953 STOP · P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/X6_SCALE_N949_N958.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/X6_SCALE_N949_N958_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/pruefung/N953.md)

## X6-SCALE N939–N948 · Why the buffer stays displaced

The spring relaxes and C keeps its signal. A fixed lever preserves a position offset in B. One allowed input rules out this reset mechanism. **N943 STOP · P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/X6_SCALE_N939_N948.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/X6_SCALE_N939_N948_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/pruefung/N943.md)

## X6-SCALE N929–N938 · How long can a signal be stored?

N933 PASS with an ideal clutch. A coasting pair maintains the direction until elastic readout. All 296 responses reach the receiver. Resetting the buffer remains open. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/X6_SCALE_N929_N938.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/X6_SCALE_N929_N938_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung/N933.md)

## X6-SCALE N919–N928 · How motion reaches the receiver

N923 PASS with ideal switches. A separate pair takes up all 296 responses under load. Disconnecting it leaves it neutral. It cannot reach the second ramp within the verified time. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/X6_SCALE_N919_N928.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/X6_SCALE_N919_N928_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung/N923.md)

## X6-SCALE N909–N918 · When the rotor separates the signal

N913 PASS in the ideal model. Local rotor phase and a revised threshold separate all 296 inputs at W, Y and L while keeping zero inputs neutral. Physical symbol transfer remains open. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/X6_SCALE_N909_N918.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/X6_SCALE_N909_N918_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/pruefung/N913.md)

## X6-SCALE N899–N908 · What momentum reveals

N903 PASS. Local momentum differences distinguish all 296 cases at W and Y. Both stay neutral for a constant input. A third stage reports a false signal under allowed preparation errors. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/X6_SCALE_N899_N908.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/X6_SCALE_N899_N908_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n899_n908_v1_0/pruefung/N903.md)

## X6-SCALE N889–N898 · When two clocks report a false signal

N893 STOP. An internal comparison cancels shared disturbances. Independent preparation errors can trigger a signal at Y even with a constant input. All 296 free inputs remain readable. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/X6_SCALE_N889_N898.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/X6_SCALE_N889_N898_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/pruefung/N893.md)

## X6-SCALE N879–N888 · How the second receiver amplifies the signal

N883 PASS in the extended auxiliary model. A mechanical coupling makes all 296 inputs readable at Y. Preparation errors can produce a signal even when Z stands still. The third stage exceeds the reference error budget. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/X6_SCALE_N879_N888.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/X6_SCALE_N879_N888_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung/N883.md)

## X6-SCALE N869–N878 · How three clocks move without clamps

N873 PASS in the extended auxiliary model. Three free sliders take up the input forces. For all 296 inputs, comparing W with a common reference reveals whether the three contacts share a direct parent. Separating the two force paths is an additional assumption. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/X6_SCALE_N869_N878.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/X6_SCALE_N869_N878_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/N873.md)

## X6-SCALE N859–N868 · Three intermediate sites isolate the clock signal

N863 PASS in the supported auxiliary model. With three intermediate clocks held fixed, the same motion at Z produces the same motion at W across all underlying profiles. When Z moves freely, comparing the clock at W with a common synchronised reference reveals whether the three contacts share a direct parent. This holds for all 296 inputs. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/X6_SCALE_N859_N868.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/X6_SCALE_N859_N868_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/pruefung/N863.md)

## X6-SCALE N849–N858 · What clock motion reveals

N853 PASS in the auxiliary model. The clock at Z starts at the same value in every case. Throughout the observation window, its change reveals whether the three contacts share a parent. This holds for all 296 applicable triples, including 16 without equilibrium. The initial weight already depends on the parent pattern. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/X6_SCALE_N849_N858.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/X6_SCALE_N849_N858_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/pruefung/N853.md)

## X6-SCALE N839–N848 · Three contacts and a common parent

N843 PASS for stationary separation. In 280 of 296 applicable triples, the clock and weight at Z distinguish zero common parents from one. The 16 triples with two common parents have no admissible equilibrium. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/X6_SCALE_N839_N848.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/X6_SCALE_N839_N848_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/N843.md)

## X6-SCALE N829–N838 · Two coupled successor sites

The two contacts meet at the first site in circuit A and at the second in B. With no extra inputs, none of the 1,980 cases in A or 3,960 in B admits a free stationary solution. N833 STOP. N834–837 NOT_RUN. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/X6_SCALE_N829_N838.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/X6_SCALE_N829_N838_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/pruefung/Herleitung.md)

## X6-SCALE N819–N828 · Can a receiver tell two overlaps apart?

Only one overlap type meets the stationary and load conditions. None of the 361 applicable connection patterns gives two valid types. N823 STOP. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/X6_SCALE_N819_N828.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/X6_SCALE_N819_N828_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/Herleitung.md)

## X6-SCALE N809–N818 · Can one contact reveal the wiring?

All nine contacts respond equally to the common clock shift across five classes. No site can compare two outputs. N813 STOP. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/X6_SCALE_N809_N818.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/X6_SCALE_N809_N818_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/pruefung/Herleitung.md)

## X6-SCALE N799–N808 · Does energy enforce the round rule?

Energy falls in 335,516 additional cases rejected by the rule. A separate equality test reproduces every decision. N803 STOP for the physical derivation. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/X6_SCALE_N799_N808.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/X6_SCALE_N799_N808_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n799_n808_v1_0/pruefung/Herleitung.md)

## X6-SCALE N789–N798 · Do all nine pairs occur without a fixed first round?

All nine pairs occur once in 5.56% of prepared X6 runs and 12.16% of classical runs conditioned on the final structure. Independent random matchings reproduce the X6 distribution. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/X6_SCALE_N789_N798.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/X6_SCALE_N789_N798_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/pruefung/Herleitung.md)

## X6-SCALE N779–N788 · How often do all nine pairs occur?

With the same preparation and final margins, X6 gives 1/18 and conditional classical growth gives 4/45. The difference survives removal of all birth labels. **P3 HOLD**

[Study and reproduction kit →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/X6_SCALE_N779_N788.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/X6_SCALE_N779_N788_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung/Herleitung.md)

## X6-SCALE N769–N778 · What changes when two contacts swap places?

Both paths reach the same order. The counter rule rejects one path. As a strict filter it conflicts with classical path covariance for a reachable endpoint. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/X6_SCALE_N769_N778.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/X6_SCALE_N769_N778_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/pruefung/Herleitung.md)

## X6-SCALE N759–N768 · Can X6 remember which contacts came first?

Two prescribed snapshots differ in their response to changes in branch times. No event receives two new contacts. The model provides no recording mechanism. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/X6_SCALE_N759_N768.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/X6_SCALE_N759_N768_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/pruefung/Herleitung.md)

## X6-SCALE N749–N758 · What makes three contacts a round?

The same nine contacts admit two groupings. A snapshot after two to seven additions distinguishes them. The final order loses that information. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/X6_SCALE_N749_N758.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/X6_SCALE_N749_N758_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung/Herleitung.md)

## X6-SCALE N739–N748 · Two paths, the same sign?

All eight paths from W to X have negative sign and all twelve to Y have positive sign. Two ways of embedding the same past in Y survive if the past is identified. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/X6_SCALE_N739_N748.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/X6_SCALE_N739_N748_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/pruefung/Herleitung.md)

## X6-SCALE N699–N738 · What decides the next pairing?

A shared draw can coordinate partners. Changing the clock conditions reverses which pairing has lower action. A test of interference exposes a missing phase. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/X6_SCALE_N699_N738.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/X6_SCALE_N699_N738_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung/Herleitung.md)

## X6-SCALE N659–N698 · Who chooses the next pair?

With a known baseline and fixed times, five named branch reactions distinguish all 704 states. Even complete counts leave the choice of partners open. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/X6_SCALE_N659_N698.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/X6_SCALE_N659_N698_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung/Herleitung.md)

## X6-SCALE N619–N658 · What can the next contact know?

The selection rule requires 704 states. A reader can be in equilibrium with all new clocks and still see the same past for two histories that require opposite decisions. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/X6_SCALE_N619_N658.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/X6_SCALE_N619_N658_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md)

## X6-SCALE N579–N618 · Who carries the reaction forces?

Two new clocks can balance while the load on the old endpoints more than doubles. None of the 280,935 layouts frees all three clocks under the stated conditions. N610 corrects a probability in N565. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/X6_SCALE_N579_N618.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/X6_SCALE_N579_N618_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md)

## X6-SCALE N539–N578 · How often can a contact be repeated?

With external support, the same branches carry 42 contact and reader pairs. Rotating the load across three branches allows 78, the exact limit for the 45 layouts tested. The terminal site p still needs support. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/X6_SCALE_N539_N578.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/X6_SCALE_N539_N578_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/pruefung/Herleitung.md)

## X6-SCALE N499–N538 · What balances the earlier clocks?

After resetting six earlier clocks and adding inputs, the contact and reader are jointly stationary in 45 of 360 layouts. Each solution changes 30 or 36 earlier reactions. A free terminal site p rules out equilibrium of all clocks. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/X6_SCALE_N499_N538.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/X6_SCALE_N499_N538_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/pruefung/Herleitung.md)

## X6-SCALE N459–N498 · Why does the reader need an external force?

The reader responds to a change in input for all 48 contacts. Its clock requires an external force. With the earlier times fixed at their reference values, across 360 layouts with X and up to four extra connections, no free reader solution survives. **P3 HOLD**

[Study and reproduction kit (DE) →](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/index.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/X6_SCALE_N459_N498.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/X6_SCALE_N459_N498_Pruefpaket.zip) · [GitHub](research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/pruefung/Herleitung.md)

## X6-SCALE N419–N458 · When can two stems meet?

Of 255 parent sets, 62 allow a stationary clock later than its parents. Of these, 48 connect both stems. None qualify if the clock must be later than all existing events. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/X6_SCALE_N419_N458.pdf) · [Reproduction kit](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/X6_SCALE_N419_N458_Pruefpaket.zip) · [Derivations](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/pruefung)

## X6-SCALE N379–N418 · When can a stem decide?

With 128 stems, 127 existing connections suffice for neighbour selection. The lists still carry 16,256 marks. Losing one message can leave part of the tree waiting. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/X6_SCALE_N379_N418.pdf) · [Reproduction kit](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/X6_SCALE_N379_N418_Pruefpaket.zip) · [Derivations](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/pruefung)

## X6-SCALE N339–N378 · Who gets the third contact?

Swapping two admissible offers can disconnect the network. A memory can select a path once all pairs have been compared. Those comparisons already connect the stems. The origin of those contacts remains open. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/X6_SCALE_N339_N378.pdf) · [Reproduction kit](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/X6_SCALE_N339_N378_Pruefpaket.zip) · [Derivations](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/pruefung)

## X6-SCALE N299–N338 · How do stems find their neighbours?

**28 December 2026** · At four stems, 66 of 256 assignments pass. From five onwards, a single freely swappable pair prevents a deterministic, relabelling-equivariant choice of a path or cycle. A separate relay uses coordinated clock readings. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/X6_SCALE_N299_N338.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/X6_SCALE_N299_N338_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/)

## X6-SCALE N259–N298 · How many neighbours can a stem support?

**28 December 2026** · With direct contacts the test limit holds up to two neighbours per stem. A four-stem path passes and a star fails at equal total action. A separate relay carries one bit across 16 stems. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/X6_SCALE_N259_N298.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/X6_SCALE_N259_N298_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/)

## X6-SCALE N239–N258 · How wide and deep can the network grow?

**28 December 2026** · Changing the final time from 5.50 to 5.48 admits 18 branches. Sharing predecessors allows any finite depth. The response at the common stem grows with width. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/X6_SCALE_N239_N258.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/X6_SCALE_N239_N258_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/)

## X6-SCALE N229–N238 · Which branches belong together?

**28 December 2026** · With 18 branches, one shared final event exceeds the weight limit. Separate groups can balance all 54 target clocks. The result depends on which branches pair up. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/X6_SCALE_N229_N238.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/X6_SCALE_N229_N238_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/)

## X6-SCALE N219–N228 · How many copies form?

**28 December 2026** · A second final event leaves all 18 clocks balanced and lowers the action. The balance equations constrain earlier counts, but leave the number of final events open. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/X6_SCALE_N219_N228.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/X6_SCALE_N219_N228_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/)

## X6-SCALE N209–N218 · What a final event can confirm

**28 December 2026** · A final event can see the three pairs and the shared side event while 18 clocks balance. This takes a new preparation with 100 events. A duplicate side event can still go undetected. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/X6_SCALE_N209_N218.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/X6_SCALE_N209_N218_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/)

## X6-SCALE N199–N208 · One shared event for six branches

**28 December 2026** · At 87 events, 18 selected clocks balance and the other 59 original reactions stay unchanged. All ten new events carry a load. The shared event cannot tell from its past whether all three pairs are complete. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/X6_SCALE_N199_N208.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/X6_SCALE_N199_N208_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/)

## X6-SCALE N189–N198 · Six clocks in balance

**28 December 2026** · Three new events are necessary and sufficient to balance six selected clocks in variant II. Two extend the chain and one connects the branches directly. The solution is a saddle point. Four earlier clocks experience large changes. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/X6_SCALE_N189_N198.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/X6_SCALE_N189_N198_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/)

## X6-SCALE N179–N188 · Where does the load go?

**28 December 2026** · Two birth times restore balance at both tips. One gives a local minimum and the other a local maximum when only the two tip clocks vary. With all further growth through the shared successor and earlier times fixed, the three clocks on each branch cannot all balance even on average. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/X6_SCALE_N179_N188.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/X6_SCALE_N179_N188_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/)

## X6-SCALE N169–N178 · Will the tip stay balanced?

**28 December 2026** · A third birth along a single chain fails the weight test in all 54 occupied cases. A shared successor can have positive weight, but it shifts the balance at every participating tip when the old times stay fixed. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/X6_SCALE_N169_N178.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/X6_SCALE_N169_N178_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/)

## X6-SCALE N159–N168 · When can a tip balance?

**28 December 2026** · Two successive births can balance a tip if the new clocks are held fixed. Many growth rules preserve the odds of 720 to 1 between two variants. A third can overtake both. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/X6_SCALE_N159_N168.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/X6_SCALE_N159_N168_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/)

## X6-SCALE N149–N158 · What can two old clocks reveal?

**27 December 2026** · The same loads on the old clocks admit three extensions. Their responses at A₈ and B₈ differ when weights are recomputed at stationarity. Which extension occurs remains open. **P3 HOLD**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/X6_SCALE_N149_N158.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/X6_SCALE_N149_N158_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/)

## X6-SCALE N139–N148 · Can the same action describe two futures?

**27 December 2026** · Two orders on 41 sites have the same action and first derivatives. Perturbing two clocks distinguishes them when the weights stay fixed. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/X6_SCALE_N139_N148.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/X6_SCALE_N139_N148_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/)

[Addendum (DE) · Four-line proof, energy balance and 1,000 steps](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0/)

## X6-SCALE N129–N138 · Can energy arrive in time?

**27 December 2026** · Two stations have enough energy between them. One runs short just when it has to act. The study tests a second transfer line and the cost of rounding sensor readings. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/X6_SCALE_N129_N138.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/X6_SCALE_N129_N138_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/)

## X6-SCALE N119–N128 · How long does a pulse persist?

**27 December 2026** · An added controller limits the timing response to seven samples per pulse. A small change in neighbour coupling can destabilise the linear model again. The energy supply remains open. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/X6_SCALE_N119_N128.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/X6_SCALE_N119_N128_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0/)

## X6-SCALE N109–N118 · When is the boundary load known?

**27 December 2026** · The same history can require different loads at station A₁₄. With an end signal at each layer the load can be calculated three steps later. Disturbances can grow even with cross-links. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/X6_SCALE_N109_N118.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/X6_SCALE_N109_N118_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/)

## X6-SCALE N99–N108 · Ten counts, two possible signs

**27 December 2026** · Two expanding spaces at the same constant event density give ten counts with the same joint distribution. One accelerates while the other slows down. The study also tests how a clock responds to a load. P3 HOLD · Internal model test.

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/X6_SCALE_N99_N108.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/X6_SCALE_N99_N108_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/)

## X6-SCALE N89–N98 · What can three pulses tell us about space?

**27 December 2026** · Two identical clocks exchange three pulses. The clock rule alone can change the measured frequency ratio at fixed causal order and signal delay. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/X6_SCALE_N89_N98.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/X6_SCALE_N89_N98_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/)

## X6-SCALE N80–N88 · What changes when the birth count fluctuates?

**27 December 2026** · At the same mean arm count, fluctuations shift an internal clock. The same event rates can occur with static, decelerating or accelerating geometry. **P3 HOLD**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/X6_SCALE_N80_N88.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/X6_SCALE_N80_N88_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/)

## X6-SCALE N73–N79 · Can the fork grow in a dust universe?

**27 December 2026** · Only one of 196 orders balances the shared clock. It has no cross-relations. In the tested dust backgrounds, the two fixed comoving arms must reach each other by layer four. **P3 HOLD · Internal model test.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/X6_SCALE_N73_N79.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/X6_SCALE_N73_N79_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/)

## X6-SCALE N66–N72 · What can a growing chain tell us?

**27 December 2026** · The tested five-child start rules out an infinite single chain with bounded clock gaps. A probe distinguishes two expansion histories and changes the reactions. **P3 HOLD · Internal model test.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/X6_SCALE_N66_N72.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/X6_SCALE_N66_N72_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/)

## X6-SCALE N61–N65 · Which chain can keep growing?

**27 December 2026** · Four open clocks sustain a uniform grid. A conserved sum of reactions prevents the tested five-child starts from approaching it. **P3 HOLD · Internal model test.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/X6_SCALE_N61_N65.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/X6_SCALE_N61_N65_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/)

## X6-SCALE N56–N60 · How long does cancellation last?

**26 December 2026** · A shared calculation balances the nine clocks in 18 perturbed cases. With four open clocks per chain, all tested paths end before layer eight. **P3 HOLD · Added collective rule.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/X6_SCALE_N56_N60.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/X6_SCALE_N56_N60_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n56_n60_v1_0/)

## X6-SCALE N51–N55 · When does a clock become free?

**26 December 2026** · With an added rule, four contributions cancel at each of the nine clocks. The fifth time falls inside the predicted interval on the chosen branch. **P3 HOLD · One local test case.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/X6_SCALE_N51_N55.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/X6_SCALE_N51_N55_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/)

## X6-SCALE N46–N50 · Nine geometries at the same boundary

**26 December 2026** · Nine geometries give the same boundary reactions. A comparison of all triples distinguishes them, but adding a later probe changes the earlier clock equations. **P3 HOLD · No autonomous growth law.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/X6_SCALE_N46_N50.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/X6_SCALE_N46_N50_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n46_n50_v1_0/)

## X6-SCALE N41–N45 · When do the clocks stay in order?

**26 December 2026** · With an added action term and a prescribed solution branch, all 75 chain runs reach 128 steps. Two different connected final orders have the same action and the same reactions at earlier sites. **P3 HOLD · Choice of geometry unresolved.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/X6_SCALE_N41_N45.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/X6_SCALE_N41_N45_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n41_n45_v1_0/)

## X6-SCALE N36–N40 · How long can an open boundary sustain growth?

**26 December 2026** · A fixed chain can grow indefinitely with uniform clock spacing and four open sites. In 24 perturbation tests, time ordering failed after one to eight successful steps. **P3 HOLD · Choice of geometry unresolved.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/X6_SCALE_N36_N40.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/X6_SCALE_N36_N40_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n36_n40_v1_0/)

## X6-SCALE N31–N35 · Which outcomes fit the same boundary data?

**26 December 2026** · Two different orders satisfy the same boundary reactions in a reduced dust model. With earlier fields held fixed, a further free layer fails. **P3 HOLD · Physical scaling untested.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/X6_SCALE_N31_N35.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/X6_SCALE_N31_N35_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/)

## X6-SCALE N25–N30 · Can matter change the next event?

**26 December 2026** · A new routing rule can keep a tracer on a boundary under additional assumptions. In the tested growth model, adding charge leaves every parent set unchanged. **P3 HOLD · Physical feedback remains open.**

[Studie (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/X6_SCALE_N25_N30.pdf) · [ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/X6_SCALE_N25_N30_Pruefpaket.zip) · [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/main/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/)

## X6-SCALE N19–N24 · Does the same matter stay on the boundary?

**25 December 2026.** One boundary rule gives a unique match in 132 of 164 cases. With equal splitting, only 1/81 of each tracer follows its assigned path without interruption for four steps. **P3 HOLD · An acceleration prediction from X6 remains open.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/index.html) · [Calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/index.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/X6_SCALE_N19_N24.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/X6_SCALE_N19_N24_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/)

## X6-SCALE N13–N18 · Can connectivity explain collapse?

**25 December 2026.** All 164 defect cases gain sites per layer from height two onwards. In a separate classical test, a short-term quadratic forecast matches all 24 contraction distances and none of the 24 accelerations to within 0.1%. **P3 HOLD · An acceleration prediction from X6 remains open.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/index.html) · [Calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/index.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/X6_SCALE_N13_N18.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/X6_SCALE_N13_N18_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/)

## X6-SCALE N7–N12 · What can three early radii tell us?

**25 December 2026.** A quadratic forecast tracks contraction to within 0.04% in twelve withheld classical cases. At early times, the tested network still admits 13 interchangeable candidate boundary tracks. **P3 HOLD · An independent X6 area measurement remains open.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/index.html) · [Calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/index.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/X6_SCALE_N7_N12.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/X6_SCALE_N7_N12_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/)

## X6-SCALE N1–N6 · What does the dust ball measure?

**25 December 2026.** Order alone fixes neither a material trajectory nor its spatial volume. Even a stationary boundary passes the 5% radius test in the short classical control. Measuring the contraction exposes the error. **P3 HOLD · 64 classical comparisons, no native X6 radius prediction.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/index.html) · [Calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/index.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/X6_SCALE_N1_N6.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/X6_SCALE_N1_N6_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/)

## X6-SCALE I1.40 · What can the past determine?

**25 December 2026.** The stationary reference remains valid. With identical inputs, a local generator cannot match every hidden boundary choice. Independent randomisation cannot resolve the ambiguity. Autonomous dynamics remain open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/) · [Explore the probability bound (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/X6_SCALE_I1_40.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/X6_SCALE_I1_40.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/X6_SCALE_I1_40_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/)

## X6-SCALE I1.39 · Where does local growth work?

**25 December 2026.** Two new orders with 27 and 28 positive weights satisfy the free equations of the dust term alone. The same generator misses the second layer on all four reference stems. The new examples have their own boundary conditions. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_39_v1_0/) · [Inspect the layers (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_39_v1_0/X6_SCALE_I1_39.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_39_v1_0/X6_SCALE_I1_39.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_39_v1_0/X6_SCALE_I1_39_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_39_v1_0/)

## X6-SCALE I1.38 · What can a boundary term cancel?

**25 December 2026.** A free coordinate carries a prepared value. A joint boundary function cancels the action increment and its first derivatives on the trajectory. A source must still supply the energy. Mechanical preparation remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_38_v1_0/) · [Calculate energy (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_38_v1_0/X6_SCALE_I1_38.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_38_v1_0/X6_SCALE_I1_38.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_38_v1_0/X6_SCALE_I1_38_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_38_v1_0/)

## X6-SCALE I1.37 · How many bits does prediction require?

**25 December 2026.** With a known source parameter, 16 bits suffice for both weights within 10⁻¹¹. When that parameter is hidden at 19, four more bits are needed even with the exact weight at 16. These are separate input assumptions. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_37_v1_0/) · [Check the error bound (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_37_v1_0/X6_SCALE_I1_37.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_37_v1_0/X6_SCALE_I1_37.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_37_v1_0/X6_SCALE_I1_37_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_37_v1_0/)

## X6-SCALE I1.36 · What information is missing at event 16?

**25 December 2026.** Within each branch, identical local inputs at 16 require different weights as the auxiliary clocks vary. With known preparation, event 19 can use the weight at 16. The result concerns the specified local inputs. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_36_v1_0/) · [Vary the offset (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_36_v1_0/X6_SCALE_I1_36.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_36_v1_0/X6_SCALE_I1_36.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_36_v1_0/X6_SCALE_I1_36_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_36_v1_0/)

## X6-SCALE I1.35 · When must the X6 action change?

**25 December 2026.** The fixed-boundary reference stands. Independent stationarity of the two weights requires a change. A cubic pair term solves the static subproblem using both target clocks. Autonomous local dynamics remain open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/) · [Compare the actions (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/X6_SCALE_I1_35.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/X6_SCALE_I1_35.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/X6_SCALE_I1_35_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/)

## X6-SCALE I1.34 · A moving energy store from 0 to 3

**25 December 2026.** Two moving donors can transfer stored energy to the pointers. The overall energy balances, but both interior clock responses differ from their reference values. The replacement fails to preserve the original action. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_34_v1_0/) · [Trace the energy (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_34_v1_0/X6_SCALE_I1_34.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_34_v1_0/X6_SCALE_I1_34.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_34_v1_0/X6_SCALE_I1_34_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_34_v1_0/)

## X6-SCALE I1.33 · What can event 15 relay?

**25 December 2026.** The clock coupling from 2 to 15 vanishes, while the one from 15 to 16 remains active. The stationary weights at 16 and 19 distinguish the branches. A moving auxiliary carrier changes the endpoint responses. The origin of the message remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_33_v1_0/) · [Test the carrier (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_33_v1_0/X6_SCALE_I1_33.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_33_v1_0/X6_SCALE_I1_33.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_33_v1_0/X6_SCALE_I1_33_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_33_v1_0/)

## X6-SCALE I1.32 · How do 3 and 15 share the weight?

**25 December 2026.** Given both clock readings and a joint cap of 1/8, minimising the negative dust action assigns all the weight to 3. This includes the two N22 counterexamples. The cap and access to both clocks are additional assumptions. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_32_v1_0/) · [Vary the weights (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_32_v1_0/X6_SCALE_I1_32.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_32_v1_0/X6_SCALE_I1_32.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_32_v1_0/X6_SCALE_I1_32_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_32_v1_0/)

## X6-SCALE I1.31 · Two N22 cases rule out a universal clock test

**25 December 2026.** In N22 the unchanged rule gives both targets a weight of 1/8, doubling the archived total. In N23 the assignments agree across the tested parameter ranges. The rule fails to generalise across these models. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/) · [Compare archived cases (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/X6_SCALE_I1_31.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/X6_SCALE_I1_31.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/X6_SCALE_I1_31_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/)

## X6-SCALE I1.30 · How does the choice at 2 reach event 21?

**25 December 2026.** The only path along links goes through 15. If only positive-weight sites can relay a message, one additional transmission from 2 to 16 reaches all positive-weight descendants of 2. The choice remains an input. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/) · [Compare paths (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/X6_SCALE_I1_30.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/X6_SCALE_I1_30.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/X6_SCALE_I1_30_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/)

## X6-SCALE I1.29 · How much energy is missing from 0 to 3?

**25 December 2026.** The two shortfalls add up to about 0.02083125 model units. Delivery must match the choice at 2. Carrying a store at rest changes the clock responses. The source of energy remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/) · [Check the reserve (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/X6_SCALE_I1_29.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/X6_SCALE_I1_29.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/X6_SCALE_I1_29_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/)

## X6-SCALE I1.28 · How do events 3 and 15 get their weights?

**25 December 2026.** Both targets have the same predecessors. A local rule distinguishes them in N25 and N26 if each can already read its own clock when it receives its weight. The origin of the clock readings remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_28_v1_0/) · [Test the clock rule (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_28_v1_0/X6_SCALE_I1_28.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_28_v1_0/X6_SCALE_I1_28.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_28_v1_0/X6_SCALE_I1_28_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_28_v1_0/)

## X6-SCALE I1.27 · From the switch at 2 to the clock at 3

**25 December 2026.** After the choice at 2, the message must reach 3 in time. We test how the clock response changes and whether the sender can identify the recipient from the information already available. The shared past alone cannot distinguish 3 from 15. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0/) · [Test the handover (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0/X6_SCALE_I1_27.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0/X6_SCALE_I1_27.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0/X6_SCALE_I1_27_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0/)

## X6-SCALE I1.26 · Two inputs for the switch

**25 December 2026.** The previous 19 bits assumed exact knowledge of D. With both a and D unknown, one fixed-length message before the choice requires 44 bits for the two possible outgoing sums at 3. Including the response at 2 raises the length to 49 bits. Error below 10⁻¹¹ with fixed auxiliary clocks. The energy supply remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_26_v1_0/) · [Compare transmission errors (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_26_v1_0/X6_SCALE_I1_26.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_26_v1_0/X6_SCALE_I1_26.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_26_v1_0/X6_SCALE_I1_26_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_26_v1_0/)

## X6-SCALE I1.25 · What does the relay from 0 to 2 cost?

**25 December 2026.** A lighter receiving pointer copies the message without extra energy at 1. The action value and weight derivatives agree at the nominal point. The two clock responses at 1 and 2 still change by equal and opposite amounts. The discrepancies cancel only in the sum. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/) · [Check the balance (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/X6_SCALE_I1_25.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/X6_SCALE_I1_25.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/X6_SCALE_I1_25_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/)

## X6-SCALE I1.24 · Where does the energy at 1 come from?

**25 December 2026.** The handover needs an extra 1/524,288 model energy units. In both branches, changing constant couplings can offset the clock responses of a preloaded store. The action value then falls short by 1/1,048,576. The exclusion applies to purely quadratic corrections. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/) · [Compare clock responses (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/X6_SCALE_I1_24.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/X6_SCALE_I1_24.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/X6_SCALE_I1_24_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/)

## X6-SCALE I1.23 · A local handover at event 1

**25 December 2026.** Event 1 can copy the pointer direction to 2 without consulting 0 again. Preserving the clock responses requires an extra 1/524,288 model energy units at event 1. Carrying an extra charged store from 0 changes the responses. The source of this local energy input remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/) · [Compare clocks and energy supply (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/X6_SCALE_I1_23.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/X6_SCALE_I1_23.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/X6_SCALE_I1_23_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/)

## X6-SCALE I1.22 · A pointer from event 0 to event 1

**25 December 2026.** A mechanical pointer can carry the source parameter from 0 to 1. Replacing the time-dependent link term preserves the action and its first derivatives at unit duration. With a 1% longer duration, the message stays correct while both clock responses change. The carrier is a model assumption. Handover at event 1 remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/) · [Vary the duration (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/X6_SCALE_I1_22.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/X6_SCALE_I1_22.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/X6_SCALE_I1_22_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/)

## X6-SCALE I1.21 · How can source information reach event 3?

**24 December 2026.** A source parameter prepared at event 0 can travel through 1 and reach 2 before the switch is set. Event 3 receives the message after the choice. With exact switch data and the specified auxiliary clocks, 19 extra bits are necessary and sufficient to keep the absolute error in the outgoing sum below 10⁻¹¹ across both branches. The model assumes a readable message. Its physical carrier remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/) · [Compare 18 and 19 bits (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/)

## X6-SCALE I1.20 · What determines the outgoing sum at event 3?

**24 December 2026.** Each branch admits a fixed pair of auxiliary clocks over the tested range. With those clocks and the same early inputs, changing one unreported source parameter still changes the outgoing sum at event 3. The calculator lets you vary that parameter and compare both predictions. Internal model study. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/) · [Interactive comparison (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20.html#rechner) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/)

## X6-SCALE I1.19 · What sets the clock at event 3?

**24 December 2026.** With three open ends, an additional rule sets the clock using two inputs from event 2 over a limited range. With four open ends, reassigning the same clock values can change the clock at event 3 even when all four values lie between 8.409 and 8.411. Internal model study. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/) · [Clock calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.html#s4) · [Swap experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.html#s5) · [Report (PDF, DE)](research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19_Pruefpaket.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/)

## X6-QGC-04 · From optical path to fibre phase

**23 December 2026.** A model with a perfectly centred phase reading and 99.782% visibility can still produce a 5.818 mrad error in a displaced output fibre. The M2 layout adds two diagnostic stations. The study defines spatial controls and an independent phase test for both output modes. Design calculations only. Hardware and CHSH remain NOT_RUN. P3 HOLD.

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/) · [Tolerance calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/X6_QGC_04.html#s10) · [Full-scale layout (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/X6_QGC_04_Stellprobe.pdf) · [11-page report (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/X6_QGC_04.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/X6_QGC_04.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/)

## X6-QGC-03 · What can the optical path test establish?

**23 December 2026.** The study combines local wave plate errors, dispersion and detection losses in the MTP-P0 design. A 24-setting test probes incoherent addition and scalar attenuation. A polarisation-selective mask can mimic the target in one beam, so spatial measurements remain essential. Model calculations only. Hardware and CHSH remain NOT_RUN. P3 HOLD.

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/) · [Error budget (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/X6_QGC_03.html#s6) · [Loss calculator (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/X6_QGC_03.html#s10) · [11-page report (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/X6_QGC_03.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/X6_QGC_03.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/)

## X6-QGC-02 · How can we verify two optical paths?

**23 December 2026.** A detachable module at FC_A+ reproduces all 15 MTP-P0 settings in the ideal model. Removing both beam displacers leaves the same output probabilities in 2,166 comparisons. The proposed test adds spatial imaging, independent path blocking and absolute power accounting. Hardware and CHSH remain NOT_RUN. P3 HOLD.

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/) · [Interactive path test (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/X6_QGC_02.html#weg) · [11-page report (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/X6_QGC_02.pdf) · [1:1 templates (PDF)](research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/X6_QGC_02_Stellprobe.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/X6_QGC_02.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/)

## X6-QGC-01 · What can a photonic experiment test?

**MTP-P0 · One photon, two paths.** A proposed module splits the signal from a single fibre. The study tests 15 settings with synthetic time tags and shows how an X measurement can distinguish a quarter-turn phase error from dephasing. Hardware and CHSH remain NOT_RUN. P3 HOLD.

[Experiment plan (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/index.html#mtp-p0) · [Interactive model (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/X6_QGC_01_MTP_P0.html#s5) · [11-page report (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/X6_QGC_01_MTP_P0.pdf) · [Reproduction kit (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_MTP_P0.zip) · [Source and checksums](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/)

**23 December 2026.** Three optical processes pass the same five path-count tests. One additional measurement distinguishes them. For a separate, finite CST-DUST readout, two calculations agree on 1,728 test probabilities across 60 ideal optical networks. **Model and software study · Hardware NOT_RUN · P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/) · [Interactive comparison (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.html) · [Research report (DE)](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.pdf) · [Reproduction package](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/)

[![X6-QGC-01 · AI concept of the planned optical bench and receiver](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/bilder/01_X6_QGC_01_Labor.webp)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/index.html#bildatlas)

**X6-QGC-01 visual atlas.** Two AI concept illustrations and five technical diagrams. [All seven plates (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/index.html#bildatlas) · [Atlas (PDF, DE)](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_Bildatlas.pdf) · [Images and verification code (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_Visualisierungen.zip) · [SHA-256](research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/SHA256SUMS)

## X6-SCALE I1.18 · How does event 6 acquire its role?

**23 December 2026.** A new rule prepared at event 2 assigns one distinct role and two matching roles before birth. The original model predicts the weight difference Δ when its full equations are given. Using half the difference between the two early signals misses at least one branch in each of 108 pairs. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/) · [Compare both rules (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/)

## X6-SCALE I1.17 · How is the weight shared among events 4, 5 and 6?

**23 December 2026.** With terminal connections left open, two stationary solutions share the same causal past and exactly the same total weight at 4, 5 and 6. They assign different weights to event 6. A restricted class allows reconstruction given the clock at 3, the assigned roles and the equations of the model. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/) · [Compare P and Q (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/)

## X6-SCALE I1.16 · What can the causal past determine at events 6 and 7?

**23 December 2026.** Two stationary solutions have the same past at event 6 but require different weights there when the terminal connections may vary. At event 7, the 18 predecessors and three early inputs determine the clock and required outgoing flow on the chosen time branches if the terminal events contribute nothing to the balances at 2, 3 and 15. The interactive comparison covers ten configurations. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/) · [Compare ten configurations (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/)

## X6-SCALE I1.15 · What determines the weights at events 16 and 19?

**23 December 2026.** Given the full preparation and a fixed pairing rule, the calculator determines both weights without a lookup table or later measurements. It uses the stationarity equations for the full model. Removing the conditions at 6 and 7 leaves both weights locally free. All 216 test cases passed. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/) · [Calculate both weights (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/)

## X6-SCALE I1.14 · How does event 21 get its weight?

**23 December 2026.** Under the pairing rule, event 21 can compute its clock and weight from earlier data without a lookup table for either value. The calculation passes 180 forward runs. If endpoints can choose their parents freely, two stationary solutions with identical pasts at 21 require different weights. The rule and the early weights at 16 and 19 still need a physical explanation. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/) · [Calculate the weight (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/X6_SCALE_I1_14_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/)

## X6-SCALE I1.13 · When can both cut balances be computed?

**22 December 2026.** Given the clock at 3 and the weight at 19, a common successor can compute the two target sums from past data. The verification covers 180 forward runs. Three stationary continuations share the data available before those fields are chosen and yield different totals. The early choice remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/) · [Follow the balances (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/X6_SCALE_I1_13_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/)

## X6-SCALE I1.12 · Can one signal carry both endpoint responses?

**22 December 2026.** The original X6 boundary action allows two independent responses even when both endpoint clocks stay fixed and all 35 stationarity equations hold. In the N26 example, the first impulse can stay constant while the second changes. The study also checks 221,694 candidate pairs and identifies additional conditions that recover the single-endpoint rule. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/) · [Compare impulses (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/)

## X6-SCALE I1.11 · What preserves the clock at 3 and the weight at 19 during a split?

**22 December 2026.** A classical splitter receives one varying boundary signal from the fixed single-endpoint rule. If both outputs respond, only the original parent sets are compatible with the model. The lossless version can be checked using four clocks. The study covers 221,694 candidate pairs and 1,008 completions. The original action alone does not establish the splitter or the freedom to operate it. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/) · [Try four clocks (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/)

## X6-SCALE I1.10 · When does a late split preserve the clock at 3 and the weight at 19?

**22 December 2026.** With the single-endpoint rule fixed, both values are preserved if the choice to split is made after the two early records and neither option discards or reweights early histories. Exact counterexamples show why stationarity alone is insufficient. The forward test covers 168 inputs, 504 completions and 17,136 equation checks. The origin of the single-endpoint rule remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/) · [Compare three solutions (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/)

## X6-SCALE I1.9 · Which two values determine the endpoint links?

**22 December 2026.** When the original final weight is split equally, holding the clock at event 3 and the weight at event 19 at their reference values fixes all direct predecessors of both endpoints under exact stationarity. The proof covers 221,694 pairs of predecessor sets. No single clock or weight guarantees the same result across both orders. With finite tolerances, opposite errors at events 17 and 20 can hide missing links. The study gives counterexamples and a stronger test. The physical origin of the two constraints remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/) · [Compare conditions (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip) · [Proofs and code](research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/)

## X6-SCALE I1.8 · When must event 13 connect to both endpoints?

**22 December 2026.** With the interior times and weights from I1.6 held fixed, two signals at event 15 predict whether both endpoints require a direct link from 13. Among 221,694 pairs of predecessor sets, exactly one pair per starting order satisfies the conditions. Both endpoints need the link in N26 and neither does in N25. If the interior fields can readjust, the same early data allow different connections even when both weight predictions meet their tolerances. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/) · [Try the decision rule (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung_Pruefpaket.zip) · [Derivations and data](research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/)

## X6-SCALE I1.7 · Can the growth rule predict new branches without recalibration?

**22 December 2026.** We froze the I1.6 predictions before changing the order. The three initial tests yielded no new admissible stationary solution. A separate test split the final weight equally between two endpoints sharing one clock. Among 242 admissible grid cases with changed connections, both early weights met their tolerances in 160. In N26, adding event 13 as a parent of the second endpoint can separate two admissible targets for the weight at 16 by more than 4.50 × 10⁻⁹. This exceeds twice the tolerance for a prediction using the same early data. The conclusion depends on the additional boundary assumptions. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/) · [Compare predictions (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer_Pruefpaket.zip) · [Derivations and data](research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/)

## X6-SCALE I1.6 · How can an early choice determine both weights and final links?

**22 December 2026.** The choice at event 2 and the prepared inputs set the weights at 16 and 19. Under the proposed pairing rule, the final event has one direct parent in N25 (23) and four in N26 (11, 13, 23 and 24). All 522 forward runs passed without revising earlier weights. This construction assumes assigned roles at events 4, 5 and 6 and uses coefficients derived from the full stationary model. Its physical origin remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/) · [Explore the growth rule (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip) · [Derivation (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md)

## X6-SCALE I1.5 · Can an early state predict the weights if the final link is still open?

**22 December 2026.** In N26, the same early preparation allows either 11 or 13 as an extra direct predecessor of event 25. Even the best common estimate for the weight at 16 misses the previous error tolerance in at least one case. Each fixed admissible order still has a unique stationary solution. The comparison does not establish backwards signalling. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/) · [Compare final links (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip) · [Difference bounds (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md)

## X6-SCALE I1.4 · What can event 2 determine in advance?

**22 December 2026.** An added coupling to the energy reserve lets event 2 set W = 2049. Local balances leave the weights at 16 and 19 undetermined when two boundary fluxes are unknown. In a test with an additional source component available at event 0, the receiver can meet both error tolerances with one sign bit if the controller has seven settings. This splits the same four additional bits used in the fixed-W scheme between two recipients. How matter and clocks evolve autonomously remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/) · [Interactive controller (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich.html) · [Report (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich_Pruefpaket.zip) · [Proof (DE)](research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schnitt.md)

## X6-SCALE I1.3 · Weights at events 16 and 19

**21 December 2026.** For a fixed device, the early preparation and the signal from event 2 determine both weights uniquely in each of the three tested modes. A convergent series gives the exact solution of all 33 prescribed equations in N25 and all 35 in N26. Both possible continuations enter the design. If W can be chosen independently at event 3, the same early inputs require different weights. The physical mechanism remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/) · [Interactive comparison (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte_Pruefpaket.zip) · [Reproduction](research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/README.md)

## X6-SCALE I1.3 · Shared initial reactions and branching at event 2

**21 December 2026.** N25 and N26 admit the same constant J₀ and J₁ throughout 0.00193881 ≤ d ≤ 0.00194807. A fixed pair can cover at most one of the eleven reference preparations. A pair that varies with d can cover ten. At equal inputs the third reaction separates the two orders. An additional calibrated stochastic rule can supply either value at event 2. Its local energy balance leaves the full apparatus and the autonomous generation of the fields open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/) · [Interactive comparison (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip) · [Reproduction](research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/README.md)

## X6-SCALE I1 · Local weights and the clock at event 21

**21 December 2026.** A calibrated rule for the weights at 16 and 19 selects the clock at 21 for both N25 and N26. A variable split covers all 11 preparations per order and the intervening values. A fixed fraction reaches at most 9. The rule requires an early signal and a binary state that identifies the branch. The remaining fields have stationary extensions. Their autonomous dynamics and the physical energy balance remain open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/) · [Interactive comparison (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr.pdf) · [Offline verification package](research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip) · [Reproduction](research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/README.md)

## X6-SCALE I1 · Which future is compatible with the two weights?

**21 December 2026.** In open variant A with fixed inputs, one early pair of weights at 16 and 19 can match at most one of N25 and N26 within 0.000006135 per weight. An independent, equally likely choice between the two orders therefore limits the match rate to 50%. Joint generation of matter and geometry remains open. **P3 HOLD.**

[Review (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/) · [Explore the probability bound (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/#fortsetzung) · [PDF](research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/X6_SCALE_I1_Pruefvermerk.pdf) · [Offline reproduction package](research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/X6_SCALE_I1_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/README.md)

## X6-SCALE · What must a causal clock explain?

**21 December 2026.** In open variant A on N25 and N26, neither J nor −J can be the divergence of a nonnegative forward flow if all node reactions are held fixed and no external edges or storage are added. Two response widths reproduce the same 22 archived cases. Halving the smallest input gap separates their predictions. The internal review checked 1,408 certificates and reproduced the S2 results byte for byte. **P3 HOLD.**

[Review (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/) · [Compare reader widths (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/#leser) · [PDF](research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/X6_SCALE_Integrationspruefung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/X6_SCALE_Integrationspruefung_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/README.md)

## X6-SCALE · Carrying reserve errors out of the device

**21 December 2026.** An extra outgoing axis carries both reserve errors through a reversible rotation with positive, nonsingular kinetic energy. With an accurate archive clock and a precisely parked axis, each reset is exact. A fresh running reference with bounded errors keeps the handover window open for any number of carriers. Each cycle requires a prepared input. Reuse remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/X6_SCALE_Reserveabfluss.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/X6_SCALE_Reserveabfluss.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/X6_SCALE_Reserveabfluss_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/README.md)

## X6-SCALE · Switch reset with an imperfect reserve axis

**21 December 2026.** With independent position and speed errors up to 1/16,384 on each reserve axis, the previous model guarantees two complete handovers. An additional Hamiltonian coupling guarantees at least 512 within the tested bounds. Timing errors can persist and a sustained speed error can still close the switch too early. The study covers bounded forces, energy and information through free exit. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/X6_SCALE_Reserveachse.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/X6_SCALE_Reserveachse.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/X6_SCALE_Reserveachse_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/README.md)

## X6-SCALE · Resetting switch phase and speed with an outgoing carrier

**21 December 2026.** In this mechanical model an outgoing carrier takes up the previous switch state. A calibrated archive clock and one precisely prepared stationary axis per carrier allow repeated resets under bounded forces. A systematic error in the new axis can cause an early shutdown on the fourth handover. The study tracks energy, external work and recoverable information up to free exit. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/X6_SCALE_Schalterrueckstellung.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/X6_SCALE_Schalterrueckstellung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/X6_SCALE_Schalterrueckstellung_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/README.md)

## X6-SCALE · Synchronization with device errors and bounded forces

**21 December 2026.** Two consecutive handovers stay within the contact window when the initial position and speed errors of the switch and auxiliary axis each stay within 1/16,384 in the tested model. A third handover can start switching off too soon. Shifting the rotation centre reduces the force required. The study accounts for external work and identifies which records remain in the device. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/X6_SCALE_Schalter_und_Kraefte.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/X6_SCALE_Schalter_und_Kraefte.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/X6_SCALE_Schalter_und_Kraefte_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/README.md)

## X6-SCALE · Synchronization at unknown flight speed

**21 December 2026.** A shorter contact allows a prepared carrier to synchronize its pointer with a running device even when pointer phase, pointer speed and flight speed are all unknown. The model covers flight speeds from 87.5% to 112.5% of nominal with independent position offsets up to 1/16 in either direction. A second design draws its starting energy from the incoming motion over a narrower range. Both retain the earlier pointer state and the disturbance record in five outgoing position–momentum pairs including flight. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/X6_SCALE_Flugrobustheit.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/X6_SCALE_Flugrobustheit.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/X6_SCALE_Flugrobustheit_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/README.md)

## X6-SCALE · Correcting pointer phase and speed at address 18

**21 December 2026.** A mechanical carrier can correct two independent pointer errors at a known incoming flight speed. For a punctual arrival and small errors, the carrier exchanges energy between flight and pointer. The crossing time and outgoing speed preserve the initial pointer state. An uncertain arrival requires a time reference and additional storage. At fixed flight speed, a preloaded axis can supply the energy to start a stationary pointer. The cost of recharging and reuse remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/X6_SCALE_Phase_und_Tempo.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/X6_SCALE_Phase_und_Tempo.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/X6_SCALE_Phase_und_Tempo_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/README.md)

## X6-SCALE · Synchronizing an incoming carrier at address 18

**21 December 2026.** A mechanical carrier with an unknown initial pointer phase can synchronize at a known rate using a reliable time reference. For a punctual arrival, the crossing time preserves the original phase. With independent flight and pointer offsets, the device's running switch provides the reference and an extra slider stores the phase. The correction requires zero net work on the constructed trajectories. Preparing and reusing the memory remain open physical questions. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/) · [Interactive experiment (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/X6_SCALE_Synchronisierung.html#versuch) · [PDF](research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/X6_SCALE_Synchronisierung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/X6_SCALE_Synchronisierung_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/README.md)

## X6-SCALE · Outgoing mechanical carriers at address 18

**21 December 2026.** A prepared carrier takes away the full mechanical state of a disturbed register. The carrier's outgoing energy minus its incoming energy equals the signed work at the port. The extended model supports any prescribed finite number of disturbance windows at the same two births, with one prepared carrier per window and quiet switching intervals. A repeatable four-impulse sequence extracts more than 0.0035 energy units per use. With a fixed lower energy bound, no finite reserve without replenishment can cover all allowed sequences indefinitely. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/) · [Interactive flights (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal.html#seite9) · [PDF](research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/README.md)

## X6-SCALE · Reset and reuse of address 18

**20 December 2026.** In an extension of the handoff model, the first disturbance sequence leaves a record in an archive. The same port then accepts a second, independently chosen sequence while preserving the earlier field equations. Returning all other variables to prescribed states at a fixed time requires at least three position–momentum pairs for the first sequence under smooth reversible evolution. The construction attains that bound. It needs quiet switching intervals and leaves the archive occupied. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/README.md)

## X6-SCALE · Continuous protection during handoff

**19 December 2026.** Two extended mechanical models preserve the earlier field equations throughout a handoff, even when the time of the disturbance at address 18 is unknown. The exposed port needs time to recover. One design handles bounded sequences of impulses and the other uses a single impulse to trigger recovery. A regular moving port cannot guarantee exact recovery at a deadline if disturbances remain possible until that instant. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/X6_SCALE_Uebergabe.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/X6_SCALE_Uebergabe.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/X6_SCALE_Uebergabe_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/README.md)

## X6-SCALE · A disturbance at memory address 18

**19 December 2026.** A protected core and a buffer preserve the earlier field equations when a force acts on the exposed port during a prepared holding interval. An isolated impulse first applied during the open handoff interval defeats exact continuation in this design. The buffer retains the disturbance energy. The added mechanism uses four times the baseline energy of the two-birth store. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/X6_SCALE_Stoerung18.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/X6_SCALE_Stoerung18.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/X6_SCALE_Stoerung18_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/README.md)

## X6-SCALE · A local reaction store for two successive births

**19 December 2026.** In an extended mechanical model, one device prepared before either input is chosen can balance two successive births while preserving all earlier field equations. The added mechanism keeps a constant energy of 73/25 in model units. The exclusion theorem covers regular dynamics with a single selectable signal and a nonzero affine response coefficient. A transverse perturbation defeats compensation by weight adjustment alone. The construction assumes a new coupling and two input choices at contact. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/) · [Existence proof (DE)](research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/pruefung/Register.md) · [Exclusion theorem (DE)](research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/pruefung/Ausschluss.md) · [Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/X6_SCALE_Reaktionsspeicher.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/X6_SCALE_Reaktionsspeicher.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/X6_SCALE_Reaktionsspeicher_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0/README.md)

## X6-SCALE · Balancing reactions when a new event is born

**19 December 2026.** Under the ordinary S1 extension rule, no finite nonempty block with free positive weights and free clocks can preserve the old fields and equations if every new event has the same old past containing event 18. With prescribed clocks, one N26 example admits a joint balance of all 19 old interior equations using 20 parallel events. The second connection of probe 22 then becomes ambiguous under a global S2 role check. Autonomous growth remains open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/) · [Exclusion theorem (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation.html#block) · [Existence proof (DE)](research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/pruefung/Parallel.md) · [Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/README.md)

## X6-SCALE · Interface tests and a conditional exclusion theorem for causal extensions

**19 December 2026.** We checked all 976 possible pasts of one new maximal event in N25 and N26. With the old fields and equations fixed and a single ordinary S1 term added, no positive-weight extension satisfies stationarity in both the new time and the new weight. The report also tests the Python-causets interface, clock precision and a separate 1+1-dimensional ensemble. The two Lean drafts remain unchecked. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/) · [Theorem (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html#anbau) · [Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/README.md)

## X6-SCALE · Causal selection of the A7 branch at event 18

**19 December 2026.** Symmetric inputs preserve the tie under deterministic, relabelling-equivariant forward evolution. In N25 and N26, six balance equations determine the times and weights at events 8, 9 and 10 whenever a stationary continuation exists. In five certified neighbourhoods, the required magnitude of the source impulse difference on either asymmetric branch increases strictly with the later clock at 8. The exclusion of an exact random match assumes an independent, atomless choice of this clock. An endogenous clock remains possible. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/) · [Six-output theorem (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#schnitt) · [Research report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/README.md)

## X6-SCALE · Local origin of the A7 asymmetry at event 18

**19 December 2026.** With the source impulse difference left free, the S2 comparison rule admits both an equal response and two mirror solutions with the full A7 asymmetry in each of ten boundary problems on N25 and N26. The two orientations are related by exchanging the sources. The stationary equations leave the causal choice of a branch open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/) · [Existence proof (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#satz) · [Research report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/README.md)

## X6-SCALE · Axiom review and exclusion theorem for the proposed tanh coupling

**19 December 2026.** Replacing only the two active incoming links at reader 18 in the stationary S1 action by the proposed tanh law rules out all 22 original preparations, for every fixed positive response width. The proof includes the variation of both time-dependent couplings. The S1–S4 checks reproduce. The proposed S5–S6 predictions remain unverified. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/) · [Proof (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.html#paar) · [Research report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/README.md)

## X6-SCALE S4 · Does A7 require unequal couplings?

**19 December 2026.** Equal nonnegative constant couplings rule out all 22 reference cases with their original source impulses. A rule that treats the two sources symmetrically can recover the unequal response from their existing clocks. The origin of the impulse difference and the physical timing resolution remain open. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/README.md)

## X6-SCALE S3 · Minimal marking requirements

**19 December 2026.** On N25 and N26, marks at 1 and 3 suffice to identify all event roles from their causal past and the marks present at the event. Mark 3 alone suffices for link roles when the two source inputs are treated as an unordered pair. None of the 32 subsets of the five original marks determines the fixed asymmetric A7 coupling. Both orders share the same apparatus geometry. **P3 HOLD.**

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/README.md)

## X6-N16 · Step 2 · Two clocks and a joint phase

**19 December 2026.** Two response rules predict different signal rankings at stiffness κ = 0.25. The equilibrium model gives clock 6 a stronger phase contrast than clock 4. Sequential updates reverse that ranking. The two-qubit model assumes coherent phase transfer. Experimental verification remains open.

[Study (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/X6_N16_Zwei_Uhren.html) · [Reproduction package](research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/X6_N16_Zwei_Uhren_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/README.md)

## X6-SCALE S2 · Markings and couplings

**18 December 2026.** With the other layers fixed, three full stationary solutions per order recover all six modified direct couplings. Two detector rules agree on all 22 archived solutions. At half the smallest positive archived momentum difference, selecting the earlier clock rules out a solution in both orders. A detector with a finite response width calibrated on the archive admits one in each. Independent calibration remains open. **P3 HOLD.**

[Study and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Kopplungen.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Kopplungen.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/README.md)

## X6-SCALE S1 · The action for the discrete dust model

**18 December 2026.** A single action on a fixed, marked causal order yields the interior equations of Autonomy 7. Exchanging events 17 and 20 preserves the order but changes the required couplings. The unmarked order alone therefore cannot determine the fixed coupling matrix through a deterministic, relabelling-covariant rule. Two internal calculations agree on all 1,210 first derivatives across 22 solutions. **P3 HOLD.**

[Study and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/) · [Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/X6_SCALE_S1_Wirkung.html) · [PDF](research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/X6_SCALE_S1_Wirkung.pdf) · [Reproduction package](research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/X6_SCALE_S1_Pruefpaket.zip) · [Verification](research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/README.md)

## CST-DUST · Autonomy 7 · Can earlier events determine the weights at 16 and 19?

**18 December 2026.** In open variant A, even a fixed preparation admits multiple weights when the initial reactions are free. In a separate test the impulses at 17 and 20 vary across eleven preparations. Unless their difference is supplied in advance, a deterministic rule using only the allowed predecessor data can cover at most one of the eleven. Both N25 and N26 admit solutions in every case. **P3 HOLD.**

[Study and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/) · [Review (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/X6_Autonomie_7_Gutachten.html) · [Proof and reproducibility (DE)](research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/README.md)

## CST-DUST · Autonomy 6 · What can be known before event 21?

**18 December 2026.** With the same preparation data, admissible N25 and N26 solutions differ in at least one of the weights at events 16 and 19 by more than 0.00001227. Within each order, two solutions can share all times and weights in the strict causal past of event 21 while differing in all three initial reactions. The physical preparation of the weights remains open. **P3 HOLD.**

[Study and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/) · [Review (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/X6_Autonomie_6_Gutachten.html) · [Proof and reproducibility (DE)](research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/README.md)

## CST-DUST · Can N25 and N26 share all three initial reactions?

**18 December 2026.** In the open variant A of Autonomy 5, no triple of initial reactions works for both orders under identical preparation data. Whenever both orders admit solutions, at least one reaction differs by more than 0.00018962. The proof covers 76 input rows and 1,408 closed intervals spanning the full real range of W. The physical preparation law remains open. **P3 HOLD.**

[Study and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/) · [Interactive report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/X6_Anfangsreaktionen.html) · [Proof and reproducibility (DE)](research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/README.md)

## CST-DUST · The local clock at event 21

**13 December 2026.** On a free Google Colab CPU, the four studies reproduced all 59 output files byte for byte. The forward calculation requires four calibrated time values and a choice of root. All 4,608 residual intervals for the omitted equations exclude zero. The origin of the clock remains open. **P3 HOLD.** Independent replication is pending.

[Report and downloads (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/) · [Four studies (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/) · [Verification and independent review](research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/README.md)

## CST-DUST · Five factors of the N25 and N26 rank witnesses

**The sign of each selected 6×6 minor is exactly the sign of `y5−y6` on all 32 archived boxes.** Factoring the two 48-term polynomials leaves a strictly positive multiplier of this difference. At any stationary point with `y5≠y6`, the minor certifies rank six. If `y5=y6`, this minor vanishes and the full matrix may still have rank six. All 32 stationary ranks remain open.

Two exact expansions recover all 96 final coefficients. The interval calculations agree on 6,400 endpoints. All 32 tighter product intervals still contain zero. The next test concerns `density_w5 − density_w6` and has yet to run. **P3 remains on hold** with eight pilot radii and 60 checkpoints untested.

[Public report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/CST_DUST_Fuenf_Zeugenfaktoren.html) · [Study](research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/README.md) · [Proof](research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/theorie/Ergebnis.md) · [Results](research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/Ergebnisse.json) · [Original ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST_DUST_Fuenf_Zeugenfaktoren_Reproduktion.zip) · [Validation](research/rax_cqg/dust_collapse/reports/CST_DUST_Fuenf_Zeugenfaktoren_Validierung.json) · [Publication note and hashes](research/rax_cqg/dust_collapse/reports/CST_DUST_Fuenf_Zeugenfaktoren_Publikation.md) · [Next test](research/rax_cqg/dust_collapse/native_zeugenfaktoren_v0_1/Anschlussvertrag.md)

**CST-DUST · Previous study of stationary weight equality: w4=w5 in all 32 archived cases.** The fixed flow/weight follow-up is completed on the original `flow_y4` and `flow_y5` equations. After the already proved stationary restriction `y4=y5`, exact monic division gives `T_N=B_N(w4-w5)+E_N`, with `B_25=B_26=-8 y0+16 y1-9 y2+y3` and **E identically zero**. All **32 B-enclosures are strictly positive** on the unchanged archived boxes. Hence **w4=w5 on every corresponding stationary solution set**; no box is altered. The two prescribed comparisons `B=K` and `B=-K` are false in both orders.

Two independent exact implementations agree on **146 polynomial coefficient cells**, **20 identity checks**, **64 B/E evaluations per implementation**, **128 term records / 128 power steps**, and **960 interval-field occurrences / 1,920 endpoints**, with **zero differences**. The plan sealed **536 files** before execution; four phase seals bind the process, and all **six actual first science/comparison processes passed**. All **498 inherited source files** remain unchanged.

Two actual final read-only replays passed **12/12 stages each**, including the complete inherited C-rank study chain: **300.863178171 seconds** for the original and **300.339768132 seconds** for a fresh final-ZIP extraction. All **572 package files** stayed unchanged in membership, bytes, modification times and modes within each run; both final packages and their complete replay stdout agree byte for byte. Historical pending-replay and pre-publication fields retain their creation-time meaning; the separate observed validation records the completed final executions.

A read-only support audit finds neither `w4` nor `w5` in any of the **396 original C cells**. Substituting their equality alone therefore leaves C unchanged. **No new C-rank computation was performed; all 32 exact stationary C-ranks remain OPEN.** No physical or gauge-reduced degree count follows. The study above completes the factor analysis of the two fixed 48-term witnesses. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.**

[Public HTML report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/CST_DUST_Stationaere_Gewichtsdifferenz.html) · [Study and sources](research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/) · [Full result (DE)](research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/README.md) · [Standalone HTML source](research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/CST_DUST_Stationaere_Gewichtsdifferenz.html) · [Observed final replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Stationaere_Gewichtsdifferenz_Validierung.json) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Stationaere_Gewichtsdifferenz_Reproduktion.zip) · [Publication note and hashes](research/rax_cqg/dust_collapse/reports/CST_DUST_Stationaere_Gewichtsdifferenz_Publikation.md) · [Original witness-factor contract](research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/Anschlussvertrag.md)

**CST-DUST · Previous complete C-matrix study under y4=y5: generic rank 6 in both orders; all 32 exact stationary ranks remain OPEN.** The completed contract covers all **396 original C cells**: N25 is 32×6 and N26 is 34×6, with columns `q=(w7,w8,w9,w10,tau,W)`. The proved relation `y4=y5` is applied to the original, already differentiated C. Both restricted matrices retain **rank 6 over the rational function field**. Equal weights `w4=w5` were neither assumed nor proved in that study.

The predetermined elimination fixes one **48-term witness** per order. Every witness interval on the **32 unchanged archived boxes contains zero strictly**. These intervals certify neither stationary rank 6 nor a stationary rank drop. The upper bound 6 does not improve the bound from the six columns. Rank transfer to `D_q u` remains conditional on the inherited M-regularity and stationary existence.

Two independent exact implementations agree on **920 elimination identities**, **27,635 stored polynomial coefficient cells**, **32 witness evaluations per implementation**, **1,536 term records**, **9,216 power steps** and **32,288 interval-field occurrences / 64,576 endpoints**, with **zero differences**. Four phase seals bind the process; **461 files** were sealed before execution, and all **six actual first processes passed**.

Two actual final read-only replays passed **12/12 stages each**, including the inherited density-study chain: **146.327378352 seconds** for the original and **146.302882414 seconds** for a fresh final-ZIP extraction. All **493 package files**, including **428 preserved sources**, stayed unchanged in membership, bytes, modification times and modes within each run. Complete replay stdout is byte-identical. Historical pending-replay and pre-publication fields retain their creation-time meaning; the separate observed validation records the completed final executions.

That fixed flow/weight follow-up is now completed in the [stationary weight study](research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/README.md): strictly positive B and identically zero E prove `w4=w5` on all 32 inherited stationary solution sets. All 32 exact stationary C-ranks remain OPEN; the original contract and the historical study remain unchanged. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.**

[Study and sources](research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/) · [Full result (DE)](research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/CST_DUST_Vollstaendiger_C_Rang.html) · [Observed final replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Vollstaendiger_C_Rang_Validierung.json) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Vollstaendiger_C_Rang_Reproduktion.zip) · [Publication note and hashes](research/rax_cqg/dust_collapse/reports/CST_DUST_Vollstaendiger_C_Rang_Publikation.md) · [Original flow/weight contract](research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/Anschlussvertrag.md)

**CST-DUST · Previous density-equation result: stationary y4=y5 in all 32 archived cases.** The fixed `density_w4` / `density_w5` follow-up is completed using the original G rows 0/1 in both N25 and N26. Exact monic division gives `Hrho_N=K_N delta45+E_N`, with `K_25=K_26=16 y0-32 y1+18 y2-2 y3` and **E identically zero**. K is certified strictly negative on all **32 unchanged archived boxes**. Hence **delta45=0 on every corresponding stationary solution set**, and the previously fixed minor vanishes there.

The inherited stationary flow identity then implies **old R=0 on those same stationary sets**, as a logical consequence without a new R evaluation or factorization. The old R polynomial and its box intervals remain unchanged. A vanishing fixed minor does not establish a rank drop of the full matrix: **all 32 full-C rank statuses remain OPEN**. Equality `w4=w5` was not tested. These are finite mathematical stationarity statements with the inherited preparation and certificates.

Independent exact implementations agree on **86 polynomial coefficient cells**, with **94 separate identity-cell occurrences** checked, **64 K/E evaluations per implementation**, **128 monomial records / 128 power steps**, and **960 interval-field occurrences / 1,920 endpoints**, with **zero differences**. The plan sealed **395 files** before execution; four phase seals and six actual first processes passed. Two actual final **twelve-stage** read-only replays passed in **141.830285873 seconds** and **142.364015320 seconds**, for the original and a fresh ZIP extraction. All **423 package files**, including **369 preserved source files**, stayed unchanged in membership, bytes, modification times and modes; the complete replay stdout is identical.

That fixed follow-up for the **complete original C matrix under the proved stationary relation y4=y5** is now completed in the [full C-rank study](research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1/README.md): the restricted generic rank is 6 in both orders, while all 32 exact stationary ranks remain OPEN. The original density-study contract remains unchanged. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.** Historical pending-replay and pre-publication fields remain preserved; the separate observed validation documents the completed final runs.

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_dichtegleichungen_delta45_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_dichtegleichungen_delta45_v0_1/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html) · [Observed final replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json) · [Internal historical reference](research/rax_cqg/dust_collapse/native_dichtegleichungen_delta45_v0_1/Validierung.json) · [Original complete-C contract](research/rax_cqg/dust_collapse/native_dichtegleichungen_delta45_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Reproduktion.zip) · [Publication note and hashes](research/rax_cqg/dust_collapse/reports/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Publikation.md)

**CST-DUST · Earlier flow-equation test: exact identity, 32 decisions initially UNDECIDED.** The fixed follow-up for `delta45=y4-y5` is completed. The original `flow_y4` and `flow_y5` equations give the exact identity `H_N=A_N delta45+R_N` for N25 and N26. On all **32 unchanged archived boxes**, the certified enclosure of A is strictly positive. Each formal remainder has **eight nonzero terms**, while every stored remainder interval contains zero strictly in its interior. In that earlier flow-only test, neither registered criterion proved `delta45=0` or `delta45!=0` on the stationary solution set: its original result was **32 UNDECIDED, 32 rank OPEN**.

Independent exact implementations agree on **194 coefficient cells**, **64 A/R polynomial evaluations per implementation**, **464 term records**, and all **4,336 interval-field occurrences / 8,672 endpoint occurrences**, with **zero differences**. The new A/R intervals are enclosures; exact whole-box image sets are not claimed. A formally nonzero remainder need not be nonzero on the stationary solution set, and a single vanishing minor would not establish a drop in the full matrix rank.

Two actual final read-only replays passed all **twelve stages**, including the unchanged ancestor studies: **143.454270733 seconds for the original and 143.412052294 seconds for a fresh ZIP extraction**. All **369 package files**, including **310 preserved source files**, remained unchanged in membership, bytes, modification times and modes. The separately published observed validation records those completed runs; historical pre-publication and pending-replay statements inside the sealed package remain intact.

That fixed follow-up on the original `density_w4` and `density_w5` equations is now completed in the [density-equation study](research/rax_cqg/dust_collapse/native_dichtegleichungen_delta45_v0_1/README.md): strictly negative K and identically zero E prove stationary delta45=0 in all 32 cases; the fixed minor vanishes while the full matrix rank remains OPEN. The original contract and the earlier flow-only UNDECIDED records remain unchanged. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.** This publication adds no scientific extension to the sealed study.

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_delta45_stationaer_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_delta45_stationaer_v0_1/CST_DUST_Stationaere_Differenzgleichung.html) · [Observed final replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Stationaere_Differenzgleichung_Validierung.json) · [Original fixed density-equation contract](research/rax_cqg/dust_collapse/native_delta45_stationaer_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip) · [Publication note and hashes](research/rax_cqg/dust_collapse/reports/CST_DUST_Stationaere_Differenzgleichung_Publikation.md)

**CST-DUST · Fixed factor witnesses: exact whole-box ranges, all 32 stationary rank attempts OPEN.** The prescribed factor follow-up is completed for the same two witnesses and unchanged archived boxes. Both degree-six polynomials factor as `D_N=gamma_N W(y12-y9)(y11-y8)(y6-y7)(y4-y5)(y10-y14)`, with `gamma_25=-331776` and `gamma_26=-1048576`. An independent exact expansion verifies all **64 original coefficient cells**. Separate implementations agree on all **192 factor intervals, 352 term intervals and 32 final intervals**. In every box, only **f4=y4-y5** contains zero; the other five factors exclude zero. All new product intervals are strict subsets of the previous expanded intervals. Pairwise disjoint affine supports and distinct original slots prove that the products give the **exact ranges on the complete Cartesian boxes**. Each whole box therefore contains a zero of its fixed witness; this establishes neither a stationary zero nor a rank drop of the full matrix. All **32 stationary rank attempts remain OPEN**. Two actual final twelve-stage read-only replays passed, including a fresh ZIP, with all **310 files unchanged**, including **252 preserved source files**. Its fixed stationary difference-equation follow-up for `delta45=y4-y5` is now completed in the [stationary difference study](research/rax_cqg/dust_collapse/native_delta45_stationaer_v0_1/README.md): all 32 A-enclosures are positive, all remainder intervals contain zero strictly, and all 32 decisions remain UNDECIDED / rank OPEN. The original contract is retained unchanged. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.**

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_faktorzeugen_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_faktorzeugen_v0_1/CST_DUST_Faktorzeugen.html) · [Observed replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Faktorzeugen_Validierung.json) · [Deterministic validation reference](research/rax_cqg/dust_collapse/native_faktorzeugen_v0_1/Validierung.json) · [Original fixed delta45 contract](research/rax_cqg/dust_collapse/native_faktorzeugen_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Faktorzeugen_Reproduktion.zip) · [Publication note](research/rax_cqg/dust_collapse/reports/CST_DUST_Faktorzeugen_Publikation.md)

**CST-DUST · Six-argument dependence: generic rank six, 32 stationary attempts OPEN.** The published follow-up is completed for `q=(w7,w8,w9,w10,tau,W)` at a fixed early mathematical packet. All **396 entries** of the actual 32×6 and 34×6 partial derivative blocks agree between direct differentiation and an independent reconstruction from the original action edges, including **100 nonzero cells and 182 rational coefficient terms**. The prescribed exact elimination gives **generic rank six for both orders**. The two fixed degree-six witnesses each have 32 terms, but all **32 unchanged archived-state evaluations contain zero**: stationary rank six is **not certified**. That study proved neither a rank drop nor the cause of zero containment. All **1,024 term intervals and 32 final intervals** match exactly. Two final thirteen-stage read-only replays passed, including a fresh ZIP, with all **252 files unchanged** and **197 original source files preserved**. Its same-witness factor follow-up is now completed in the [factor-witness study](research/rax_cqg/dust_collapse/native_faktorzeugen_v0_1/README.md): only `y4-y5` is zero-containing in all 32 boxes, and the product intervals give the exact whole-box ranges; stationary rank remains OPEN. The original contract is retained. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.**

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_sechsargument_abhaengigkeit_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_sechsargument_abhaengigkeit_v0_1/CST_DUST_Sechsargument_Abhaengigkeit.html) · [Observed replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Sechsargument_Abhaengigkeit_Validierung.json) · [Deterministic validation reference](research/rax_cqg/dust_collapse/native_sechsargument_abhaengigkeit_v0_1/Validierung.json) · [Original fixed-factor contract](research/rax_cqg/dust_collapse/native_sechsargument_abhaengigkeit_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Sechsargument_Abhaengigkeit_Pruefpaket.zip) · [Publication note](research/rax_cqg/dust_collapse/reports/CST_DUST_Sechsargument_Abhaengigkeit_Publikation.md)

**CST-DUST · Exact local mixed boundary maps for N25 and N26.** The published symbolic follow-up is completed: the actual **32- and 34-equation systems**, their **2,180 unknown-Jacobian entries** and **1,188 input derivatives** are derived from the unchanged full action. Separate SymPy and rational sparse-polynomial implementations agree on all **7,406 polynomial cells and 5,535 coefficient terms**. The inherited interior and boundary-response certificates imply a regular mixed Jacobian at all **32 named stationary archive cases**: four early mathematical clock covectors can locally replace four late clock specifications. The maps retain **18 arguments**, including four late weights and two terminal inputs; their necessity or independent influence is not yet established. Two full eight-stage read-only replays passed, including a fresh ZIP, with all **197 files unchanged**. Its fixed six-argument follow-up is now completed in the [dependence study](research/rax_cqg/dust_collapse/native_sechsargument_abhaengigkeit_v0_1/README.md): both formal derivative blocks have generic rank six, while all 32 prescribed stationary witness attempts remain OPEN. The original contract is retained. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation and common N25/N26 image overlap NOT_PROVED.**

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1/CST_DUST_Gemischte_Randkarte.html) · [Observed replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Gemischte_Randkarte_Validierung.json) · [Deterministic validation reference](research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1/Validierung.json) · [Original six-argument dependence contract](research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Gemischte_Randkarte_Pruefpaket.zip) · [Publication note](research/rax_cqg/dust_collapse/reports/CST_DUST_Gemischte_Randkarte_Publikation.md)

**CST-DUST · All 32 prescribed boundary-response blocks certified.** The published fixed block-norm follow-up closes all eight previously open cases. Together with the 24 original determinant certificates, the prescribed 4×4 block is uniformly invertible in **32 of 32 named stationary archived cases**, giving rank four for the 4×10 target block. The largest exact norm bound is below **0.480659441851 < 1**. Separate internal implementations agree on **816 primary rational scalar values**, eight block hashes, eight decisions and eight signs. For N26/light, m=20,21 are negative while m=22,...,27 remain positive; no connected continuation or intermediate singularity is inferred. All original response intervals remain unchanged. Two complete read-only replays passed, including one from a fresh ZIP, with all **164 files unchanged**. Its symbolic mixed-boundary-map follow-up is now completed in the [N25/N26 mixed-map study](research/rax_cqg/dust_collapse/native_gemischte_randkarte_v0_1/README.md); the original contract remains preserved. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED; common complete physical initial preparation NOT_PROVED.**

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_randantwort_blocknorm_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_randantwort_blocknorm_v0_1/CST_DUST_Randantwort_Blocknorm.html) · [Observed replay evidence](research/rax_cqg/dust_collapse/reports/CST_DUST_Randantwort_Blocknorm_Validierung.json) · [Deterministic validation reference](research/rax_cqg/dust_collapse/native_randantwort_blocknorm_v0_1/Validierung.json) · [Original mixed-boundary-map contract](research/rax_cqg/dust_collapse/native_randantwort_blocknorm_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Randantwort_Blocknorm_Pruefpaket.zip) · [Publication note](research/rax_cqg/dust_collapse/reports/CST_DUST_Randantwort_Blocknorm_Publikation.md)

**CST-DUST · Mathematical boundary response: original determinant test.** The fixed early-clock response block has **uniform rank four in 24 of 32 archived cases**; the eight cases at m=20,21 remain **OPEN in that original test**, without a claim of rank deficiency. For both N25/N26 and both archive families, the six cases m=22,...,27 certify the same prescribed 4×4 minor: negative for heavy and positive for light. All **1,280 rational response intervals** and **32 determinant decisions** agree exactly between separate internal implementations. All **32 original full certificates** remain valid; their 160 existing image steps are replayed, with **zero new cuts**. The full stationary Schur response is symmetric and its direct early/late target block vanishes exactly. These are finite mathematical derivatives for the modified `archived_pairs` model, not a physical signal-propagation result. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN; physical boundary impulse, material transfer and retarded dynamics NOT_DERIVED.** The fixed block-norm follow-up is now completed in the [eight-case block-norm study](research/rax_cqg/dust_collapse/native_randantwort_blocknorm_v0_1/README.md): all eight obtain new certificates, giving 32 certified cases in total. The original test and contract remain preserved.

[Study and full result (DE)](research/rax_cqg/dust_collapse/native_randantwort_v0_1/README.md) · [Standalone HTML](research/rax_cqg/dust_collapse/native_randantwort_v0_1/CST_DUST_Mathematische_Randantwort.html) · [Validation](research/rax_cqg/dust_collapse/native_randantwort_v0_1/Validierung.json) · [Original fixed block-norm contract](research/rax_cqg/dust_collapse/native_randantwort_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Mathematische_Randantwort_Pruefpaket.zip) · [Publication checks](research/rax_cqg/dust_collapse/reports/CST_DUST_Mathematische_Randantwort_Publikation.md)

**CST-DUST · Early mathematical boundary covectors.** All **16 N25/N26 pairs** have different early clock covectors for every common held parameter tuple in their archived boxes, at the same terminal weight and positive scale. All **64 component differences** are uniformly separated from zero, with signs **(−,+,−,+)** for N26 minus N25. The four early weight covectors are exactly equal as polynomials in the shared early clocks. The smallest certified absolute clock-component separation is at least **0.000000054604921204** in the normalization `p_y=∂Q/38`; it is not a measured physical impulse. All **32 original full certificates** reproduce, and independent implementations agree exactly on **576 covector intervals**, 64 differences and **160 image steps**: 115 newly permitted and 45 historical steps. These are finite stationary results for the specified `archived_pairs` boxes and eight discrete terminal weights. Physical material transfer and boundary impulse remain **NOT_DERIVED; P3 HOLD, eight pilot radii and 60 checkpoints NOT_RUN**. Its mathematical boundary-response follow-up is now completed in the [boundary-response study](research/rax_cqg/dust_collapse/native_randantwort_v0_1/README.md): 24 uniform rank-four certificates and eight OPEN cases. The original contract remains preserved with the historical study.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/CST_DUST_Fruehe_Randkovektoren.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/README.md) · [Validation](research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/Validierung.json) · [Original boundary-response contract](research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Fruehe_Randkovektoren_Pruefpaket.zip) · [Publication checks](research/rax_cqg/dust_collapse/reports/CST_DUST_Fruehe_Randkovektoren_Publikation.md)

**CST-DUST · Complete reduced native gluing.** All **26 remaining free old equations** and their full 26×26 Jacobians are derived for N25/N26 under both old kernel variants: 104 equations, 2,704 symbolic Jacobian entries and **64 separate interval cases**. All **32 specified `pure_BD` archive boxes are excluded** by a strict free-weight equation; this does not exclude solutions outside those boxes. For `archived_pairs`, all **32 original full existence/uniqueness certificates reproduce uniformly over the held parameter boxes**, giving reduced existence in every case. Nine cases additionally prove uniqueness and regularity over the entire current old projection; the other 23 retain the precisely defined compatible-lift scope, without any claim of nonuniqueness. The common held collar contains early and late data and does not establish a physical initial-value problem. These certificates do not select the modified kernel as physically correct. Physical material transfer and boundary impulse remain **NOT_DERIVED; P3 HOLD, eight pilot radii and 60 checkpoints NOT_RUN**. Its early-boundary-covector follow-up is now completed in the [early mathematical boundary covector study](research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/README.md): all 16 paired clock covectors are uniformly separated, while the four early weight identities remain exact.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/CST_DUST_Reduzierte_Native_Verklebung.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/README.md) · [Validation](research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/Validierung.json) · [Original early-boundary-covector contract](research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Reduzierte_Native_Verklebung_Pruefpaket.zip) · [Publication checks](research/rax_cqg/dust_collapse/reports/CST_DUST_Reduzierte_Native_Verklebung_Publikation.md)

**CST-DUST · Exact native boundary relation of the birth blocks.** The actual free N25 and N26 birth variables have exactly one positive, strictly order-preserving conditional solution on an explicit admissible domain, and none outside it. All **32 complete old-clock boxes** lie inside that domain. Eliminating the new variables gives an **11-dimensional smooth embedded exact Lagrangian graph**; this mathematical covector has no derived physical impulse interpretation. An exact certificate at the free old clocks 15 and 16 excludes both stationary gluings from sharing the same complete old clocks and weights under the same old kernel and scale, even with distinct admissible positive terminal data. Smaller common initial preparations remain open, and conditional new-block solvability does not prove complete stationary gluing. Three independent audits reproduce, including **128 derivative identities**. Physical material transfer and boundary impulse remain **NOT_DERIVED**; **P3 HOLD, eight pilot radii and 60 checkpoints NOT_RUN**. Its reduced-gluing follow-up with **26 free old variables and 64 separate cases** is now completed in the [full reduced native gluing study](research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/README.md), with separate conclusions for the two old kernels.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/CST_DUST_Native_Randrelation.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/README.md) · [Validation](research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/Validierung.json) · [Original reduced-gluing contract](research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Native_Randrelation_Pruefpaket.zip) · [Publication checks](research/rax_cqg/dust_collapse/reports/CST_DUST_Native_Randrelation_Publikation.md)

**CST-DUST · Native consistency of two and three births.** The complete N23→N25 and N23→N26 action differences exclude an unchanged old stationary history when all old free equations are retained, the new weights are strictly positive and the clocks strictly preserve the order. The old free clock v15 receives a strictly negative additional variation in both extensions. The archived pair kernel differs from the pure geometric BD kernel on six old pairs; both complete variants are treated separately, and their identical extension differences do not identify their old stationary solutions. All exact audits reproduce, including **612 derivative comparisons**. Physical material transfer and boundary impulse remain **NOT_DERIVED**; **P3 HOLD, eight pilot radii and 60 checkpoints NOT_RUN**. Its conditional boundary follow-up is now completed in the [native boundary relation study](research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/README.md).

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/CST_DUST_Native_Mehrgeburtskonsistenz.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/) · [Validation](research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/Validierung.json) · [Original boundary contract](research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/Anschlussvertrag.md) · [Original offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Native_Mehrgeburtskonsistenz_Pruefpaket.zip) · [Publication checks and formula erratum](research/rax_cqg/dust_collapse/reports/CST_DUST_Native_Mehrgeburtskonsistenz_Publikation.md)

**Erratum for the preserved original package:** `audit_ordnung/ORDNUNG.md` §4 omits a plus sign between the two N26 birth terms. The correct sum is already present in the main report, code and result registers; the linked publication note states it explicitly.

**CST-DUST · Existing positive carriers and material preparation.** At the common source v21, the existing additional canonical apparatus gives exact mean responses **+8 in N25 and −18 in N26** at the second positive generation. This selection uses only the available past if source and positive material marks are available locally. N23 has no corresponding later positive read event; reading at the source itself gives −1 or 0 depending on the declared local send/read order. The 32 archived continuations differ from N23 in old clock and weight intervals: **480 exact disjointness certificates** exclude an unchanged complete shared history for these archived states in the fixed calibration, while a common solution from a smaller initial ideal remains unproved. **198 complete symplectic circuits and 198 covariance certificates** pass, with an independent analytic review of 84 Q/P maps and 12 full covariance datasets. The adopted full Gaussian preparation is an additional model resource. Physical material transfer remains **NOT_DERIVED** and the contact law is not fixed by the inspected model. **P3 HOLD; eight pilot radii and 60 checkpoints NOT_RUN.**

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/CST_DUST_Materieller_Anschluss_und_Kausale_Traeger.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/) · [Validation](research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/Validierung.json) · [Original native consistency contract](research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/Anschlussvertrag.md) · [Offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Materieller_Anschluss_und_Kausale_Traeger_Pruefpaket.zip)

**CST-DUST · Joint action and a later receiver.** The same external unit pulse at the common old source v21 produces exact responses **−1, +1 and +8** on N23, N25 and N26 at a uniformly defined later geometric receiver. The existing additional canonical apparatus reproduces these coefficients and stores a pointer record while retaining all momentum reactions. The native joint action has no direct dust–scalar coupling on a fixed order. A single appended positive native dust receiver at this point, with a strictly increasing clock, is excluded when the old stationary clocks and weights remain unchanged, their free equations are retained and no compensating forces are added. This does not exclude jointly readjusted histories or the separately declared apparatus. Under its inherited Gaussian reference preparation, pointer variances are about **5.4–5.7 × 10^11**; reliable physical classification is not established. Algebra and reproduction PASS; physical material transfer **NOT_DERIVED**. **P3 remains HOLD**, with eight pilot radii and 60 checkpoints **NOT_RUN**.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/CST_DUST_Gemeinsame_Wirkung_und_Materieller_Empfaenger.html) · [Study, exact audits and code](research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/) · [Validation](research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/Validierung.json) · [Next physical contract](research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/Anschlussvertrag.md) · [Offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Gemeinsame_Wirkung_und_Materieller_Empfaenger_Pruefpaket.zip)

**CST-DUST · Retarded source response and an incompatible shared receiver target.** The declared massless scalar test law on fixed orders reaches all 192 known-attachment targets. Exact certificates exclude all 96 paired-attachment and all 32 shared six-variant targets. Releasing only the old field target at event 11 makes the diagnostic problem solvable, with that field forced to 26 instead of 1. Late material events cannot causally reach the existing receivers. Independent implementations agree on all 147,264 response coefficients. Reproduction is PASS; the original shared target is FAIL_BY_EXACT_CERTIFICATE. P3 remains HOLD, with eight pilot radii and 60 checkpoints NOT_RUN.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/retardierte_quellenantwort_v0_1/CST_DUST_Retardierte_Quellenantwort.html) · [Study, exact certificates and code](research/rax_cqg/dust_collapse/retardierte_quellenantwort_v0_1/) · [Next physical contract](research/rax_cqg/dust_collapse/retardierte_quellenantwort_v0_1/Anschlussvertrag.md) · [Offline package](research/rax_cqg/dust_collapse/packages/CST_DUST_Retardierte_Quellenantwort_Pruefpaket.zip)

**CST-DUST · Can an early birth inform the preparation source?** All 32 early birth outcomes preserve the old free dust equations under the declared fixed preparation. All 672 scalar controls with a known continuation are feasible; all 224 sets of commands determined solely from the early prefix fail when the continuation is unknown. A restricted signature reader identifies the initial code with abstention in 19/96 of the reference runs. [Report, exact certificates and offline reproduction](research/rax_cqg/dust_collapse/fruehe_geburt_und_quellinformation_v0_1/)

**CST-DUST · Does the early code change classical growth from N23?** All three codes give identical weights to the three target orders under the tested Rideout–Sorkin growth rules. The N25 order predicted from N26 matches all 190 archived relations. [Report, exact weights and offline reproduction](research/rax_cqg/dust_collapse/wachstum_ab_n23_und_n25_kontrolle_v0_1/)

**CST-DUST · Can an early order code select the later dust geometry?** Three six-event prefixes encode a value that all 18 preparation sites can read. The tested interval action leaves the continuation undetermined. An externally fixed one-to-one assignment requires ten informed sites on each extended model. [Study, data and offline reproduction](research/rax_cqg/dust_collapse/anfangscode_und_spaetere_staubordnung_v0_1/) · [Initial valence study](research/rax_cqg/dust_collapse/modulo_3_anfangsvalenz_v0_1/)

**CST-DUST · How much information must reach the preparation sites?** With the existing noisy readings, one shared bit cannot distinguish the three finite geometries at arbitrarily small positive terminal weights. An externally supplied three-valued signal suffices when it informs at least eight of the 18 original sites and can affect both preparation sources and holding forces. [Report, certificates and offline replay](research/rax_cqg/dust_collapse/kausale_information_randsteuerung_v0_1/)

**CST-DUST · What happens as the terminal dust weight approaches zero?** Across 34 preparations the scalar boundary target is guaranteed at an absolute error of 0.000123314997767 per normalized reading. For arbitrarily small positive terminal weights, N26-heavy and N23-heavy can produce identical readings at all 18 sites while requiring incompatible controls. [Report, certificates and offline replay](research/rax_cqg/dust_collapse/messgrenze_bei_sinkendem_endgewicht_v0_1/)

**CST-DUST · How precise must the dust-current readout be?** On the 26 finite preparations tested, the scalar boundary target is guaranteed at an absolute error of 0.000493 per normalized reading. At 0.000494 two preparations can give identical readings at all 18 sites while requiring incompatible commands. [Transfer tests, report and offline replay](research/rax_cqg/dust_collapse/transfer_und_messaufloesung_v0_1/)

**CST-DUST · Can dust current and clocks prepare the scalar boundary?** Actuation at occupied sites reaches the same target on both receiver attachments of each finite prefix. In a retrospective transfer test, calibration on series 21 covered all four held-out series 20 preparations at a normalized readout error of 1/1024. The reverse transfer covered one of four at nominal readings. P3 remains on hold. [Report, data and replay](research/rax_cqg/dust_collapse/randpraeparation_aus_staubstrom_und_uhr_v0_1/)

**CST-DUST · What holds an earlier field fixed as a causal set grows?** Five reproducible studies follow the receiver from the model-clock test to scalar backreaction. In the massless control, two continuations of the same prepared field require different holding forces at the source, with an exact difference of 5/896 in the declared units. P3 remains on hold. [Reports, code and offline packages](research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/)

**CST-DUST · Can a receiver detect a model-clock offset?** An ideal sensor distinguishes all 30 cases across ten finite preparations when the absolute error per contact is at most 1/131072. With twice that error, each of the 20 shifted settings can produce the same reading as its synchronous control. A finite load on the side contact disturbs stationarity in all 30 cases. Calibration to physical dust proper time remains open.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/n25_n28_uhrenversuch_am_seitenort_v0_1/CST_DUST_Uhrenversuch.html) · [Code and data](research/rax_cqg/dust_collapse/n25_n28_uhrenversuch_am_seitenort_v0_1/) · [ZIP](research/rax_cqg/dust_collapse/packages/CST_DUST_Uhrenversuch_Pruefpaket.zip)

**CST-DUST · Can two current readings distinguish event 21 from an empty neighbour?** In ten finite preparations, two separately addressed channels distinguish the occupied event from a causally incomparable empty site with the same model clock reading. In both flat N25 controls the same readings and all 25 material-side labels fit two shells whose areas differ by a factor of four. P3 remains on hold.

[Report (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/n25_n28_seitensignal_an_ereignis_21_v0_1/CST_DUST_Seitensignal_an_Ereignis_21.html) · [Code and data](research/rax_cqg/dust_collapse/n25_n28_seitensignal_an_ereignis_21_v0_1/) · [ZIP](research/rax_cqg/dust_collapse/packages/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip)

**CST-DUST · Can dust continue beyond event 21?** Two finite preparations with a prescribed future boundary admit eight certified stationary solutions. Connecting to an existing late boundary preserves the instrument links in 1,888 configurations. All are excluded on both field branches within the tested clock intervals. The other 560 connections to boundary event 7 lose a direct instrument link. P3 remains on hold.

With a prescribed boundary (DE) · [Report](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/n25_n26_materielle_fortsetzung_v0_1/CST_DUST_Staubball_N25_N26.html) · [Code and data](research/rax_cqg/dust_collapse/n25_n26_materielle_fortsetzung_v0_1/) · [ZIP](research/rax_cqg/dust_collapse/packages/CST_DUST_Staubball_N25_N26_Pruefpaket.zip)

With an existing boundary (DE) · [Report](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/n24_n25_seitlicher_randanschluss_v0_1/CST_DUST_Seitlicher_Randanschluss.html) · [Code and data](research/rax_cqg/dust_collapse/n24_n25_seitlicher_randanschluss_v0_1/) · [ZIP](research/rax_cqg/dust_collapse/packages/CST_DUST_Seitlicher_Randanschluss_Pruefpaket.zip)

**CST-DUST methods paper.** Can a stationary dust field continue beyond its last occupied event in the measurement window? Six integer witnesses cover the 58 residual N28 cases. A growing stationary family with empty receivers has a vanishing fraction of comparable pairs. Both results and their scope are derived in the paper. [Read in English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/methods/dust-ball-methods.html) · [Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/methods/staubball-methoden.html) · [Shell measurement checks (DE)](research/rax_cqg/dust_collapse/methods/collar_measurement/README.md)

**CST-DUST · Boundary current at event 2.** On the light N23 preparation the clock-only boundary law calibrated on the heavy preparation predicts 0.757196, while the fields give 2.172304. With the heavy boundary clocks fixed and all four late boundary weights reduced to one quarter, the scaling law predicts 1.8924545211. An independent 26-equation solve agrees within two billionths in raw current units. After the boundary drive is changed, all 300 mixed N28 attachments of the fourth heavy starting configuration remain excluded within the tested interior clock ranges. P3 remains on hold.

[Read in browser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-Y2-Randantwort.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-Y2-Randantwort.pdf) · [Derivation and verification code](research/rax_cqg/dust_collapse/y2_randantwort_v0_1/README.md) · [Exact results](research/rax_cqg/dust_collapse/y2_randantwort_v0_1/Ergebnisse.json) · [Offline package](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST-DUST-Y2-Randantwort-Pruefpaket.zip)

**CST-DUST · Stationary preparations and coarse-graining.** The 1,200 excluded N28 attachments form a specific mixed chain. The same heavy N23 preparation admits a stationary dust-field extension to N28 with five mutually incomparable empty receivers. The report gives the construction and identifies which solution maps have been proved. P3 remains on hold.

[Read in browser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.html) · [PDF](research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.pdf) · [Read on GitHub](research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.md)

**CST-DUST · Clock balance excludes the 58 remaining N28 chains.** For the four heavy N25 starting configurations, all 1,200 tested attachments of one empty event followed by two positive events, with the last event terminal, are now excluded at the archived boundary intervals and an additional interior clock tolerance of ±1/1024. In each of the 58 previously open cases, at least one free clock has a current imbalance greater than 0.00024 in absolute value in the raw model units. P3 remains on hold.

[Read in browser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N28-Gemeinsame-Uhrbilanz.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N28-Gemeinsame-Uhrbilanz.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/README.md) · [58 case certificates (JSON)](research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/Ergebnisse.json) · [Offline package (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST-DUST-N28-Gemeinsame-Uhrbilanz-Pruefpaket.zip)

**Earlier test (PR #439) · Can dust continue past the heavy receiver?** For the four heavy N25 cases from PR #438, a positive first successor cannot satisfy its density equation and the causal clock order at an additional interior clock tolerance of ±1/1024 with the archived boundary intervals. This excludes every finite extension made entirely of positive events strictly after the receiver. Allowing empty events still rules out all 600 N27 attachments. At N28, 58 of the 1,200 tested attachments of a chain with an empty event followed by two positive events were left open by that test. P3 remains on hold.

[Read in browser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N27-Erster-Nachfolger.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N27-Erster-Nachfolger.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/n27_erster_nachfolger_v0_1/README.md) · [58 cases left open in PR #439 (JSON)](research/rax_cqg/dust_collapse/n27_erster_nachfolger_v0_1/Offene_N28.json) · [Offline package (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST-DUST-N27-Erster-Nachfolger-Pruefpaket.zip)

**Earlier test (PR #438) · Stationary dust equations exclude the seven remaining N25 attachments.** With the eight boundary clocks and weights in their archived intervals, all 42,114 tested attachments per preparation are excluded even when the old interior clocks vary by an additional ±1/128. At ±1/1024, adding events strictly after the receiver preserves the density contradiction for the three light cases. For the four heavy cases, all 48 ways of adding a single positive terminal successor are excluded. That test left the heavy cases with multiple successors open. P3 remains on hold.

[Read in browser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N25-Anbindungen.html) · [PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/reports/CST-DUST-N25-Anbindungen.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/n25_dichte_und_uhrbilanz_v0_1/README.md) · [Offline package (ZIP)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/packages/CST-DUST-N25-Anbindungen-Pruefpaket.zip)

**Earlier test (PR #437) · Can a side path carry dust past event 21?** On each of the two archived N23 preparations, the stationary equations exclude all 42,114 tested attachments with two new positive events and a common terminal receiver. With each old clock allowed to move by an additional ±1/1024, that test left four attachments on the heavy branch and three on the light branch unresolved. All require insertion before old events 9 and 10. P3 remains on hold.

[Read both pages on GitHub](research/rax_cqg/dust_collapse/reports/N25-Seitliche-Anbindung/README.md) · [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-N25-Seitliche-Anbindung.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/n25_seitliche_anbindung_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-N25-Seitliche-Anbindung-Pruefpaket.zip)

**CST-DUST · Can dust continue past event 21?** For both stationary N23 preparations, the dust equations rule out a positive continuation through one or two new events exclusively to the future of event 21 within the tested clock ranges. The calculation covers all 36 single-event attachments and all 495 successive pairs per preparation. In separate classical collapse controls, two calibrated rows of material probes enclose the radius within ±5% in all six mass–time cases and reject the misplaced reflector. P3 remains on hold.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-P3-Ereignis-21-Fortsetzung-und-Materialgrenze.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/p3_ereignis_21_fortsetzung_und_materialgrenze_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-P3-Ereignis-21-Fortsetzung-und-Materialgrenze-Pruefpaket.zip)

**CST-DUST · Which event marks the comoving dust surface?** On N22, passage through the early measurement window depends on whether a dust path may skip empty events. On N23, event 21 is the only occupied event in the window and has no successor. Two added empty events can receive its signal while satisfying the tested dust equations. In a separate classical collapse model, radar and distances between four comoving material markers give compatible areas in six mass–time cases. The material surface on N22 and N23 is still unidentified. P3 remains on hold.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-P3-Schritt-3-Flaeche-der-Stauboberflaeche.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-P3-Schritt-3-Flaeche-der-Stauboberflaeche-Pruefpaket.zip)

**CST-DUST · Can the same mass calibration be used on N22 and N23?** After one calibration on the nominal light N22 preparation, the action current reads 0.997307 for a unit model dose on the N22 reference branch and 0.934594 on the stationary N23 branch. Even the best common gain for this current misses the 2% target across the tested model states. A separate classical control recovers masses 1 and 4 from two stations outside the dust. An independently measured positive mass on the same causal-set preparations is still missing. P3 remains on hold.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-P3-Schritt-2-Unabhaengige-Masseneichung.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/p3_schritt_2_unabhaengige_masseneichung_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-P3-Schritt-2-Unabhaengige-Masseneichung-Pruefpaket.zip)

**CST-DUST · Which event can be born next at prefix 1564?** The archived constraints admit every linear share strictly between zero and one for branch A. At the same marked prefix, A would precede two existing events and B can be born next. Direct and two-step transport agree on all 353 marked outcomes per initial carrier and parameter in a finite growth model. The physical growth law and dust surface area remain open. The eight physical pilot radii and 60 P3 checkpoints are `NOT_RUN`.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Praefix-1564-Geburt-und-Gewichtsbereich.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/praefix_1564_geburt_und_gewichtsbereich_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Praefix-1564-Geburt-und-Gewichtsbereich-Pruefpaket.zip)

**CST-DUST · Predicting the first signal at a collapsing dust boundary.** For prescribed masses ¼, 1 and 4, the classical control predicts a 5.58%, 21.82% and 68.11% chance of receiving a signal by 7/16 of the reference time. A separately implemented numerical calculation reproduced the predictions. Direct transport and transport through an intermediate cut agree when earlier signals still in transit are retained. The physical CST transition rule and external H7 replication remain open.

[H7 replication task without answers (ZIP)](research/rax_cqg/dust_collapse/packages/H7-Replikationsauftrag-ohne-Ergebnis.zip) · [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Schritt-3-Dynamik-und-H7.pdf) · [Derivation, data and code](research/rax_cqg/dust_collapse/schritt_3_dynamik_und_h7_v0_1/README.md) · [Offline package with results (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Schritt-3-Dynamik-und-H7-Pruefpaket.zip)

**CST-DUST · Density and material measurements in the N23 radius comparison.** In a fixed flat control region the unmarked event order has the same distribution for radii 1024 and 2048 at all four tested densities. When each new event reports its material side, the result depends on how many events are sampled. With 12 additional events on average, 94.73% of matched worlds differ in at least one report and a reader given a single world selects the correct radius in 81.76% of held-out trials. With 128 events on average it selects the correct radius in 4088 of 4096 trials. The eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Dichte-und-Materialkanal-im-Radiusvergleich.pdf) · [Derivation and code](research/rax_cqg/dust_collapse/dichte_und_materialkanal_im_radiusvergleich_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Dichte-und-Materialkanal-im-Radiusvergleich-Pruefpaket.zip)

**CST-DUST · Four material markers measured by radar.** Twelve round-trip times constrain all six chords between four markers on a static or uniformly contracting spherical shell. At a clock resolution of 1/4096, all 24 prescribed controls distinguish full coverage from a single ideal cap covering 64.05% of the shell, across the joint timing uncertainty. At coarse resolution, the two coverage models can give identical records. The early N23 archive has too little time for this calibration at either reference radius. The eight physical pilot radii and 60 P3 checkpoints are `NOT_RUN`.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Viermarkenregister-mit-Radarintervallen.pdf) · [Derivation and code](research/rax_cqg/dust_collapse/viermarkenregister_mit_radarintervallen_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Viermarkenregister-mit-Radarintervallen-Pruefpaket.zip)

**CST-DUST · Four markers on a partially observed dust shell.** Four tetrahedrally arranged markers distinguish full coverage from any single ideal cap covering 64.05% of a round shell, provided each emission and the end of its reception window are recorded. The N23 window cannot collect all four reports from any of the nine candidate groups. The six N35 controls admit a later collector, but their near echoes sample a small angular patch. The eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`.

[Report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Vier-Materialmarken-und-Kappenpruefung.pdf) · [Derivation and code](research/rax_cqg/dust_collapse/vier_materialmarken_und_kappenpruefung_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Vier-Materialmarken-und-Kappenpruefung-Pruefpaket.zip)

**CST-DUST · Measuring the area of a partially observed dust shell.** In spherical controls, a calibrated event count and a short radial radar pulse give an area interval. With independent angular probes, the readout distinguishes a classical shell observed over 64.05% of its solid angle from a smaller shell fully observed. In the early fixed-centre N23 model, signals from old events can reach at most 51.94% of directions on the heavy branch and 51.11% on the light branch. The eight physical pilot radii and 60 P3 checkpoints are `NOT_RUN`.

- **Shell area** · [report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Schalenflaeche-aus-Zaehlungen.pdf) · [derivation and code](research/rax_cqg/dust_collapse/schalenflaeche_aus_zaehlungen_v0_1/README.md) · [offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Schalenflaeche-aus-Zaehlungen-Pruefpaket.zip)
- **Angular coverage and N23 reach** · [report (PDF)](research/rax_cqg/dust_collapse/reports/CST-DUST-Winkelakzeptanz-und-N23-Reichweite.pdf) · [derivation and code](research/rax_cqg/dust_collapse/winkelakzeptanz_und_n23_reichweite_v0_1/README.md) · [offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST-DUST-Winkelakzeptanz-und-N23-Reichweite-Pruefpaket.zip)

**CST-DUST · Predicting echoes from a marked dust surface.** The N23 archive contains no complete echo before event 17. In nine classical dust-ball controls, three early replies and a calibrated clock at 4,096 ticks per unit of proper time predict the later round-trip duration to within 1.072% and the model-dependent areal radius to within 1.353%. With a radial 1+1-dimensional chain clock, both estimates reach the 5% target in 163 of 288 trials at the highest tested density. The eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`. [Report (PDF)](research/rax_cqg/dust_collapse/reports/N23-Fruehe-Schalenechos-und-Kettenuhr.pdf) · [Derivation and reproduction](research/rax_cqg/dust_collapse/n23_fruehe_schalenechos_und_kettenuhr_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/N23-Schalenechos-Vorlauf-Pruefpaket.zip)

**CST-DUST N23 · A station clock and echoes from occupied dust events.** A passive scattering rule gives a positive matter contribution at all 36 receiver marks in the six N35 orders. In eight flat N23 controls, event 18 gives the first return. For the moving station on the heavy preparation, the first return is registered at tick 98 or 74 in two embeddings with the same intrinsic order and fields. With only those shared data, the worst-case relative error for the continuous first reception time exceeds 14.04%. The eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Stationsuhr_und_Materieecho.pdf) · [Derivation and reproduction](research/rax_cqg/dust_collapse/n23_stationsuhr_und_materieecho_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Stationsuhr_und_Materieecho_Pruefpaket.zip)

**CST-DUST N23 · Six early near echoes and the receiver clock.** In six flat controls, a pulse sent from event 17 yields six directional near echoes before the last archived clock reading. With a known contraction rate of 1/8 and reception-time error at most 0.00005, the radius error stays below 2.94% without supplying the centre. A seventh echo tests the prediction. With the archived fields held fixed, the stationary dust equations force zero dust weight at all twelve added contact and reception events and leave their times free. The eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Fruehe_Nahechos_und_Empfangsuhren.pdf) · [Derivation and reproduction](research/rax_cqg/dust_collapse/n23_fruehe_nahechos_und_empfangsuhren_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Fruehe_Nahechos_und_Empfangsuhren_Pruefpaket.zip)

**CST-DUST N23 · Testing the dust centroid and measuring radius with radar echoes.** On both stationary branches, the 19 positive event weights give a centroid incompatible with the recorded material-side labels in every admissible flat embedding. For a static centre, two simulated light pulses with near and far returns recover the radius when the constant contraction rate is known. Three pulses recover both radius and rate, with a fourth testing the prediction. At reception-time errors up to 0.001, the radius error stays below 4.282% in the 18 unknown-rate controls. Physical echo times and independent mass calibration remain open. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Zentrumspruefung_und_Radarechos.pdf) · [Derivation and reproduction](research/rax_cqg/dust_collapse/n23_zentrumspruefung_und_radarechos_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Zentrumspruefung_und_Radarechos_Pruefpaket.zip)

**CST-DUST N23 · Flat embeddings and radius readout.** Each stationary clock solution from PR 422 admits a flat embedding that reproduces all 253 event pairs. In an explicit family with a free sphere centre, every radius R ≥ 1024 gives the same event, slice and path readings. With calibrated positions and an independently supplied centre accurate to 0.45 model units, the relative radius error in these controls is below 4.51%. The physical radius and independent mass calibration remain open. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Einbettung_und_Radiusauslese.pdf) · [Derivation and reproduction](research/rax_cqg/dust_collapse/n23_einbettung_und_radiusauslese_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Einbettung_und_Radiusauslese_Pruefpaket.zip)

**CST-DUST N23 · A stationary probe with two coupled links.** With only link 22→21 changed, the tested order admits no stationary probe in the early clock window for any real coupling. Changing 22→7 at the fixed future boundary as well yields a stationary solution inside the early clock window for each preparation at the same added coefficients (100, −89/8). At the archived spatial coordinates the new clocks change the causal classification of 23 of 231 old event pairs in the heavy preparation and 22 in the light preparation. The physical radius readout and P3 remain open. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Stationaere_Sonde_mit_zwei_Links.pdf) · [Reproduction](research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Zwei_Link_Sonde_Pruefpaket.zip)

**CST-DUST N23 · Driven link probe and radius uncertainty.** On the order induced by the two N22 probe paths, driving the new clock alone cannot restore stationarity for either preparation. With the additional action term λw₂₁(Y₂₁−Y₂₂)², stationarity is excluded for every λ ≤ 68/13. That study left larger values open. In the flat control, spheres of half-time radii 49/31 and 357/200 give the same eight link bits throughout the shared clock band. Any common estimate has at least 6.07% relative error for one sphere. All eight physical pilot radii and 60 P3 checkpoints remain `NOT_RUN`. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Linkkopplung_und_Radiusgrenze.pdf) · [Reproduction](research/rax_cqg/dust_collapse/n23_linkkopplung_und_radiusgrenze_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Linkkopplung_Pruefpaket.zip)

**CST-DUST N22 · Link probes for the two original control spheres.** In a shared band of relative clock time, two of eight paths distinguish the original radii 1 and 1.785 for both preparations when an ideal detector can read the local material side. A free, empty probe at the two selected sampling sites is excluded by the N23 field equations. [Report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Linksonden_und_Radiusvergleich.pdf) · [Reproduction](research/rax_cqg/dust_collapse/n22_linksonden_und_radiusvergleich_v0_1/README.md) · [Offline package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Linksonden_Pruefpaket.zip)

**CST-DUST N22 · Can a quantum pointer distinguish the two radii?** At fixed preparation the archived fields give exactly the same action for radii 1 and 1.785. A probe coupled to the 17→18 term responds to the heavy and light preparations. Its response is identical for both radii within each preparation. The physical inside/outside entropy remains undetermined. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Quantenpixel_und_Radiusinformation.pdf) · [Python reproduction](research/rax_cqg/dust_collapse/n22_quantenpixel_und_radiusinformation_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_Quantenpixel_N22_Pruefpaket.zip)

**CST-DUST · Probe geometry and dust vacuum on N22–N24.** All 1,514 order/preparation cases with one positive successor exclude the three proposed free probes at the midpoint. A separate dust preparation on N22 gives exactly zero current on all 152 causal pairs. In a flat geometric control, two spheres of radii 1 and 1.785 give the same three probe readings throughout the clock window. All eight physical pilot radii and all 60 P3 checkpoints remain `NOT_RUN`. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Sondengeometrie_und_Vakuumkontrolle.pdf) · [Reproduction and certificates](research/rax_cqg/dust_collapse/n22_n24_sondengeometrie_und_vakuumkontrolle_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_Sondengeometrie_und_Vakuumkontrolle_Pruefpaket.zip) · [Area and mass calibration review](research/rax_cqg/dust_collapse/n22_pruefung_flaechen_und_masseneichung_v0_1/README.md)

**CST-DUST N25 · Additional ancestors of the future anchor.** The coupled equations exclude a stationary early-window contact with partner 18 or 19 in all 748 cases with one additional old ancestor of event 24 and all 3,366 cases with two. Each of the 4,114 rational certificates covers both boundary preparations. With three additional old ancestors, 10,272 cases per preparation await a field test. All eight physical pilot radii and all 60 P3 checkpoints remain NOT_RUN. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N25_Erweiterte_Vergangenheit_des_Zukunftsankers.pdf) · [One additional ancestor (TSV)](research/rax_cqg/dust_collapse/n25_erweiterte_vergangenheit_des_zukunftsankers_v0_1/Fallregister_Stufe1.tsv) · [Two additional ancestors (TSV)](research/rax_cqg/dust_collapse/n25_erweiterte_vergangenheit_des_zukunftsankers_v0_1/Fallregister_Stufe2.tsv) · [Proof and offline reproduction](research/rax_cqg/dust_collapse/n25_erweiterte_vergangenheit_des_zukunftsankers_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N25_Erweiterte_Vergangenheit_des_Zukunftsankers_Pruefpaket.zip)

**CST-DUST N24/N25 · Future anchors for terminal empty probes.** Adding a single positive successor to a terminal N23 probe contradicts its clock equation in all 23,356 extensions. With two successors, the coupled equations exclude all 175 orders in which the last anchor has the smallest possible old past for partner 18 or 19. Both boundary preparations were checked. The 60 physical P3 checkpoints remain NOT_RUN. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N24_N25_Zukunftsanker.pdf) · [N24 register](research/rax_cqg/dust_collapse/n24_n25_zukunftsanker_terminaler_sonden_v0_1/N24_Register.tsv) · [N25 register](research/rax_cqg/dust_collapse/n24_n25_zukunftsanker_terminaler_sonden_v0_1/N25_Register.tsv) · [Proof and offline reproduction](research/rax_cqg/dust_collapse/n24_n25_zukunftsanker_terminaler_sonden_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N24_N25_Zukunftsanker_Pruefpaket.zip)

**CST-DUST N23 · All single-event extensions by an empty probe.** For both boundary preparations, none of the 2,657 extensions of the specified N22 order places the new probe and a positive event in the early window as a causally incomparable pair with a common positive past and future anchor. For 279 terminal extensions per preparation, the probe and matter can occupy the same window. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Alle_Anbindungen_der_leeren_Sonde.pdf) · [Full case register (TSV)](research/rax_cqg/dust_collapse/n23_alle_anbindungen_der_leeren_sonde_v0_1/Gesamtregister.tsv) · [Proof and offline reproduction](research/rax_cqg/dust_collapse/n23_alle_anbindungen_der_leeren_sonde_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Alle_Anbindungen_der_leeren_Sonde_Pruefpaket.zip)

**CST-DUST N23 · Distance from the early measurement window.** Across all stationary branches of the 25 selected orders and both boundary preparations, an empty probe 22 and a positive-weight event cannot both lie in the early window. When the probe lies inside, every positive event stays at least 1/1280 of a normalized clock unit away from the window. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Abstand_zum_fruehen_Messfenster.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n23_abstand_zum_fruehen_messfenster_v0_1/Fallregister.tsv) · [Proof and offline reproduction](research/rax_cqg/dust_collapse/n23_abstand_zum_fruehen_messfenster_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Abstand_zum_fruehen_Messfenster_Pruefpaket.zip)

**CST-DUST N23 · Stationary empty probe with coupled interior fields.** For each of the two boundary preparations from PR 412, five of the 25 orders selected in PR 413 admit a stationary empty probe in the early window. The field equations exclude the other 20 orders in the tested sector. Only empty events lie in the window on the certified solution branches. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N23_Gekoppelte_Innenfelder_und_leere_Sonde.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n23_gekoppelte_innenfelder_und_leere_sonde_v0_1/Fallregister.tsv) · [Stationary field intervals (JSON)](research/rax_cqg/dust_collapse/n23_gekoppelte_innenfelder_und_leere_sonde_v0_1/Stationaere_Feldboxen.json) · [Offline reproduction](research/rax_cqg/dust_collapse/n23_gekoppelte_innenfelder_und_leere_sonde_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N23_Gekoppelte_Innenfelder_und_leere_Sonde_Pruefpaket.zip)

**CST-DUST N22 · Outer matter boundary and N23 probes.** Two contracting spheres of radii 1 and 2 reproduce the same 22 sampled events in the flat-spacetime control. Three probe trajectories distinguish their boundaries. The discrete field equations exclude each proposed free event in the early window for both preparations. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Aeussere_Materiegrenze_und_N23_Sonden.pdf) · [Probe register (TSV)](research/rax_cqg/dust_collapse/n22_aeussere_materiegrenze_und_n23_sonden_v0_1/Sondenregister.tsv) · [N23 field equations (JSON)](research/rax_cqg/dust_collapse/n22_aeussere_materiegrenze_und_n23_sonden_v0_1/Sonden_auf_N23.json) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_aeussere_materiegrenze_und_n23_sonden_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Aeussere_Materiegrenze_und_N23_Sonden_Pruefpaket.zip)

**CST-DUST N22 · Initial charge and two-mass comparison.** On the tested order, the fixed late boundary fields exclude a sixteenfold reduction of the reference charge. After dividing the four late weights by 16, four of six preparatory tests place both model mass estimates within 2% of 1/4. Two of those retain matter–empty contacts in the early measurement window. The physical mass calibration and radius measurement remain open. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Anfangsladung_und_Zwei_Massen_Transfer.pdf) · [Comparison pair (JSON)](research/rax_cqg/dust_collapse/n22_anfangsladung_zwei_massen_transfer_v0_1/Vergleichspaar.json) · [Transfer register (TSV)](research/rax_cqg/dust_collapse/n22_anfangsladung_zwei_massen_transfer_v0_1/Transferregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_anfangsladung_zwei_massen_transfer_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Anfangsladung_und_Zwei_Massen_Transfer_Pruefpaket.zip)

**CST-DUST N22 · Early radius pilot.** The classical shell reader separates both masses within 5% at half the reference time. Across 81 N22 cases the tested residence-time rule tracks at most 28.207% of the model mass on both sides of the cut. All eight physical radius values in the pilot remain open. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Frueher_Radiuspilot_Massentransport_auf_N22.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n22_frueher_radiuspilot_massentransport_v0_1/Fallregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_frueher_radiuspilot_massentransport_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_Frueher_Radiuspilot_Massentransport_auf_N22_Pruefpaket.zip)

**CST-DUST N22 · Shared late boundary momenta.** With the same sender past and four early momenta, clock 21 distinguishes all three sources for each of six pairs of prescribed late momenta. Throughout the certified region, three common late momenta imply equal sources. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Gemeinsame_spaete_Randimpulse.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n22_gemeinsame_spaete_randimpulse_v0_1/Fallregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_gemeinsame_spaete_randimpulse_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Gemeinsame_spaete_Randimpulse_Pruefpaket.zip)

**CST-DUST N22 · Shared future boundary values.** On order 216141/229383/0/+ with the same sender past and four early clock momenta, any two of seven future boundary coordinates can take their zero-source values for all three sources. Throughout the certified region, two different sources must differ in at least five coordinates. For adjacent source values, at least one of the three future clocks shifts by more than 4.276 × 10⁻⁶ local clock units. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Gemeinsame_Zukunftsrandwerte.pdf) · [Pairs (TSV)](research/rax_cqg/dust_collapse/n22_gemeinsame_zukunftsrandwerte_v0_1/Paarregister.tsv) · [Triples (TSV)](research/rax_cqg/dust_collapse/n22_gemeinsame_zukunftsrandwerte_v0_1/Dreierregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_gemeinsame_zukunftsrandwerte_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Gemeinsame_Zukunftsrandwerte_Pruefpaket.zip)

**CST-DUST N22 · Source readout with a matched sender past.** On order 216141/229383/0/+, clock 21 distinguishes all three source values when the clocks and dust weights at all four predecessors of the sender and the four early clock momenta agree exactly. Two future boundary clocks and three future boundary weights are solved for each source. Whether the source can be switched with independently fixed future boundary data remains open. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Gleicher_Sendervorlauf_und_Randimpulse.pdf) · [Test register (TSV)](research/rax_cqg/dust_collapse/n22_gleicher_sendervorlauf_und_randimpulse_v0_1/Versuchsregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_gleicher_sendervorlauf_und_randimpulse_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Gleicher_Sendervorlauf_und_Randimpulse_Pruefpaket.zip)

**CST-DUST N22 · Reading the source at the common successor.** On order 216141/229383/0/+, with zero pointer momenta, receiver clock 21 distinguishes three stationary source preparations over the full drift interval [−10⁻⁶, +10⁻⁶]. Clock 15 in the sender’s strict past also separates the three preparations. A signalling test with the same complete past remains open. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Quellenauslese_am_gemeinsamen_Nachfolger.pdf) · [Drift register (TSV)](research/rax_cqg/dust_collapse/n22_quellenauslese_am_gemeinsamen_nachfolger_v0_1/Driftregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_quellenauslese_am_gemeinsamen_nachfolger_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Quellenauslese_am_gemeinsamen_Nachfolger_Pruefpaket.zip)

**CST-DUST N22 · Bounds on the stationary measurement window.** Joint preparation of the boundary clocks closes the last case at half-width 27/1024. At 55/2048, all 1,342 common-successor cases on the three reference orders exclude a stationary pair in the window around ½. A certified stationary state gives an upper bound of 0.02687714 for the infimum of the required half-width. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Randpraeparation_und_Fensterschranke.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n22_randpraeparation_und_fensterschranke_v0_1/Fallregister_55_2048.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_randpraeparation_und_fensterschranke_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Randpraeparation_und_Fensterschranke_Pruefpaket.zip)

**CST-DUST N22 · A common successor for the two measurement events.** Across three fixed N21 reference orders, none of the 671 common-successor attachments admits a stationary measurement pair in [31/64, 33/64] with either zero or positive successor weight. A certified solution places clock 20 inside the window and clock 19 just above it. The initial study left one of the 1,342 cases open at half-width 27/1024. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Gemeinsamer_Nachfolger_und_Messfenster.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n22_gemeinsamer_nachfolger_und_messfenster_v0_1/Fallregister.tsv) · [Window comparison](research/rax_cqg/dust_collapse/n22_gemeinsamer_nachfolger_und_messfenster_v0_1/Fenstervergleich.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_gemeinsamer_nachfolger_und_messfenster_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Gemeinsamer_Nachfolger_und_Messfenster_Pruefpaket.zip)

**CST-DUST N22 · Independent attachments of event 21.** For three N21 reference orders with known stationary solutions on their serial extensions, all 482 additional attachments of event 21 were tested with both zero and positive weight. None of the 964 new cases admits a stationary solution with both measurement clocks in [31/64, 33/64]. The physical areal radius remains open and all 60 physical P3 checkpoints are unrun. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Eigenstaendige_Anbindung.pdf) · [Case register (TSV)](research/rax_cqg/dust_collapse/n22_eigenstaendige_anbindung_v0_1/Fallregister.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_eigenstaendige_anbindung_v0_1/README.md) · [Test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Eigenstaendige_Anbindung_Pruefpaket.zip)

**CST-DUST N22 serial measurement family · 27 November 2026.** For the fixed N19 base and the two prescribed serial attachments, no stationary solution has both measurement clocks in [31/64, 33/64] in any of the 1,624,568 attachment and weight cases. The follower study closed 40 cases and the final comparison closed the remaining 21 predecessor cases. For attachment 216141, a certified stationary solution places only the predecessor clock inside the window. The physical areal radius is open and all 60 physical P3 checkpoints are unrun. [Final report (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Abschluss_der_seriellen_Messfamilie.pdf) · [Predecessor comparison](research/rax_cqg/dust_collapse/n22_abschluss_der_seriellen_messfamilie_v0_1/Vorgaengervergleich.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_abschluss_der_seriellen_messfamilie_v0_1/README.md) · [Final test package (ZIP)](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Abschluss_der_seriellen_Messfamilie_Pruefpaket.zip) · [Follower study](research/rax_cqg/dust_collapse/n22_ausschluss_der_nachfolger_v0_1/README.md)

**CST-DUST N22 target-window update · 26 November 2026.** Twelve further cases are excluded, including both orders with certified stationary solutions outside the window. At this stage the register contained 61 open cases out of 1,624,568. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Stationaere_Zweige_im_Messfenster.pdf) · [61 open cases](research/rax_cqg/dust_collapse/n22_stationaere_zweige_im_messfenster_v0_1/Offene_Faelle.tsv) · [Offline test package](research/rax_cqg/dust_collapse/packages/CST_DUST_N22_Stationaere_Zweige_im_Messfenster_Pruefpaket.zip)

**CST-DUST N22 dust-boundary measurement · 26 November 2026.** Adding a third event gives certified stationary solutions outside the target window. Across the two serial attachments and two weight sectors, the initial survey left 73 of 1,624,568 cases open in the window. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N22_Ein_drittes_Ereignis_fuer_die_Staubrandmessung.pdf) · [73 open cases](research/rax_cqg/dust_collapse/n22_ein_drittes_ereignis_fuer_die_staubrandmessung_v0_1/Offene_Faelle.tsv) · [Offline reproduction](research/rax_cqg/dust_collapse/n22_ein_drittes_ereignis_fuer_die_staubrandmessung_v0_1/README.md)

**CST-DUST N21 measurement pair · 26 November 2026.** Across all 406,142 labelled ways to attach two incomparable events with common material anchors to the fixed N19 order, none admits a stationary measurement pair in the target window under the tested boundary conditions and device couplings. The calculation checks the field equations on the 42,716 orders that pass the initial filters. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N21_Vollstaendige_Pruefung_des_Messpaars.pdf) · [Full register and reproduction](research/rax_cqg/dust_collapse/n21_vollstaendige_pruefung_des_messpaars_v0_1/README.md) · [Preceding anchor study](research/rax_cqg/dust_collapse/versetzte_anker_n20_und_n21_v0_1/README.md)

**CST-DUST N21 stationarity test · 26 November 2026.** With the published N19 boundary data and device couplings, none of the four 21-event refinements admits a stationary solution with both anchors in the target window. The proof allows all free interior fields to vary. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N21_Gemeinsame_Stationaritaet_im_Zielfenster.pdf) · [Equations and offline reproduction](research/rax_cqg/dust_collapse/n21_gemeinsame_stationaritaet_im_zielfenster_v0_1/README.md)

**CST-DUST shell area over a time window · 26 November 2026.** Time-averaged shell measurements bound the radius to within 2.04% in two classical controls. The N19 target window contains only the sender and receiver. With the existing fields, both tested ways to insert a positive event between them fail its dust equation. [Research note (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Zeitblock_Schalenflaeche_und_N19_Verfeinerung.pdf) · [Study and reproduction](research/rax_cqg/dust_collapse/zeitblock_schalenflaeche_und_n19_verfeinerung_v0_1/README.md)

**CST-DUST flagship paper and two-mass pilot · 26 November 2026.** For the N15 pair the sharp relative error bound is 7/92. Both classical controls meet their 5% radius targets. The N19 order excludes a direct triangulated surface at the target model time under the tested assumptions. All 60 physical P3 checkpoints remain unrun. [Paper (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_Leitartikel_Arealradius_v0_1.pdf) · [Reproduce the pilot](research/rax_cqg/dust_collapse/leitartikel_arealradius_und_zwei_massen_pilot_v0_1/README.md) · [Original exposé](research/rax_cqg/dust_collapse/reports/CST_DUST_Flagship_Expose_und_Forschungsprioritaet.pdf)

**N19 fifth-tick readout and clock calibration · 26 November 2026.** A fourth source-off reading reduces the fifth-tick reference uncertainty from twelve to six steps in the tested model. Two independently calibrated precursor clocks protect accepted source decisions across the studied continuous drift interval. A stale clock reading can produce a false pulse. All 60 physical P3 checkpoints are unrun. [Fifth-tick test](research/rax_cqg/dust_collapse/README.md#fünfter-takt-und-verdeckter-pulstest-auf-n19) · [Clock calibration and offline packages](research/rax_cqg/dust_collapse/README.md#driftfenster-und-voruhreneichung-auf-n19)

**N19 receiver clock calibration · 26 November 2026.** Three earlier source-off runs predict the receiver’s baseline when the drift is independently bounded. With a reference uncertainty of up to 11 readout steps, the model distinguishes silence and both pulse directions in all 192 tested families through normalized momentum 112. [Study and offline package](research/rax_cqg/dust_collapse/README.md#kausale-nulluhr-und-kontrollläufe-auf-n19)

**N19 source ambiguity at memory site 7 · 26 November 2026.** A negative pulse and a silent source can leave the same seven readings at site 7. With an independently calibrated reference clock, one bit sent from site 18 resolves the ambiguity in all 144 tested classical model families over the stated momentum range. [Study and offline package](research/rax_cqg/dust_collapse/README.md#speicherkollision-und-empfangsbit-auf-n19)

**N19 source readout with a stored initial position · 26 November 2026.** Subtracting the initial pointer reading removes all eight position-induced false pulses from the previous model test. For the full 729-state test distribution, rare initial momenta still produce errors in the device with lower inertia. The study also tests an eight-reading calibration against quadratic drift. [Study and offline package](research/rax_cqg/dust_collapse/README.md#nullreferenz-drift-und-impulstest-auf-n19)

**N19 memory calibration and false pulses · 26 November 2026.** Two classical preparations with identical covariances can give different source readings. In the reference background, a rare initial displacement causes both readers to report a pulse with the source switched off. The study provides an independent impulse calibration and a test of preparation reliability. The available calibration records are synthetic. [Study and offline package](research/rax_cqg/dust_collapse/README.md#impulseichung-und-verteilungsprüfung-auf-n19)

**CST-DUST memory preparation on N19 · 26 November 2026.** One classical distribution of initial pointer positions and momenta works across the twelve tested backgrounds, two detector inertias and two transport rules. With the specified Gaussian preparation and a readout step of 2 × 10⁻¹² model units, the joint probability of identifying the source at events 18 and 7 is at least 99.999995% in each family. Physical momentum calibration remains open. [Study and offline package](research/rax_cqg/dust_collapse/README.md#gemeinsame-speicherpräparation-auf-n19)

**CST-DUST source readout and storage on N19 · 26 November 2026.** Three stationary solutions with different source pulses have identical positive dust clocks and weights throughout the receiver’s causal past and at the receiver. With two added detector channels and the tested load and readout bounds, all three pulses can be identified at event 18 and read again at event 7 in twelve model backgrounds. All 60 physical P3 checkpoints remain unrun. [Studies and offline packages](research/rax_cqg/dust_collapse/README.md#quellenauslese-und-materieller-speicher-auf-n19)

**CST-DUST sender-current calibration on N19 · 26 November 2026.** Two stationary states with the same sender past and the same initial momenta G₀ and G₁ give current changes that differ by nearly a factor of three. For opposite density pulses of magnitude 10⁻⁶ applied to the same unforced state, the response magnitudes agree to within 0.095% throughout the tested time windows. All 60 physical P3 checkpoints remain unrun. [Three studies and offline packages](research/rax_cqg/dust_collapse/README.md#sendeschnitt-stromvorhersage-und-amplitudeneichung-auf-n19)

**CST-DUST early clock momentum on N19 · 26 November 2026.** Two stationary dust states agree throughout the sender’s causal past but have different earliest clock momenta. An added two-register device can prepare and record this momentum before emission. In both driven tests the register readings agree with the zero-source case while the earlier dust clocks change. All 60 physical P3 checkpoints remain unrun. [Studies and offline packages](research/rax_cqg/dust_collapse/README.md#früher-uhrimpuls-und-impulsspeicher-auf-n19)

**CST-DUST detector and initial data on N19 · 26 November 2026.** On the tested dust branch, fixing the four early clock momenta excludes a causal change in the passive receiver’s clock or density, even when the future boundary data can vary. Fixing only their sum admits counterexamples. A separate detector model stores a directed pulse after adding canonical memories and a kinetic step. All 60 physical P3 checkpoints remain unrun. [Studies, data and offline packages](research/rax_cqg/dust_collapse/README.md#staubantwort-und-detektor-auf-n19)

**CST-DUST pulse test on the fixed N19 order · 26 November 2026.** A unit scalar source gives a receiver response of 1/5 in the stationary massless action model. Exchanging source and receiver gives the same response at the earlier event. The retarded scalar test equation gives −1 forward and zero in reverse. On this fixed order the receiver’s dust clock and density have zero change. [Derivation, exact checks and offline package](research/rax_cqg/dust_collapse/README.md#sendepuls-auf-der-n19-ordnung)

**CST-DUST send and receive markers on one N19 order · 26 November 2026.** After fitting two future boundary weights to the target times, a forward solve with fixed, rounded weights places a positive material event in each window. The events are joined by a causal link. All 60 physical P3 checkpoints remain unrun. [Derivation, data and offline packages](research/rax_cqg/dust_collapse/README.md#sende--und-empfangsmarke-auf-einer-n19-ordnung)

**CST-DUST material markers in the echo window · 26 November 2026.** On the tested N15 branch, none of the 158,018 causal pasts with two new positive ancestors reaches the echo window. A separate mixed N17 order admits a stationary material marker at dust time 11/23. All 193 attachments in the tested mixed family miss the target window around 1/2. The 60 physical P3 checkpoints remain unrun. [Studies, data and offline packages](research/rax_cqg/dust_collapse/README.md#materialmarker-im-echo-zeitfenster)

**CST-DUST radius from echo timing · 26 November 2026.** Across three classical LTB dust controls, 501 timing windows per mass bound the material support radius at the chosen dust proper time to within 1.969% under the specified clock errors and initial length calibration. All 60 physical CST checkpoints remain unrun. [Study, data and reproducible packages](research/rax_cqg/dust_collapse/README.md#arealradius-aus-mehreren-echo-zeitfenstern)

**CST-DUST material markers from light echoes · 25 November 2026.** In the three classical Einstein-dust controls, 21 pairwise echoes from seven comoving probes identify one material pair and its signal direction with a calibrated initial length. On the tested positive N15 branch, none of the 1,656 possible causal pasts with one earlier new positive ancestor yields a clock root in the marker window. All 60 physical P3 checkpoints remain unrun. [Study, data and offline package](research/rax_cqg/dust_collapse/README.md#materialmarker-aus-lichtechos)

**CST-DUST nonradial causal query · 25 November 2026.** The equal-prefactor phase sums of the exterior-clock gradient exclude zero on both tested finite families. With the specified clock and angle errors, a nonradial signal has an unambiguous causal classification in 89 of 120 blinded control geometries. The published N15 clock intervals miss both marker windows. All 60 physical P3 checkpoints remain unrun. [Studies, data and offline packages](research/rax_cqg/dust_collapse/README.md#nicht-radiale-kausalabfrage)

**CST-DUST shell volume and lateral dust flux · 25 November 2026.** For the tested positive N15 branch, none of the 182 two-sided vacuum insertions admits a stationary exterior clock in the three clock windows. At the middle cut, adding one earlier positive event also yields no solution among 11,943 tested N17 orders. In the classical Einstein-dust control, shell measurements recover all 15 reference radii and independent tracers resolve the flux at the moving dust surface. All 60 physical P3 checkpoints remain unrun. [Study, report and offline package](research/rax_cqg/dust_collapse/README.md#schalenvolumen-und-seitenfluss)

**CST-DUST moving dust boundary and lateral current · 25 November 2026.** In a fixed one-dimensional spatial lattice, all 701 retreat schedules with the specified pause violate the free clock equation at a sharp boundary to vacuum. A density threshold on the smooth positive solution moves inward by 396 stations over 7,680 ticks. Its small net flux includes contributions of opposite signs. All 60 physical P3 checkpoints remain unrun. [Both studies, reports and offline packages](research/rax_cqg/dust_collapse/README.md#bewegte-staubkante-und-seitenfluss)

**CST-DUST current and vacuum in the stationary N15 catalogue · 25 November 2026.** At boundary offset 1/6 and uniform future density 1/64, none of the 1,048 types admits a stationary interior event with zero density and vanishing current on every incident edge under the stated clock conditions. The test covers 134,144 occupancy patterns. Spatially averaged vacuum and physical P3 eligibility remain open. [Study, report and verification package](research/rax_cqg/dust_collapse/README.md#strom-und-vakuum-im-stationären-n15-katalog)

**CST-DUST matter and vacuum pilot · 25 November 2026.** Two stationary occupancy patterns on N15 contain empty events where signed edge currents cancel. A separate Einstein-dust control tracks the material surface at all five clock readings for three masses and tests mass calibration on two held-out masses. All 60 physical CST-P3 checkpoints remain unrun. [Study and reproducible evidence](research/rax_cqg/dust_collapse/n15_materie_vakuum_und_masseneichung_v0_1/README.md)

**N15 dust current and surface radius · 25 November 2026.** Four studies connect the coherent charge on 15 cuts to positive transport and the geometric measurement of the dust surface. Two control geometries fit the same N15 record and yield radii 8.5 and 9.9 at the middle clock time. Local shell counts recover all six synthetic control radii within ±5%. Physical P3 remains on hold with all 60 checkpoints unrun. [Studies, reports and offline verification packages](research/rax_cqg/dust_collapse/README.md#n15-staubstrom-und-stauboberfläche)

**Stationary dust current on N15 · 25 November 2026.** Across all 1,048 catalogued types, the original boundary preparation excludes a stationary solution with strictly increasing causal clocks and seven positive interior densities in either clock window. With the future density reduced from 1/8 to 1/64, type 1767356 admits a positive total charge conserved across all 15 cuts. At one eighth of the reference clock and density widths, each history in the tested packet deviates from its inlet charge by at most 1.728%. Physical rest-mass calibration and surface geometry remain open. [Study](research/rax_cqg/dust_collapse/n15_stationaerer_staubstrom_v0_1/README.md) · [Report](research/rax_cqg/dust_collapse/n15_stationaerer_staubstrom_v0_1/Kurzbericht.pdf) · [Offline verification](research/rax_cqg/dust_collapse/packages/CST_DUST_P3_Stationaerer_Staubstrom_N15_Pruefpaket.zip)

**Clock coherence at the N15 end boundary · 25 November 2026.** For the two collective clock branches from PR #373, two frequencies computed from the final densities at events 8 and 9 recover the complex input coherence in the calibrated model, given a known density class and equal branch populations. The difference in the same-side probability between equal-phase input and a mixture is about 6.44 × 10⁻¹⁶ in the published window. [Study and calculations](research/rax_cqg/dust_collapse/n15_kohaerenz_am_endrand_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_kohaerenz_am_endrand_v0_1/Kurzbericht.pdf)

**Clock coherence and the N15 dust density signal · 25 November 2026.** With clock 4 coherent across its full reference window and the density profile fixed, the higher density class gives 5.67 to 6.50 parts per billion more final intensity. For the two separate windows of PR #372, the contrast changes sign as the input loses coherence. [Study and calculations](research/rax_cqg/dust_collapse/n15_kohaerenz_dichtespur_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_kohaerenz_dichtespur_v0_1/Kurzbericht.pdf)

**From clock 4 to event 12 · 25 November 2026.** In the tested N15 model, a coherent, equal-phase input across two clock windows produces a relative end-intensity increase of 1.3296 to 1.3890 parts per billion for the higher density class under the fixed-profile preparation. The original clock-dependent preparation gives exactly equal intensities. [Study and calculations](research/rax_cqg/dust_collapse/n15_uhr4_ereignis12_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_uhr4_ereignis12_v0_1/Kurzbericht.pdf)

**Clock 4 at the cut and dust density at event 12 · 25 November 2026.** For the packet pair studied in PR #370, using the same shifted clock in the action and the density preparation leaves the two output states equal up to a global phase. A control preparation fixes the clock reference in the density window. A reversible interval exchange then gives the fixed detector about 50.0000718% accuracy at equal priors in the broad model window. Ordinary gluing preserves the clock value. [Study and calculations](research/rax_cqg/dust_collapse/n15_uhr4_register_dichtefenster_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_uhr4_register_dichtefenster_v0_1/Kurzbericht.pdf)

**Event-12 density at the intermediate cut · 25 November 2026.** On the second N15 packet pair from PR #369, three settings of clock 4 after event 11 separate the two ensemble responses at the density threshold 1/8. A separate 15-setting readout recovers the total inner density on opposite sides of its preset threshold. With equal priors, the single binary detector reaches about 50.000280% accuracy. Both readouts assume the pulse preserves the prepared density window. [Study and calculations](research/rax_cqg/dust_collapse/n15_dichte12_schnittauslese_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_dichte12_schnittauslese_v0_1/Kurzbericht.pdf)

**Event-12 dust density under inlet clock variations · 25 November 2026.** For the N15 packet pair from PR #368, two coherently controlled settings of the four inlet clocks give a fixed detector about 50.000014% accuracy at equal priors. A second pair gives identical output probabilities for all such inlet variations. An independent value of its total inner density with absolute error at most 0.0001883 would separate the two classes. [Study and calculations](research/rax_cqg/dust_collapse/n15_dichte12_eingangsuhren_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_dichte12_eingangsuhren_v0_1/Kurzbericht.pdf)

**Event-12 dust density at the open future boundary · 25 November 2026.** On N15 order 2097151, seven open future coordinates distinguish the absolute density threshold with 50.00000222% optimal accuracy for the tested preparation, flat auxiliary inner product and equal priors. Two admissible packets on opposite sides of the threshold give identical boundary states for every future assignment. All 60 physical P3 checkpoints remain `NOT_RUN`. [Study and reproducible calculations](research/rax_cqg/dust_collapse/n15_dichte12_offener_zukunftsrand_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_dichte12_offener_zukunftsrand_v0_1/Kurzbericht.pdf)

**N15 dust density at event 12 · 25 November 2026.** With equal priors, the open clock data after event 13 distinguish an absolute density threshold with 99.925% optimal accuracy in the tested auxiliary inner product. The same preparation with the dust action phase set to one gives the same rounded accuracy. At the fixed future boundary both density classes give the same normalized state (50% accuracy). All 60 physical P3 checkpoints remain `NOT_RUN`. [Density readout and reproducible calculations](research/rax_cqg/dust_collapse/n15_ereignis12_dichte_und_rand_v0_1/README.md) · [Quantum measure and causal diamonds](research/rax_cqg/dust_collapse/n15_quantenmass_diamanten_roadmap_v0_1/README.md)

**Cosmology and local dust collapse · 24 November 2026.** With DESI DR2 and Pantheon+, the weighted replication gives an Everpresent Λ / flat ΛCDM evidence ratio of 0.06185 ± 0.00134 for the original prior and 0.12484 ± 0.00261 when both models use a uniform present-day matter fraction on [0.01, 0.99]. A separate test shows that the same classical dust collapse and present Hubble rate admit different exterior expansion histories. The N15 catalogue covers 1,048 eligible orders. The 60 physical P3 checkpoints remain open. [Replication and prior sensitivity](research/rax_cqg/dust_collapse/everpresent_lambda_priorrobustheit_v0_1/README.md) · [N15 catalogue and cosmological matching](research/rax_cqg/dust_collapse/n15_kosmologische_expansion_v0_1/README.md)

**Everpresent Λ with DESI DR2 and Pantheon+ · 24 November 2026.** The first project run tests 131,072 expansion histories drawn from published Model 2. For the stated priors and fixed hyperparameters, the joint evidence ratio relative to flat ΛCDM is 0.0845 ± 0.0129 (Monte Carlo standard error). A derivation of a cosmological expansion law from the N15 dust-collapse model remains open. [Method and predictions](research/rax_cqg/dust_collapse/everpresent_lambda_dr2_pantheon_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/everpresent_lambda_dr2_pantheon_v0_1/Kurzbericht.pdf)

**N15 dust collapse · 24 November 2026.** In the tested clock-11 readout, a later pulse contributes a common phase at fixed density at event 12. The phase cancels exactly in the probability if that density is resolved. The original coherent density integral retains a small pulse dependence. The physical readout and independent mass calibration remain open. [Early clock-11 study](research/rax_cqg/dust_collapse/n15_uhr5_gemeinsamer_zeigerausgang_v0_1/README.md) · [Density test through event 13](research/rax_cqg/dust_collapse/n15_uhr5_randpaarung_hinter_13_v0_1/README.md)

**Dust collapse and observational data · 23 November 2026.** For the two prepared N15 clock packets, the early density change shifts their relative phase by exactly 1/311296 rad at the packet centres. The physical early readout and positive-mass calibration remain open (60 P3 checkpoints marked `NOT_RUN`). A separate flat ΛCDM reference fit reproduces DESI DR2 and includes the uncalibrated Pantheon+ supernova sample. [Derivation and reproducible fits](research/rax_cqg/dust_collapse/n15_uhr5_vierphasentest_v0_1/README.md) · [Two-page report](research/rax_cqg/dust_collapse/n15_uhr5_vierphasentest_v0_1/Kurzbericht.pdf)

**Dust collapse (Staubball) · 23 November 2026.** Six finite N15 studies trace an early density-sensitive clock phase through readout and transport. At e = 1/4, 97.48% of the auxiliary norm remains inside the clock window after the proposed momentum measurement. The physical readout coupling, inner product and positive-mass calibration remain open. All 60 physical P3 checkpoints are `NOT_RUN`. [Six studies with reports and offline packages](research/rax_cqg/dust_collapse/README.md#früher-dichtezeiger-und-transport-der-staubuhr-5--23-november-2026) · [Clock-window transport and reproduction](research/rax_cqg/dust_collapse/n15_uhr5_fenstertransport_v0_1/README.md)

**Dust collapse (Staubball) · 22 November 2026.** [Measuring the N15 dust-density response to a clock pulse](research/rax_cqg/dust_collapse/n15_dichteantwort_am_uhrpuls_v0_1/README.md) · [Transporting the N15 clock shifts across four cuts](research/rax_cqg/dust_collapse/n15_schnitttransport_randpaarung_v0_1/README.md) · [Coherent clock shifts and mass readout at one N15 cut](research/rax_cqg/dust_collapse/n15_kohaerente_schnittantwort_v0_1/README.md) · [Boundary control and the stationary N15 dust clock](research/rax_cqg/dust_collapse/n15_randsteuerung_stationaere_staubuhr_v0_1/README.md) · [How the output clock window affects the N15 mass readout](research/rax_cqg/dust_collapse/n15_uhrzugriff_ausgangsfenster_v0_1/README.md) · [Mass transfer and the vacuum limit of the N15 two-clock readout](research/rax_cqg/dust_collapse/n15_massentransfer_vakuum_v0_1/README.md) · [Two-clock mass readout from the integrated N15 boundary kernel](research/rax_cqg/dust_collapse/n15_zwei_zeiten_randkern_v0_1/README.md) · [Reading the mass of the N15 seven-event chain with two additional clocks](research/rax_cqg/dust_collapse/n15_traeger_uhrzugriff_v0_1/README.md) · [How inner history weights affect the mass readout on N15 order 6840](research/rax_cqg/dust_collapse/n15_randgewichte_6840_v0_1/README.md) · [When the marked-mass readout is accurate within two percent across 61 N15 orders](research/rax_cqg/dust_collapse/n15_massenauslese_61_typen_v0_1/README.md) · [Reading the marked dust mass from a boundary response](research/rax_cqg/dust_collapse/n15_massenquelle_v0_1/README.md) · [Coherent and time-mixed clocks on a second N17 order](research/rax_cqg/dust_collapse/n17_koharenztransfer_v0_1/README.md) · [Current-sign readout at a common N17 future event](research/rax_cqg/dust_collapse/n17_stromvorzeichen_v0_1/README.md) · [Current-sign readout at a new N16 event](research/rax_cqg/dust_collapse/n16_quellenfreier_anschluss_v0_1/README.md) · [Current sign after scalar boundary reduction (paper, PDF)](research/rax_cqg/dust_collapse/n16_quellenfreier_anschluss_v0_1/manuskript/Teilartikel.pdf) · [Transferring the N15 current-sign detector across a glued boundary](research/rax_cqg/dust_collapse/n15_dichte_weiterverklebung_v0_1/README.md) · [Current-sign information at the open N15 future boundary](research/rax_cqg/dust_collapse/n15_zukunftsdichte_interferenz_v0_1/README.md) · [Recovering the N15 hidden clocks and initial current from boundary responses](research/rax_cqg/dust_collapse/n15_uhrrekonstruktion_v0_1/README.md) · [Reading the N15 inner dust-density sum at the entrance](research/rax_cqg/dust_collapse/n15_dichtesumme_randquelle_v0_1/README.md) · [Reconstructing the N15 initial current from cut responses](research/rax_cqg/dust_collapse/n15_schnittimpulse_v0_1/README.md) · [N15 dust-current transport and clock Ward identity](research/rax_cqg/dust_collapse/n15_stromtransport_ward_v0_1/README.md) · [N15 current-sign readout across an intermediate cut](research/rax_cqg/dust_collapse/n15_quellzeiger_zwischenrand_v0_1/README.md) · [Revised N15 article (PDF)](research/rax_cqg/dust_collapse/reports/CST_DUST_N15_Erster_Randtest.pdf) · [All 35 birth orders](research/rax_cqg/dust_collapse/n15_birth_covariance_v0_1/README.md) · [Sector norms and tagged-mass transfer](research/rax_cqg/dust_collapse/n15_sector_norm_rest_mass_v0_1/README.md) · [N15 dust-current sign at the future boundary](research/rax_cqg/dust_collapse/n15_future_boundary_v0_1/README.md) · [N15 charge intervals and sign overlap](research/rax_cqg/dust_collapse/n15_charge_interval_record_v0_1/README.md) · [Joint N15 charge distribution (H3 reference)](research/rax_cqg/dust_collapse/joint_charge_distribution_v0_1/README.md) · [Synchronized dust paths and two-mass charge test (P3 on HOLD)](research/rax_cqg/dust_collapse/synchronized_distributed_dust_v0_1/README.md) · [Cut mass, action charge and vacuum controls (P3 on HOLD)](research/rax_cqg/dust_collapse/cut_mass_charge_vacuum_v0_1/README.md) · [Boundary preparation for dust mass sectors (P3 on HOLD)](research/rax_cqg/dust_collapse/boundary_mass_sector_v0_1/README.md) · [Dust mass current and comoving surface (P3 on HOLD)](research/rax_cqg/dust_collapse/material_current_surface_v0_1/README.md) · [Early areal radius at two masses (P3 on HOLD)](research/rax_cqg/dust_collapse/early_areal_radius_two_masses_v0_1/README.md) · [Prefix 270 dust-clock transfer test (PASS)](research/rax_cqg/dust_collapse/prefix_270_clock_phase_run_001/README.md) · [Which history weights extend to N15?](research/rax_cqg/dust_collapse/prefix_1564_four_mark_extension_v0_1/README.md) · [Two-event reduction](research/rax_cqg/dust_collapse/prefix_1564_two_event_v0_1/README.md) · [Preregistered transfer test at prefix 270](research/rax_cqg/dust_collapse/prefix_270_clock_phase_prediction_v1_0/Protokoll.md) · [Prefix 1564 target run](research/rax_cqg/dust_collapse/prefix_1564_clock_phase_run_001/README.md) · [Staubball research index](research/rax_cqg/dust_collapse/README.md)

**CST-DUST alpha-dependent norm tail v0.1 · 7 November 2026.** A combinatorial proof uses alpha and the 4824 exact six-element orders to sharpen the infinite norm remainder. The upper bound on total unknown phase-sector weight falls by a further 81.85–94.91% for alpha=2 and 0.37–1.47% for alpha=1, with all existing amplitudes unchanged and no new field integrals. All 36 count-channel and coherent intervals remain within their predecessors; five result files reproduce byte-for-byte. The n=5 sector now accounts for 96.35–99.95% of the upper residual mass. Enumeration through n=7 is validation only; normalization remains through n=6 and field integration through n=4. The physical measure, coherent history access and boundary remain open; all eight physical gates remain **HOLD**. [Proof, scope and replay](research/rax_cqg/dust_collapse/alpha_normtail_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Alpha_Abhaengige_Normrestschranke_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Alpha_Abhaengige_Normrestschranke_v0_1_Pruefpaket.zip)

**CST-DUST continuous four-element matter sector v0.1 · 7 November 2026.** All 40 natural four-element orders are integrated in the inherited reference measure after a frozen cost gate. A checked integer interval kernel preserves separate quadrature and arithmetic bounds; 240 amplitudes and 36 parameter cases pass. The upper bound on unintegrated phase-sector weight falls by a further 93.59–99.05%; field phases from n=5 remain unevaluated. Six result files reproduce byte-for-byte in isolation. The remaining norm tail is particularly conservative for alpha=2, making an alpha-dependent analytic refinement the next quantitative candidate. Physical measure, coherent history access and boundary selection remain open; all eight physical gates remain **HOLD**. [Derivation, scope and replay](research/rax_cqg/dust_collapse/four_element_matter_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Vier_Elemente_Kontinuierliche_Materiephase_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Vier_Elemente_Kontinuierliche_Materiephase_v0_1_Pruefpaket.zip)

**CST-DUST continuous three-element matter sector v0.1 · 7 November 2026.** Continuous clocks and density marks are integrated for all seven natural three-element orders in the inherited reference measure. Positive Gauss-Legendre quadrature uses exact derivative bounds and outward interval arithmetic; the largest per-geometry quadrature bound is below 6.50e-12. The scan contains 42 geometry amplitudes, 36 parameter cases, 3780 action/increment controls, 56 exact low-moment comparisons, three bridges to earlier moment results and six byte-identical replay files. Integrating n=3 reduces the upper bound on unintegrated phase-sector weight by 91.36–99.44%; all 36 count-channel intervals are contained in their predecessors. Field phases from n=4 remain unevaluated and separately bounded. A normalization-preserving omitted-Jacobian error is rejected by its matter moment. Physical measure, coherent full-history access and boundary selection remain open; all eight physical gates remain **HOLD**. [Derivation, scope and replay](research/rax_cqg/dust_collapse/three_element_matter_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Drei_Elemente_Kontinuierliche_Materiephase_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Drei_Elemente_Kontinuierliche_Materiephase_v0_1_Pruefpaket.zip)

**CST-DUST operational readout and continuous matter phase v0.1 · 7 November 2026.** An explicit unitary auxiliary-pointer construction realizes the count-plus-coherent-filter instrument; a count meter alone remains phase-blind. Continuous clock and density integration through n=2 uses exact rational moments and a certified amplitude remainder below 1.65e-14 in the declared cases. Higher-number field phases remain unevaluated and are bounded separately by their norm mass. The scan covers 36 cases, 390 action-polynomial controls, 16 independent low-order moment checks and six byte-identical replay files. Ignoring the readout preserves element number but need not preserve the geometry state within a sector. Physical detector and cosmological boundary selection remain open; all eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/operational_matter_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Messmodell_Kontinuierliche_Materiephase_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Messmodell_Kontinuierliche_Materiephase_v0_1_Pruefpaket.zip)

**CST-DUST coherent boundary readout and decoherence v0.1 · 7 November 2026.** Two fixed bounded reference readouts are compatible with the common-horizon history transport. A rank-one terminal effect with a pure initial state cannot support multiple positive exactly medium-decoherent history atoms. Number-resolving coherent channels retain interference within each number and yield normalized terminal number outcomes; earlier event partitions need not decohere. Exact continuous gravity-phase controls have certified number tails. Separate atomic controls test both action phases; the continuous nonzero matter-phase integral remains unevaluated. 921 terminal records, 6,240 pullback equalities, 72 fixed-past functional comparisons and six byte-identical replay files are documented. The physical boundary is not selected; all eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/boundary_readout_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Kohaerente_Randauslese_Dekohaerenz_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Kohaerente_Randauslese_Dekohaerenz_v0_1_Pruefpaket.zip)

**CST-DUST fixed clock intervals and variable element number v0.1 · 7 November 2026.** Full-past histories compose exactly between fixed matter-clock values. The unweighted orthogonal history-L2 norm diverges without a number cap. Explicit additional count weights control the sum; a common terminal clock yields a norm-preserving, cut-compatible reference transport. Two admissible weights give different predictions, and sharp history probabilities remain blind to the real action phase. This does not select physical quantum dynamics. Six exact result files replay byte-for-byte; all eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/clock_intervals_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Uhrintervalle_Variable_Elementzahl_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Uhrintervalle_Variable_Elementzahl_v0_1_Pruefpaket.zip)

**CST-DUST relational clock and candidate test v0.1 · 7 November 2026.** Causally monotone matter clocks define relational ideal cuts. Chronological relabelling gives an exact coefficient of one after natural-label multiplicity cancellation; selecting the monotone sector itself changes relative amplitudes. The concrete closed fixed-one-birth evolution fails on the full declared stage spaces: no bounded positive child product and coercive parent product make it isometric. This is a scoped candidate exclusion, not a general CST no-go or a physical singularity. 88,324 marked representations are checked and six result files replay byte-for-byte. All eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/relational_clock_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Relationale_Uhr_Kandidatenpruefung_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Relationale_Uhr_Kandidatenpruefung_v0_1_Pruefpaket.zip)

**CST-DUST marked states, events and terminal readout v0.1 · 7 November 2026.** The coherent quotient is extended to all continuous clock and matter fields at each fixed finite regulator. Positive coercive products and transported preparation projectors are constructed, but the physical state space, product and event selection remain open. An exact binary-reference counterexample gives a naive current-event weight of −1/149; the phase-free original terminal sum has unequal cut-pullback factors 8/3 and 11/6. These are scoped compatibility failures, not physical probabilities or a general CST no-go. 707 marked states are checked and six result files replay byte-for-byte. All eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/marked_events_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Markierte_Zustaende_Ereignisse_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Markierte_Zustaende_Ereignisse_v0_1_Pruefpaket.zip)

**CST-DUST norm paths and coherent quotient v0.1 · 7 November 2026.** Positive geometry-diagonal, field-independent auxiliary norm paths are classified and constructed without changing the inherited continuation amplitudes. The unchanged coherent endpoint sum has no uniform operator-norm bound on the full spaces of this normalized diagonal class. In the unmarked coherent quotient, a shared child obstructs diagonal isometry already from two to three elements; non-diagonal positive products are constructible but not physically selected. The full marked-field quotient and quantum-measure extension remain open. 15,696 rational comparisons and 17,118 horizon checks pass; five exact result files replay byte-for-byte. All eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/normpath_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Normpfad_Kohaerenter_Quotient_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Normpfad_Kohaerenter_Quotient_v0_1_Pruefpaket.zip)

**CST-DUST boundary memory and exact continuation v0.1 · 7 November 2026.** Full-past states retain every old field and reproduce the inherited finite amplitude with exact action increments and natural-label weights 1/e(P). A fixed top-layer collar is insufficient for all allowed future ideals. The field-retaining lift lies outside the previous bounded-kernel compactness assumptions, but local normalization changes the original relative amplitudes. Physical boundary products, label quotient and infinite continuation remain open. 2,442 rational action comparisons pass; five exact result files replay byte-for-byte. All eight physical gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/boundary_memory_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Randgedaechtnis_Fortsetzung_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Randgedaechtnis_Fortsetzung_v0_1_Pruefpaket.zip)

**CST-DUST positive histories and cut consistency v0.1 · 7 November 2026.** A strongly positive auxiliary decoherence functional, the shared bra/ket relative-clock measure and a reachable-subspace cut criterion are constructed. Bounded raw kernels at fixed finite regulators are compact on the declared continuous L² boundary spaces, preventing a single normalization from making them isometric on the full infinite-dimensional input space. Certified continuous-state examples and an interfering event partition delimit this result; it is not a general no-go for CST. Five exact result files replay byte-for-byte. All eight physical audit gates remain **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/histories_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Positive_Historien_Schnittkonsistenz_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Positive_Historien_Schnittkonsistenz_v0_1_Pruefpaket.zip)

**CST-DUST gauge structure and boundary consistency v0.1 · 7 November 2026.** Exact relabeling and common clock shifts are consistent when states, boundaries and regulators transform together. Relative clocks carry a correlated induced measure. Counterexamples reject naive box resetting, arbitrary local vacuum-clock shifts and independent resets of coupled regions without relative boundary data. The finite audit covers 3,670 marked cases, 85,034 relabelings and 49,992 ordered cuts; seven exact result files replay byte-for-byte. All eight physical gates remain **HOLD**; no gravitational anomaly or global bounce is established. [Proofs, provenance clarification and replay](research/rax_cqg/dust_collapse/gauge_boundary_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Eichstruktur_Randkonsistenz_v0_1.pdf) · [Original package](research/rax_cqg/dust_collapse/packages/CST_DUST_Eichstruktur_Randkonsistenz_v0_1_Pruefpaket.zip)


**CST-DUST state space and constraints v0.1 · 6 November 2026.** A positive auxiliary history space and exact relabeling constraints are defined and checked on 3,671 marked states. For the previous two-site kernel, no common positive inner product preserves norm up to a constant under the specified boundary identification. Naive ordinary-L² dust constraints have only the zero state in every nonempty dust sector; distributional alternatives remain open. A solvable relational reference is explicitly not CST-derived. The physical CST state space, dynamics, junction, exterior, regularity and global bounce remain **HOLD**. [Definitions, scope and replay](research/rax_cqg/dust_collapse/quantum_structure_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Zustandsraum_Constraints_v0_1.pdf)

**CST-DUST joint variation candidate v0.1 · 6 November 2026.** A regulated geometry–matter amplitude, its exact finite variations and a conditional auxiliary exterior response are defined. Checks on 4,473 orders agree. An analytic counterexample rejects the raw kernel as closed evolution with the declared finite kinematic inner products; this is a candidate-specific result, not a no-go for CST. Physical junction, common exterior, regularity and global bounce remain independently **HOLD**. [Definition, evidence and replay](research/rax_cqg/dust_collapse/variation_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Physikalische_Variation_v0_1.pdf)

**CST-DUST exact gluing v0.1 · 6 November 2026.** The finite BDG action is composed with both cross-boundary pairs and changes to internal interval layers. A conditional marked counting measure yields exact amplitude kernels; 130,116 partitions and an independent implementation agree. A concrete counterexample shows that cardinality and action alone do not determine the future kernel. This is a structural result: the physical CST-dust junction remains **HOLD_NOT_DERIVED**, the global bounce **HOLD_NOT_RUN**, and regularity and extension independently **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/gluing_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Verklebungsregel_v0_1.pdf)

**CST-DUST interior/exterior junction v0.1 · 6 November 2026.** The finite classical Einstein-dust reference is joined to its complete Schwarzschild exterior, including both fundamental forms, distributional conservation and regular horizon crossing. Thirty-four exact identities and isolated replay validate the scoped result. The classical future remains singular; a conditional bounce comparison needs nonvacuum effective stress and has no qualified global extension. Physical CST matching remains **HOLD_NOT_ELIGIBLE / NOT_RUN**, with regularity and causal extension independently **HOLD** in all 60 P5 records. [Results, scope and replay](research/rax_cqg/dust_collapse/boundary_completion_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Innen_Aussen_Anschluss_v0_1.pdf)

**CST-DUST expansion and trapping v0.1 · 6 November 2026.** Both future null expansions are checked on the finite classical dust-ball reference, with explicit interior, surface and vacuum domains. For M = 4, the first marginal round sphere occurs at T/Tend = 0.5689164944; the inner marginal branch is timelike and the outer branch is null. Certified numerical refinement and 216 null-ray area checks qualify the reference diagnostics. Physical CST trapping remains **HOLD_NOT_ELIGIBLE / NOT_RUN**, and regularity stays separately **HOLD** in all 72 P4 records. No global event horizon or singularity resolution is established. [Results, scope and replay](research/rax_cqg/dust_collapse/expansion_trapping_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Expansion_Trapping_v0_1.pdf)

**CST-DUST pre-singularity correspondence v0.1 · 6 November 2026.** A frozen tolerance and physical-matching protocol, 26 guard controls and 240 certified classical reference comparisons are documented. The finest numerical grid has a maximum relative error enclosure of 0.131%, below its 0.5% budget. The evaluated conservative volume-derivative bound does not qualify Hubble rate or acceleration with the inherited counting budget. Physical CST correspondence remains **HOLD_NOT_ELIGIBLE / NOT_RUN**, and regularity stays separately **HOLD** at all 60 P3 records. Numerical time-step refinement is not physical CST refinement. [Protocol, scope and replay](research/rax_cqg/dust_collapse/correspondence_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Korrespondenz_v0_1.pdf)

**CST-DUST current calibration v0.1 · 6 November 2026.** A conserved marked current, cut mass, boundary flux, spatial volume and averaged density are calibrated on the finite classical dust-ball reference. All 420 mass and 144 flux cases satisfy their analytic bounds; the third counting-density level qualifies the conditional ±5% interval-precision design. Time windows, the material/vacuum boundary, zero counts and overlapping measurements are explicit. Physical CST current dynamics and regularity remain separately **HOLD**; no new random or dynamical CST ensembles. [Definition, scope and replay](research/rax_cqg/dust_collapse/current_calibration_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Staubstrom_Kalibrierung_v0_1.pdf)

**CST-DUST Model Contract v0.1 · 6 November 2026.** A versioned protocol defines a finite dust ball with exterior, a pre-singularity correspondence test and separate decisions for bounce, moment regularity, matching and causal extension. Regularity is reassessed at every checkpoint. Fifteen classical reference cases and seventeen decision-logic controls pass; the full coupled CST candidate and singularity resolution remain **HOLD**. [Contract, scope and replay](research/rax_cqg/dust_collapse/model_contract_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_DUST_Model_Contract_v0_1.pdf)

**Singularity resolution checked separately · 6 November 2026.** A contracting Dirichlet state starts with a finite second inverse-volume moment but loses it at every later time, despite a positive mean-volume minimum. The assumed effective interior is regular at fixed scale; its curvature bound diverges in the stated zero-step limit. Its flat, comoving finite-ball boundary cannot be smoothly joined to constant-mass Schwarzschild under the usual Einstein junction conditions. Full CST singularity resolution remains **HOLD**. [Proofs, scope and replay](research/rax_cqg/dust_collapse/regularity_v0_2/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_Staubball_Regularitaet_Rand_Verfeinerung_v0_2.pdf)

**U(1) gauge field lab.** Rephase a four-event causal diamond and replay 256 blinded Maxwell estimates. Gauge invariance passed the finite control. Quantitative accuracy within ±25% was reached in 1/128 electric and 86/128 magnetic cases, below the target for both classes. [Open the lab (DE)](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/eichfeld/index.html) · [Results, report and reproducible package (DE/EN)](research/rax_cqg/eichfeld_u1_v0_1/README.md)

**Bounce forecast checked on new states · 5 November 2026.** Early moments predict the time and minimum of mean volume in ten new reduced-model states. All ten pass the fixed tolerances after 30 separate evolution runs; maximum errors are 0.615% in time and 1.324% in minimum volume. This is a numerical reference check, not an independently established CST bounce or singularity resolution. [Scope, controls and replay](research/rax_cqg/dust_collapse/independent_bounce_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_Staubball_Unabhaengige_Bounce_Vorhersage_v0_1.pdf)

**Classical dust motion and backreaction · 5 November 2026.** The stated reduced Einstein-dust reference reproduces classical collapse and its mass dependence; 90 quantum-kernel evaluations confirm the tested semiclassical limit before the singularity. The early values of the old positive history catalogue imply a classical singularity before its final readout. Emergence of classical motion and gravitational backreaction from the full 4D CST sum remains **HOLD**. [Derivation, numerical checks and limitations](research/rax_cqg/dust_collapse/classical_backreaction_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_Staubball_Klassik_Rueckwirkung_v0_1.pdf)

**History-weighting foundations · 5 November 2026.** Canonical quantization of the stated homogeneous dust reference gives `dq = dV/(2 sqrt(V))` for `q = sqrt(V)`. Exact quotient checks distinguish arbitrary labels, natural labels and unlabelled orders. All 87 order classes through five elements and a finite spectral kernel pass their reference checks. The full 4D CST measure remains open; no new bounce test was run in that study and the previous rejection remains intact. [Derivation, scope and reproducible checks](research/rax_cqg/dust_collapse/history_weighting_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_Staubball_Historiengewichtung_v0_1.pdf)

**Dust-bounce candidate closed · 5 November 2026.** The existing finite candidate cannot reach the required 80% bounce dominance: equal history-amplitude magnitudes and preserved final-volume channels imply `q_B ≤ 1/2` for arbitrary normalized passive recorders. Historical HOLD/FAIL decisions remain intact; a general CST bounce and singularity resolution remain open. [Closure, proof and reproducible checks](research/rax_cqg/dust_collapse/bounce_closure_v0_1/PUBLICATION.md) · [Report](research/rax_cqg/dust_collapse/reports/CST_Staubball_Bounce_Kandidat_Abschluss_v0_1.pdf)

**Interactive dust ball lab.** Explore the reference spacetime and compare the local and smoothed estimates from all twelve measured causal orders on the same mass scale. [Open the lab in English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/staubball/index.html?lang=en) · [Staubball-Labor auf Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/staubball/index.html?lang=de)

**Causal-set dust collapse · 2 November 2026.** A time-boundary correction on a prescribed classical dust background reduced the maximum error of the mean mass current from 9.50% to 0.95% in 18 high-density comparisons. The individual mass test failed in all four high-density settings. At density 600,000, zero of 16 independent orders in each window orientation fell within 10% of the known mass. [Single-order results and statistical bounds](research/rax_cqg/dust_collapse/README.md#einzelmessung-des-korrigierten-massestroms). [Research guide, reports and replay](research/rax_cqg/dust_collapse/README.md) · [Companion two-pulse study](research/eigenzeit/two_pulse_links/README.md)

**Eigenzeit v0.15 · controlled causal vacuum-field response.** A compact source/readout model includes probe backreaction and strict causal null controls. Under the stated calibration and independence assumptions, 2,048 four-shot blocks suffice for a conditional error bound below 0.743% in each direction. Joint GUM propagation retains the original outlier and discloses a separate coverage audit. Field use remains HOLD. [Report and reproducible package](research/eigenzeit/kvf_response_v0_15/README.md) · [Derivation and limits](research/eigenzeit/kvf_response_v0_15/DERIVATION.md)

**Eigenzeit v0.14 · first causal vacuum-field control comparison.** Two free scalar models in the same Minkowski geometry can be distinguished with 41,045 independent pairs at the selected separation, with a conditional error bound below 1% in each direction under the stated calibration assumptions. Joint GUM propagation retains shared uncertainty. Correlated detector noise outside those bounds can make the complete observations identical. Field use remains HOLD; the response channel is unmeasured. [Report and reproducible package](research/eigenzeit/kvf_control_v0_14/README.md) · [Derivation and limits](research/eigenzeit/kvf_control_v0_14/DERIVATION.md)

**Eigenzeit v0.13 · causal vacuum-field metrology concept.** A proposed measurement vector separates vacuum correlations from causal field response. The design specifies a two-probe electro-optic test stand and a multivariate uncertainty procedure based on JCGM 102. The model pair, detector transfer and sensitivity budget remain open; no new measurements or quantum-gravity detection are claimed. [Research concept and next milestone](research/eigenzeit/kvf_concept_v0_13/README.md) · [Measurement design and GUM procedure](research/eigenzeit/kvf_concept_v0_13/DESIGN.md)

**Eigenzeit v0.12 · how can the 2 ppm limit be evaluated at C01?** The first reference point has a measurement definition and an executable uncertainty budget following JCGM 100:2008 clause 8. In the synthetic example the estimated deviation is +0.19 ppm and the expanded uncertainty is 0.26 ppm at approximately 95% coverage. Field use remains on hold until the optical reference and transfer have been characterized. [Study, report and reproducible calculations](research/eigenzeit/c01_gum_v0_12/README.md) · [Uncertainty budget](research/eigenzeit/c01_gum_v0_12/GUM_BILANZ.md)

**Eigenzeit v0.11 · can paired reference measurements check the 20 ppm drift limit?** An independently calibrated standard and the instrument observe the same tagged trials. A positive audit requires 105.6 million pairs across 32 measurement points. The 26th disagreement at any one point ends the audit. Under the stated reference and transfer assumptions, the chance of accepting a violated drift limit is at most 0.04778%. Field use is on HOLD pending evidence for the standard, transfer bounds and tagged measurements. [Report, proof and reproduction package](research/eigenzeit/reference_audit_v0_11/README.md) · [Field protocol](research/eigenzeit/reference_audit_v0_11/FELDPROTOKOLL.md)

**Eigenzeit v0.10 · how much calibration drift can the geometry test tolerate?** With independently bounded common gain and a cell-specific residual of at most 20 ppm per trial, the probability of accepting excessive physical contrast is at most 0.93601%. In 60,000 synthetic stress-test runs, v0.9 falsely accepted 992 times and v0.10 falsely accepted 356 times. At 180 ppm two distinct target profiles have identical count laws. Field use is on HOLD pending measurements and independent calibration evidence. [Report, proof and reproduction package](research/eigenzeit/drift_reserve_v0_10/README.md) · [Stress-test results](research/eigenzeit/drift_reserve_v0_10/focus.json)

**Eigenzeit v0.9 · can a third look reduce the calibration budget?** Across 16 cells, the three-look plan requires at most 418,670,605 trials on average for each favorable profile. This is at least 3.08% below even the first-stage cost of v0.8. In the synthetic low-efficiency case, v0.9 cost more than v0.8. Field application remains on HOLD pending reference counts and independent calibration evidence. [Report, proof and reproducible pilot](research/eigenzeit/three_look_followup_v0_9/README.md) · [Field worksheet](research/eigenzeit/three_look_followup_v0_9/field_worksheet.json)

**Eigenzeit v0.8 · which cells need a second measurement?** After 27 million tagged trials per cell, only the endpoints of unresolved comparisons are measured again. For every profile in the specified favorable class, at most 2.57 of 16 cells require follow-up on average. Expected consumption is at most 480,785,992 trials, below even the first-stage cost of v0.7. Physical application stays on HOLD pending measurements and evidence for the calibration assumptions. [Study, proof, report and reproduction archive](research/eigenzeit/selective_followup_v0_8/README.md) · [Field worksheet](research/eigenzeit/selective_followup_v0_8/field_worksheet.json)

**Eigenzeit v0.7 · when can relative calibration stop early?** A prespecified decision after 528 million tagged trials either ends the run or continues to a cap of 736 million. For every profile in the stated favorable class, expected consumption is at most 575,174,011 trials, down at least 23.5% from the fixed v0.6 budget. Field application remains on HOLD pending measurements and evidence for the systematic limits. [Study, report, proof and reproducible data](research/eigenzeit/two_look_calibration_v0_7/README.md) · [Field worksheet](research/eigenzeit/two_look_calibration_v0_7/field_worksheet.json)

**Eigenzeit v0.6 · how many reference trials are needed near 50% detection efficiency?** With 16 fixed cell budgets, at least 420,800,008 tagged trials are necessary for the stated error targets. The verified relative calibration plan uses 752 million, down from 1.04 billion in v0.5. Field application remains on HOLD pending measurements and independent evidence for systematic limits. [Study, report, proof and reproducible data](research/eigenzeit/relative_calibration_v0_6/README.md) · [Blank field record](research/eigenzeit/relative_calibration_v0_6/field_no_evidence.json)

**Eigenzeit v0.5 · testing the sampling density before estimating curvature.** Two independent calibration designs bound the probability of accepting excessive sampling contrast at 1% under the stated external assumptions. The high-efficiency design takes 370,592 tagged attempts across 16 cells. Physical application remains on HOLD pending reference data and evidence for the systematic limits. [Study, report, code and data](research/eigenzeit/calibration_v0_5/README.md) · [Blank field record](research/eigenzeit/calibration_v0_5/field_no_evidence.json)

**Eigenzeit v0.4 · when sampling density can mimic curvature.** In the complete 4D diamond, flat space and the weakly curved model can generate identical causal-order laws for every event count if each may vary its sampling density by a maximum-to-minimum factor of 64/63. With an externally bounded contrast of at most 1.002, an eight-event-group rule at 3.2 million events guarantees at least 80.32% correct sole grid decisions and 95.15% continuous interval coverage. [Compare density contrasts and budgets](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/eigenzeit-dichtevergleich/index.html) · [Report, proof and reproducibility package](research/eigenzeit/density_contrast_v0_4/README.md).

**Eigenzeit v0.3 · three geometries and continuous curvature from one causal order.** In the specified 4D model, at least 217,347 events are necessary for the three-candidate target and 600,000 suffice with complete pair counting. A 900,000-event alternative uses 3.15 million comparability queries. Both procedures provide an interval with at least 95% coverage throughout the model family. [Explore the 120 pilot orders or enter a count](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/eigenzeit-kruemmungsintervalle/index.html) · [Report, proof and reproducibility package](research/eigenzeit/three_geometries_v0_3/README.md).

**Eigenzeit v0.2 · power from one causal order.** Under uniform physical-volume sampling in a complete 4D diamond, 30,000 events suffice to distinguish Minkowski space from the tested de Sitter geometry (h = 1/2). The finite-sample rule guarantees at least 80.30% power in both directions at a false-alarm rate below 5%. At least 9,857 events are necessary. [Report, proof, code and reproducibility package](research/eigenzeit/single_order_power_v0_2/README.md).

**Eigenzeit · geometry from one 128-event causal order.** In 11,551 of 12,288 held-out orders all three geometries remained compatible. At a 5% false-alarm rate the power to distinguish flat space from the largest tested curvature is at most 15.82% for any order-based test in the specified four-dimensional diamond. [Explore individual orders](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/eigenzeit-einzelordnung/index.html) · [Report, proof and reproducibility package](research/eigenzeit/single_order_128_v0_1/README.md).

**New: [Open Causal Stability Lab](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-stability/)** — interactive causal-path reinforcement, cancellation and finite error amplification. Four control models, the published CSPP v0.25 fixture, adjustable parameters and JSON/CSV export. [Mathematics, source and nine regression tests](docs/research/cspp/causal-stability-lab/README.md). Runs directly in the browser without sign-in. German interface; finite diagnostics only. **METHOD and G1 remain HOLD.**

**CSPP v0.29: interval-volume bounds for causal propagation.** [Report, full proof, original package and certified replay](research/cspp/interval_volume_stability_v0_29/README.md). Poisson averaging of absolute interval weights and an explicit single-chain Mecke calculation sharpen the finite-time/history bound. For complete causal intervals (including causal diamonds), fixed q and rho >= 3/pi, the theta=21 combined 99% amplification upper bound improves from about 82,031 to at most 34,820, with the same time/history budget. This is a smaller sufficient upper bound, not measured error reduction. Overlapping-path covariance and the original error qualification remain open. METHOD and G1 remain HOLD; no new random clouds.

**CSPP v0.28: sharper stability bounds from the actual smoothed interval weights.** [Report, full proof, original package and exact replay](research/cspp/smoothed_weight_stability_v0_28/README.md). Six global weight certificates include analytic infinite-tail control. A binomial-composition identity extends each bound to every higher density. At fixed q and rho >= 3/pi, the theta=21 combined 99% finite-time/history amplification upper bound falls from about 225.5 million to 82,030 (factor 2,749). This is a smaller sufficient upper bound, not measured error reduction; the prior accuracy exclusion remains unchanged. METHOD and G1 remain HOLD; no new random clouds.

**CSPP v0.27: density-uniform bounds for fixed detectors on finite time windows.** [Report, full proof, original package and exact replay](research/cspp/finite_time_stability_v0_27/README.md). Poisson causal-chain counting gives an explicit expectation and failure-probability bound at fixed q, with a separate frozen-history bound. Spatial domain enlargement is controlled for a fixed probe or deterministic detector, not for a global maximum over arbitrarily many locations. Constants remain too large to certify the original error budget; long-time stability and infinite history remain open. METHOD and G1 remain HOLD; no new random clouds.

**CSPP v0.26: limits of universal stability and a signed-path criterion.** [Report, full proof, original package and exact replay](research/cspp/stability_path_v0_26/README.md). A Minkowski-realizable fan family excludes a deterministic l-infinity response bound over all realizations of any fixed nontrivial interval kernel. The exact gain is `1 + M |t(r)|`, including every nonsingular v0.25 parameter. A Schur-complement criterion preserves cancellation, with an exact synthetic family bounded by 5 at every length. This is not evidence of typical Poisson instability or a qualified physical propagator. METHOD and G1 remain HOLD; no new random clouds.

**CSPP v0.25: scalar candidate rejected by the two-scale development screen.** [Report, proof, original package and isolated replay](research/cspp/scalar_candidate_v0_25/README.md). At fixed q = 3/(16*pi), every normalized polynomial degree-at-most-four kernel fails the joint 10% Gaussian L = 2,4 full-past mean screen (minimax bias 28.4733%). This scoped exclusion does not cover other q values or higher-degree families. The added L = 4 control is development evidence; METHOD and G1 remain HOLD, with no new random clouds.

**CSPP v0.24: method gates reassessed after the complete global budget.** [Report, proof, original package and reproducible decision](research/cspp/global_gate_reassessment_v0_24/README.md). Step 3 is complete; METHOD and G1 remain HOLD, with no fresh confirmation. A uniform Poisson active-count bound establishes unconditional L1 integrability of the prescribed full KG-history diagnostic, not accuracy or covariance. The inherited Gaussian witness still excludes domain-only repair of the unchanged fixed cell; the whole operator family is not rejected. The next primary task is an explicitly changed scalar candidate with deterministic control and stability checks.

**CSPP v0.23: complete infinite exterior history and global remainder budget.** [Report, proof, original package and reproducible checks](research/cspp/infinite_exterior_v0_23/README.md). The entire infinite tail is combined with the unchanged finite v0.22 contribution across all four archives and both detector windows. The conditional expected absolute global-remainder upper bound improves about 7,000–9,100 fold against v0.19, but remains about 3.17–3.75 × 10^10: the unchanged 0.001 goal is not proved. METHOD and G1 remain HOLD. This is an improved upper bound, not measured error or a rejection of the operator family; no fresh random data or individual-realization guarantee.

**CSPP v0.10: analytic time integration narrows detector enclosures; local initial-data limitation identified.** [Frozen methods, error bounds and results](research/cspp/detector_methods_v0_10/README.md). On the same eight archive clouds, all 74 nontrivial original intervals become about 5–6 times narrower at the larger fixed spatial budget; 11/80 original H1 integration budgets pass, including five nonzero compact signals. All wave controls remain above tolerance. Explicit compact H1/H3 approximation upper bounds are propagated to the detector but qualify 0/32 initial-data budgets; these bounds are not measured errors. Any finite local Taylor history misses a compact source when no history node lies in its support. No fresh sprinklings, physical-noise claim or Dirac release; METHOD_HOLD.

**CSPP v0.9: scalar series closed; finite-detector transfer implemented, quadrature remains HOLD.** [Closure, frozen development contract, exact causal integration and results](research/cspp/detector_transfer_v0_9/README.md). Eight archived clouds and two fixed time windows yield 80 linear detector signals. All numerical controls pass, but 74 integration enclosures exceed the fixed radius budget. The six tight values are zero because three clouds contain no nonzero compact H1-history samples; they do not qualify physical source propagation. No fresh confirmation clouds, quantum-noise claim or Dirac release. [Next methodological steps](research/cspp/detector_transfer_v0_9/NEXT_STEP.md).

**CSPP independent G1 v0.8: all twelve tested scalar cells rejected on fresh data; Dirac remains blocked.** [Public preregistration, 256 new clouds, exact familywise inference and CPU/precision controls](research/cspp/independent_g1_v0_8/README.md). A fixed 64-cloud ensemble per density and all ten original fields give 119 of 120 rejected field/cell tests; every cell has a simultaneous population-RMS lower bound above 18.7% against the 10% target. G1 remains HOLD; G2/G3 are not run. This is an independent necessary-condition rejection, not a universal impossibility theorem or a positive G1 certificate.

**CSPP scalar propagation v0.7: explicit Cauchy-to-history adapters and separated forward errors; G1 remains HOLD.** [Definitions, all 64 archived wave-control clouds, bounded compact-source case and exact CPU causal graphs](research/cspp/scalar_propagation_v0_7/README.md). Linear and cubic history extensions are tested in 1,554 field/adapter cases at the unchanged physical wavenumbers and compact-source parameters. Operator/domain, history-extension, input-evaluation and numerical-solve errors are propagated separately to 28 probes and a seven-point intensity diagnostic. All cases exceed 10% relative RMS, while the maximum absolute solver-rounding RMS is below 7.285e-10. Both 128/192-bit production and the two CPU audits pass; no new sprinklings and no spatial-detector or general Cauchy qualification.

**CSPP joint budget v0.6: no new sprinkling at the inherited 20,000-point budget; G1 remains HOLD.** [Joint density/nonlocality/domain scan, signed boundary enclosures and resource accounting](research/cspp/joint_budget_v0_6/README.md). All 320 declared parameter pairs fail necessary fixed-field conditions, with density eliminated analytically and 128/192-bit replay. The best tested pair satisfying the systematic allocations is ell_k=37/256, H=11/4: operator admissibility needs 17,156 expected points, but the error allocations require at least 1.78e8; including the fixed source and detector raises this necessary count to 6.45e9. These are necessary bounds, not feasible budgets or a global optimum. Source, detector and physical wavelengths are unchanged; no new clouds.

**CSPP massive reference v0.5: all 84 fixed scalar probe/mass pairs enclosed; G1 remains HOLD.** [50 new off-center values, 128/192-bit replay and separate detector error control](research/cspp/massive_reference_v0_5/README.md). All missing m=1,2 point values meet the 1e-12 component-radius goal, including quadrature and source-edge errors. Spatial scalar detector Gram integrals now have independent full-cell interval enclosures, but their radii still exceed the 1e-3 diagnostic goal. The Dirac detector and remaining archived history queries remain open.

**CSPP variance budget v0.4: a sharper sufficient budget and a positive necessary bound; G1 remains HOLD.** [Derivation, unchanged original package, code and 128/192-bit checks](research/cspp/variance_budget_v0_4/README.md). For the fixed Gaussian witness at ell_k=0.125 in D20, the 7% stochastic RMS allocation has a sufficient expected-point budget of 4.25e24, down from 2.87e39, and a necessary lower budget of 1.94e12. The 10% total-RMS target requires at least 1.13e12 expected points. These are different necessary/sufficient bounds, not a measured minimum. The exact joint-count kernel includes Palm endpoint shifts; its full spatial integration remains open. No full E4 qualification.

**CSPP interval budget: one Gaussian mean and 34 source-reference amplitudes enclosed; G1 remains HOLD.** [Derivation, seven scale budgets and higher-precision replay](research/cspp/certified_budget_v0_3/README.md). A Poisson add-one bound accounts for shared interval counts. The smallest tested scale meets its witness-bias allocation, but the conservative variance guarantee is computationally impractical. The 50 fixed off-center massive values are completed in v0.5 above; the full E4 pipeline remains open.

**CSPP scale calibration: reduced sprinkling noise, persistent nonlocal bias; G1 remains HOLD.** [Derivation, 48 fresh clouds and independent source-reference checks](research/cspp/scale_calibration_v0_2/README.md). Fixed nonlocality separates the measured density-dependent scatter from the finite-domain mean. A real-space KG reference improves the finest Fourier comparison to about 0.9–1.0% RMS, still above the planned 0.1% diagnostic goal. Changed calibration fields do not replace the E4 gates.

**CSPP scalar pilot: 64 clouds computed; G1 remains HOLD.** [Methods, raw data, complete replay and results](research/cspp/scalar_pilot_v0_1/README.md). None of twelve density/smoothing cells reaches the draft scalar tolerance. Analytic propagation controls, paired boundary extensions and a separate Fourier-reference resolution check expose unresolved scale, boundary and source-reference errors. No Dirac or flavor qualification; the corrected outer-shell sampler and unchanged primary results are documented.

**CSPP E4-V0.1: protocol draft for a certified scalar–Dirac–flavor pipeline.** [German contract, parameters and executable consistency checks](research/cspp/e4_v0_1/README.md). Defines a flat 3+1 two-flavor reference, detector-weighted coherence, error/risk budgets and complete failure accounting. **DRAFT / NOT_FROZEN / NOT_RUN**: operator choice and final ensemble size remain open; no Dirac or flavor qualification is claimed.

**Eigenzeit 3+1 v0.5: the fixed-geometry high-budget availability gate passes.** [Geometric-constraint certificate and fresh paired comparison](research/eigenzeit_4d/constrained_region_v0_5/README.md): all 1,280 high-budget observations are certified across 20/20 fixed geometries. On the same new data, `fresh_11` improves from 12/64 with v0.4 to 64/64 using the exact target-norm constraints. No further budget increase; the original budget remains HOLD. Fixed labels, known density and flat geometry; unseen geometries, intrinsic selection, operators and general stability remain open.

**Earlier Eigenzeit 3+1 v0.4: information-budget limit isolated; overall HOLD.** [Refined-bound experiment and geometric-consistency diagnosis](research/eigenzeit_4d/refined_bound_v0_4/README.md): 3,840 fresh observations. At 16 times the expected outer count, 1,229/1,280 are certified and 19/20 fixed geometries pass the availability gate; `fresh_11` remains open. The refined bound adds only four certificates over v0.3 on the same data. All ten tested region-width witness means violate necessary flat-geometry constraints. Fixed labels and known density; no general stability or intrinsic-selection qualification.

**Earlier Eigenzeit 3+1 v0.3: first internally verified 10% certificates in the fixed-geometry pilot.** [Joint-region follow-up v0.3](research/eigenzeit_4d/joint_region_v0_3/README.md): 5,120 fresh count vectors; 1,910/2,560 certified at high density and 0/2,560 at the lower density. The previous bound certifies none on these same data. A finite-sample joint region and outward interval arithmetic support the issued certificates; the all-geometries availability gate remains **HOLD**. Fixed labelled landmarks and known density; no intrinsic selection or operator qualification.

**Earlier Eigenzeit 3+1 v0.2: conditional high-density accuracy gate passes; its error-certification bound remains HOLD.** [Code, complete evidence and original packages](research/eigenzeit_4d/README.md): 40,960 joint Poisson count observations on 20 fixed geometries. At the primary density, 10,239/10,240 trials meet all guards and <=10% proper-time error, but zero produce a data-dependent 10% error certificate. Known density and fixed landmarks; no operator, curvature or general stability claim.

**Eigenzeit: all strong candidates in the fixed spatial grid excluded.** [Certified single-count Poisson tails](research/lorentz_local_dalembert/poisson_tail_obstruction/README.md) settle all 15 previously unresolved candidates: all 18 sampled pairs above 20% operator gap have **TV >= 0.4093301**, incompatible with TV <= 0.25. This closes the finite 512-candidate grid, not the continuous family or the global stability question.

**Eigenzeit: larger spatial moves, strong-pair question still open.** [512-candidate spatial search](research/lorentz_local_dalembert/spatial_search/README.md) certifies a **0.0434832%** operator gap at **TV <= 0.2118268**, an 11.9-fold gap gain. Of 18 admissible sampled candidates above 20% gap, a marginal-law certificate excludes three; 15 remain unresolved.

**Eigenzeit: common background certified; smoothing gain on hold.** [Common-background audit](research/lorentz_local_dalembert/background_smoothing/README.md) proves positive diagonal intensity for all 158 transfer labels. The additional smoothing bound remains weaker than coupling; best TV upper bound stays **0.01706315569576179848**.

**Eigenzeit: budgeted surface refinement certified.** [Targeted unresolved-cell refinement](research/lorentz_local_dalembert/adaptive_surface/README.md) retains all known certificates and lowers TV to **0.01706315569576179848** with 8,192 additional cell checks. Unresolved intensity upper bound falls by 49.73%; the operator gap is unchanged.

**Eigenzeit: actual-pair cancellation certified.** [Correlation-preserving surface tests](research/lorentz_local_dalembert/surface_correlations/README.md) certify 21 directed transfer patterns and positive cancellation on the unchanged pair. TV upper bound **0.01894939530593638801**; no improved reconstruction-accuracy claim.

**Eigenzeit: boundary localization certified.** [Moving-cone strip integration](research/lorentz_local_dalembert/boundary_transfers/README.md) lowers the unchanged pair's TV upper bound to **0.01981978079819577960**. All unresolved transfers are retained; additional cancellation remains **HOLD_FULL_PATTERN_LOCALIZATION**.

**Eigenzeit: sharper same-pair certificate.** [Paired membership transfers](research/lorentz_local_dalembert/paired_atoms/README.md) retain the exact Poisson void probability: TV upper bound **0.22119921517101921040**, down from 0.24999999774322784776. The operator gap is unchanged; transfer localization remains on hold.

**Eigenzeit joint-law resolution audit (22 October 2026):** [membership-atom bound and validated integration](research/lorentz_local_dalembert/joint_atoms/) — toy improvement verified; actual PR95 pair remains HOLD_VOLUME_RESOLUTION. Unresolved atom mass is retained; no improved actual-pair TV certificate yet.

**Eigenzeit coordinated-motion certificate (22 October 2026):** [uniform 48-dimensional budget exclusion](research/lorentz_local_dalembert/coordinated_budget/) — all fixed-base support motions passing the exponential slab coupling gate have symmetric weight gap <=2.083767%, below the >20% strong gate. This excludes this sufficient-certificate search, not global instability.

**Eigenzeit reference-point scan (22 October 2026):** [18 exact comparisons across nine conformal references](research/lorentz_local_dalembert/reference_scan/) — six admissible pairs; largest certified gap 0.22651% at TV <=0.248425. No strong pair in this finite search; no global stability claim.

**Eigenzeit continuous sensitivity certificate (22 October 2026):** [exact derivative and verified interval cover](research/lorentz_local_dalembert/conformal_sensitivity/) — the fixed-base symmetric gap is uniformly below 16.68% in the current certificate-covered flow range, excluding its >20% strong gate. This is not a global stability or actual-TV exclusion theorem.

**Eigenzeit conformal transport (22 October 2026):** [quadratic full-law bound and exact search](research/lorentz_local_dalembert/conformal_transport/) — 40 coordinated deformations preserve order; a same-pair TV bound improves from 1 to 0.24843, with 0.1575% weight separation. Inner landmarks move; no 10% impossibility or stability claim.

**Eigenzeit shape coupling (22 October 2026):** [fixed-anchor search and exact full-law bound](research/lorentz_local_dalembert/shape_coupling/) — 288 candidates, 252 geometry passes, no strong pair; 32 true order violations isolated from four margin-only rejections. This finite negative search does not prove stability.

**Eigenzeit full-law bound (22 October 2026):** [exact Poisson reduction and certificate](research/lorentz_local_dalembert/full_law_scaling/) — a close scaling pair gives a small statistical weight-error lower bound; a proved stopping rule excludes this family as a close-law 10% counterexample. All HOLDs retained.

**Eigenzeit held-out Poisson testing (22 October 2026):** [sealed test and full replay](research/lorentz_local_dalembert/poisson_testing/) — the existing witness pair is distinguishable: 76.95% empirical accuracy, conservative lower bound 65.83%; a TV lower bound, not a reconstruction guarantee. All HOLDs retained.

**Eigenzeit actual overlap audit (22 October 2026):** [volume checks and numerical risk](research/lorentz_local_dalembert/witness_overlap_volumes/) — both witness geometries satisfy all 8,177 pairwise-volume constraints, subject to explicitly probabilistic integration bounds; no statistical indistinguishability or 10% impossibility claim.

**Eigenzeit joint operator bound (22 October 2026):** [proof and controlled comparison](research/lorentz_local_dalembert/joint_operator_bounds/) — joint information improves all 19 contraction bounds, but 0/19 full-set accuracy certificates; all HOLDs retained.

**Eigenzeit joint-overlap audit (22 October 2026):** [proof, results and field target](research/lorentz_local_dalembert/joint_overlap_bounds/) — 21,868 pair-difference ranges tightened, but no marginal-box or full operator accuracy improvement; all HOLDs retained.

**Neu: das verständliche X6-Wiki · New: the plain-language X6 wiki**

**[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/wiki/de/)** · **[English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/wiki/en/)**

Acht Kapitel je Sprache: Einstieg, Schnellstart, Signale, kausale Ordnungen, Evidenz, Forschungsbereiche, Glossar und FAQ. Eight chapters per language, with practical examples and links to the original evidence.

**Public Research Preview — independent validation requested. NOT a scientifically certified stable release.**

**Eigenzeit: Poisson-Abdeckung und endliche Fehlergrenze hergeleitet (22.10.2026) — HOLD.**
[Beweise, vollständige Auswertung und Reproduktion](research/lorentz_local_dalembert/finite_poisson_bounds/README.md):
Ein konservativer Bereich deckt unter dem festgelegten Poisson-Modell alle
1.736 Zählmittelwerte gleichzeitig mit mindestens 97,86 % ab, auch bei
überlappenden Intervallen. Eine obere Operatorfehlergrenze ist hergeleitet;
sie zertifiziert auf dem vollständigen Bereich jedoch in keinem der 19
berechenbaren Fälle höchstens 10 % Gewichtsfehler. Kleine lokale Bereiche sind
zertifiziert, haben aber keine statistische Abdeckungsgarantie.
**Keine neue Genauigkeitsfreigabe und kein Unmöglichkeitsbeweis.**

**Eigenzeit: endliche Zählgenauigkeit mathematisch geprüft (22.10.2026) — HOLD.**
[Herleitung, konkretes Geometriepaar und exaktes Zertifikat](research/lorentz_local_dalembert/stability_information/README.md):
Zwei Geometrien erfüllen dieselbe Ordnung auf 21 ausgewählten Punkten und
liegen nahe im festgelegten Zählfehlermodell; ihre Operatorgewichte unterscheiden
sich dennoch um 14,82 %. Daraus folgt für dieses Modell eine untere Grenze von
7,41 % für den schlimmsten relativen Gewichtsfehler. Die vorab festgelegte
25%-Schwelle wurde nicht erreicht; keiner der 76 Suchläufe konvergierte.
**Kein globaler Stabilitätsbeweis und keine statistische Unmöglichkeitsaussage
für das vollständige Poisson-Experiment.** Alle wissenschaftlichen HOLDs bleiben.

**Eigenzeit: Suchreihenfolge korrigiert und auf 32 neuen Wolken geprüft (22.10.2026) — HOLD.**
[Neue Paarprüfung, Code und vollständige Evidenz](research/lorentz_local_dalembert/eligibility_before_cap/README.md):
Eignung wird nun vor der 128er-Begrenzung geprüft. Die Auswahl steigt von
18/32 auf 20/32, ohne verlorene Altfälle; gefordert waren 26/32. Auf 180 neuen
Zählwolken bleibt der paarweise Operatorfehler praktisch gleich, nur 1/32
Hauptsysteme erfüllt die vollständige Kausalordnung. Zehn Ausfälle haben im
festen Suchbereich überhaupt keinen zählgeeigneten vierten Punkt, zwei scheitern
bereits am Basisaudit. Alle 60 verbliebenen Paarfehler betreffen Stützpunktpaare.
317 Gewichtssysteme und 761 zulässige Kandidatenrahmen intern gegengeprüft.
**Technische Korrektur belegt; praktische Freigabekriterien verfehlt.**

**Eigenzeit: Suchbegrenzung und Zählvarianz getrennt geprüft (22.10.2026) — HOLD.**
[Diagnose, neue Zählwolken und vollständige Evidenz](research/lorentz_local_dalembert/stability_followup/README.md):
Die vollständige Suche findet bei 9/13 alten Auswahlfehlern zulässige vierte
Landmarken außerhalb der vorgezogenen Begrenzung. 31.293 Kandidaten geprüft;
28/32 Auswahlen wären auf den bekannten Konfigurationen geometrisch möglich.
Ein neuer Kovarianz-Fit senkt auf 171 neuen bedingten Zählwolken die Varianz
gegenüber dem Poisson-Fit um 40,59 %, verfehlt aber die Operatorgenauigkeit
gegenüber direkter Inversion. **Keine Übernahme; wissenschaftlicher HOLD bleibt.**

**Eigenzeit: kausal eingeschränkten Rohzähl-Fit auf 32 neuen Wolken geprüft (22.10.2026) — HOLD.**
[Verfahren, vollständige Evidenz und Entscheidung](research/lorentz_local_dalembert/causal_count_fit/README.md):
19 Auswahlen, 171 Zählläufe; 18/32 statt 2/32 ordnungskonforme Hauptsysteme.
Auf 18 gemeinsamen berechenbaren Fällen sinkt der Operator-RMSE um 9,51 %
(gefordert 10 %), die Antwortvarianz über neue Zählwolken steigt auf das
2,215-Fache. **Ordnungskonsistenz verbessert; Verfügbarkeit und Stabilität
reichen nicht. Keine Übernahme, alle wissenschaftlichen HOLDs bleiben.**
[Technischer Abschluss](research/lorentz_local_dalembert/CAUSAL_FIT_CI_COMPLETION.json):
Alle fünf GitHub-Workflows zu PR #84 sind erfolgreich beendet, einschließlich
aller acht Lorentz-BD-Teiljobs. Der wissenschaftliche HOLD bleibt unverändert.

**Eigenzeit: Ursachen der Kausalitätsfehler isoliert (22.10.2026) — HOLD bleibt.**
[Diagnose, vollständige Daten, Code und Sechs-Punkte-Gegenbeispiel](research/lorentz_local_dalembert/causal_order_diagnosis/README.md):
Alle 39 verletzten Beziehungen der gültigen Hauptsysteme betreffen
rekonstruierte Stützpunktpaare. Exakte Landmarken- und Stützpunktabstände
stellen bei denselben 18 ausgewählten Konfigurationen die Ordnung wieder her;
das ist eine Diagnose mit wahrer Geometrie, keine einsatzfähige Korrektur.
162 archivierte Zählläufe, 1.296 Austauschtests und 216 neue bedingte Zählwolken
sind dokumentiert. 80/120-Dezimalstellen bestätigen alle 5.275 geprüften
Paarvorzeichen. **Keine neue wissenschaftliche Freigabe.**

**Eigenzeit: vier Landmarken auf neuen Wolken geprüft (21.10.2026) — HOLD.**
[Intrinsische Auswahl, vollständige Zählkovarianz, Daten und Sage-Prüfung](research/lorentz_local_dalembert/four_landmark_count_covariance/README.md):
32 neue Auswahlwolken, 18 erfolgreiche Auswahlen und 162 Zählwiederholungen;
nur **1/32 Hauptfälle geometrisch qualifiziert**. Auf 13 gemeinsam berechenbaren
Diagnosefällen steigt der Operator-RMSE von 2,007 auf 2,533. Die volle
Zählkovarianz beschreibt die beobachtete Varianz deutlich besser (4,46 vorhergesagt,
4,92 beobachtet; ohne Korrelationen 65,12), erreicht aber nur 13 statt der
geforderten 16 vollständigen Gruppen. **Rechenprüfung bestanden; keine
wissenschaftliche Freigabe. Bisherige HOLD-Gates bleiben.**

**Entwicklungsgeschichte der intrinsischen Eigenzeit-Korrektur ergänzt:**
[Ursprüngliches V1/V2-Paket mit Herleitung, Code, allen alten Fällen und Sage-Nachweisen](research/lorentz_local_dalembert/intrinsic_correction_development/README.md).
V1 wurde wegen schlechterer Operatorgenauigkeit verworfen; V2 war damals nur
für exakte Distanzen geprüft. Die spätere Prüfung auf neuen Wolken steht oben.
**Historische Evidenz unverändert; keine zusätzliche Freigabe.**

**Eigenzeit: unabhängige Sage-Prüfung veröffentlicht (21.10.2026).**
[Code, Daten, Ergebnisbericht und vollständiges Prüfpaket](research/lorentz_sage_reconstruction_audit/README.md):
SageMath 10.9 bestätigt 16 exakte Kontrollen und 2.104 Prüfaussagen auf 64
archivierten Wolken (58 vollständig, sechs Ausfälle erhalten). Im alten Testblock
reproduziert der Geometrieaustausch den Operator-RMSE **1,446311 → 0,063032**.
**Retrospektive unabhängige Rechenprüfung; neue Wolken, nutzbare Korrektur und
4D-Übertragung sind damit nicht bestätigt. Alle bisherigen HOLD-Gates bleiben.**
English scope and reproduction instructions are included in the linked report.

**Numerical audit (2026-10-15):** [a reproducible small-weight scaling defect](docs/numerics-v1/README.md)
was reproduced and repaired. Historical 25/27 FAIL evidence remains preserved;
the repaired solver passes 27/27 frozen cases, 23 regression checks, two exact Sage
checks and 37 browser checks. See the [repair report](docs/numerics-v1/repair/REPORT.md)
for source bindings and limits. [Check 4](docs/numerics-v1/extended/README.md)
extends qualification through 120 vertices and records the unresolved-gap limits.

This repository publishes the actual **X6 v4.2 RC** browser application, alongside the **v4.3 community audit kit**. The application combines experimental signal/Fourier analysis, a model-dependent signal-to-graph mapping, and exact rational lower bounds for finite weighted undirected graph Laplacians.

## GFEST papers: invitation to physicists / Einladung zur Mitprüfung

The [GFEST publication dossier](docs/research/eigenzeit/gfest/README.md) contains
the original v0.1 proof draft and v0.2 supplement, both PDFs, executable verification
packages and explicit scope. Physicists working on causal sets, Lorentzian geometry
and inverse problems are invited to review, reproduce and propose counterexamples.
The local certificate does not close the general claim at TV 1/4.

**14 December 2026.** The [15-stage Eigenzeit calculation](docs/research/eigenzeit/gfest/SERIES.md) closes the 38 unresolved cells in #122. The 2,367 terminal cells cover the closed cube for three moving supports against one fixed reference in 2+1 dimensions. Arbitrary pairs remain open.

[Deutsch: Dokumente direkt auf der Startseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/de/#eigenzeit-results)
· [English landing page](https://thomasmgfeller.github.io/x6-spectral-astrolabium/#eigenzeit-results).

## New: RAX-CQG Causal-Set Benchmark 0.2.0

**[Open the Causal-Set Lab](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/rax-cqg-lab.html)** ·
[Download the approved package](docs/research/rax/cqg-benchmark-v0.2.0/RAX_CQG_Benchmark_v0_2_0.zip) ·
[Sources, checks and limitations](docs/research/rax/cqg-benchmark-v0.2.0/README.md)

Corrected finite-order operations, interval counts, actual graph spectra and 240
reproducible pilot runs. The approved package is preserved byte-for-byte, with
28 Python test methods, 28 Python/JavaScript parity cases and 16 UI logic checks.
**Research software prototype; no quantum-gravity, KR-suppression or continuum
claim.** The classical graph field and assumed quantum clock have separate scopes.
The architecture below remains a research programme with open physical questions.

## New: RAX-CQG research architecture v0.1

**[Read the 19-page architecture (PDF)](docs/research/rax/cqg-v0.1/RAX_CQG_Forschungsarchitektur_v0_1.pdf)** ·
[Markdown and sources](docs/research/rax/cqg-v0.1/ARCHITECTURE.md) ·
[Word document](docs/research/rax/cqg-v0.1/RAX_CQG_Forschungsarchitektur_v0_1.docx)

Relational axioms, causal histories, discrete curvature, predictive distillation
and stable reconstruction form a mathematical research architecture for emergent
quantum dynamics. **Research draft, not an established physical theory.**
CQG-01–08 are specified but have not been executed as a test campaign.
[Publication scope and checksums](docs/research/rax/cqg-v0.1/README.md).

[![AI concept illustration of the proposed Sagnac experiment, not a laboratory photograph](experiments/photonic-two-qubit/figures/AI_CONCEPT_NOT_PHOTO.png)](experiments/photonic-two-qubit/README.md)

*Proposed photonic two-qubit setup: AI concept illustration, not a photograph
of an assembled experiment or experimental evidence for RAX-CQG.
[Design and schematic](experiments/photonic-two-qubit/README.md).*

## Start here — understand, try, verify

X6 is an open research hub for **signal validation, finite spectral graph
references and Lorentzian causal-order research**. It offers browser experiments,
executable reference calculations and research plans with explicit evidence limits.

**[Open Astrolabium](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/)** ·
**[Open Signal Validation Lab](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/signal-lab.html)**

**[Research portal](https://thomasmgfeller.github.io/x6-spectral-astrolabium/)** ·
**[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/de/)** ·
[All modules](https://thomasmgfeller.github.io/x6-spectral-astrolabium/modules/)

| Your goal | Start here |
| --- | --- |
| Understand the questions and scientific limits | [Plain-language guide](https://thomasmgfeller.github.io/x6-spectral-astrolabium/guide/#understand) |
| Explore signals, Fourier analysis and graph models | [Astrolabium browser application](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/) |
| Try a synthetic signal experiment | [Signal Validation Lab](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/signal-lab.html) |
| Reproduce a documented reference | [Pinned reference edition](https://thomasmgfeller.github.io/x6-spectral-astrolabium/modules/reference-edition.html) |
| Inspect sources, evidence and open acceptance gates | [Searchable module catalogue](https://thomasmgfeller.github.io/x6-spectral-astrolabium/modules/) |
| Use machine-readable navigation | [Authoritative register](MODULE_REGISTRY.json) · [Derived index](hub-index.json) · [Optional llms.txt](llms.txt) |

**Read scope with results:** source availability is not maturity; software checks,
exact finite calculations, simulations and physical measurements are distinct.
Independent external replication and physical device qualification remain open.
The catalogue renders the dated register without changing its claims or source pins.
Detailed research updates and reproduction instructions follow below.

**C2-Krümmungsintervalle abgeschlossen:** [Kontrollierte Geometrie und konservative Überdeckung](research/lorentz_de_sitter_c2/RESULTS.md) für die bekannte uniforme de-Sitter-Familie. Exakte rationale Restfehler und Monotonie; mindestens 95% Überdeckung bei unabhängigem, festem Wolkenbudget. **16.384 neue Wolken, keine 20%-Präzisionsfreigabe.** Vollständiger Replay bestanden; die unten verlinkte KL-Stufe schärft diese statistische Referenz. Keine allgemeine Uhr oder Dichteidentifikation. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#de-sitter-c2).

**KL-Effizienzschritt abgeschlossen:** [Schärfere Intervalle mit gleicher endlicher Absicherung](research/lorentz_de_sitter_kl/RESULTS.md). Die hinreichenden Budgets sinken um **Faktor 2,71–2,77**. **77.824 neue Wolken vollständig reproduziert**; bei h=0,5 und M=16.384 erreichen vier von vier KL-Intervallen 20%-Präzision, gegenüber einem von vier mit Hoeffding. Bekannte uniforme Dichte und festes Budget bleiben erforderlich; externe Prüfung steht aus. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#de-sitter-kl).

**Varianz-/Bennett-Schritt abgeschlossen:** [Analytische Wolkenvarianz und weitere Budgetsenkung](research/lorentz_de_sitter_variance/RESULTS.md): **Faktor 2,89–4,10 gegenüber KL**, bei gleicher modellbedingter 95%-Absicherung. **45.056 neue Wolken vollständig reproduziert**; getrennte geometrische Gegenrechnung und [Prüfpaket](research/lorentz_de_sitter_variance/REVIEW.md). Bei h=0,5, M=4.096 qualifizieren fünf von acht Intervallen, gegenüber null von acht mit KL. Ein breiteres kleines Gruppenintervall bleibt dokumentiert; Dichte- und Zeitskalenfehler sowie externe Prüfung bleiben offen. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#de-sitter-variance).

**De-Sitter-Informationsplanung abgeschlossen:** [16.384 neue Punktwolken](research/lorentz_de_sitter_information/RESULTS.md) prüfen eine kovarianzbewusste Einparameter-Schätzung. Zusätzliche Ketten senken den RMSE im Hauptvergleich nur um **1,37%**; das vorab gesetzte **10%-Ziel wird verfehlt**. Vollständiger Replay bestanden. Datenbudgets bleiben approximativ; Krümmungsintervalle sind nicht qualifiziert. Der nächste Ansatz konzentriert sich auf Zweierketten und eine kontrollierte geometrische Vorwärtsrechnung. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#de-sitter-information).

**BD-Poisson-Referenz geprüft:** [Geglätteter Benincasa–Dowker-Operator gegen C2](research/lorentz_bd_reference/RESULTS.md), 384 Entwicklungs- und 6.144 getrennte Testwolken; alle 6.528 Wolken vollständig wiederholt. Der vorab lokal fixierte Hauptvergleich verfehlt den Nutzen: **NO_GO für variable Krümmung in diesem Pilotbudget**. Bei kleinen Dichten bleiben einzelne Vorteile dokumentiert. Bekannte Dichte und Eigenzeit T=1; keine allgemeine Dominanz oder Uhrqualifikation. Der [Boguñá–Krioukov-Zweig](research/lorentz_local_dalembert/README.md) enthält jetzt die [Machbarkeitsdiagnose gemeinsamer Momente](research/lorentz_local_dalembert/moment_feasibility/RESULTS.md): 48 weitere frische Wolken; bei höchster Dichte 16/16 bisherige Kappen mit festen Zeitgewichten lösbar, mittlere minimale Gewichtssumme 0.845×Basis. **CAP_MOMENT_FEASIBILITY_SUPPORTED** ist eine koordinatengestützte Existenzdiagnose; angepasste Momente sind keine unabhängige Validierung. Weiterhin **HOLD_PHASE3**. Der anschließende [intrinsische Landmarkenversuch](research/lorentz_local_dalembert/intrinsic_moments/RESULTS.md) ist mit **INTRINSIC_MOMENT_HOLD** abgeschlossen: 48 neue Testwolken vollständig wiederholt, 42 verfügbare Nachbarschaften ohne zulässiges Landmarken-Triplett und sechs unverfügbar. Beide intrinsischen Arme übernehmen 0/48 neue Gewichtssätze; die Rückfallbasis bleibt unverändert. Der Rauschschutz wird nicht erreicht. Die koordinatengestützte Vergleichsrechnung verbessert unabhängige Felder, qualifiziert aber keine intrinsische Rekonstruktion. Die anschließende [Landmarken-Verfügbarkeitsdiagnose](research/lorentz_local_dalembert/landmark_availability/RESULTS.md) prüft dieselben 48 Wolken retrospektiv: auch ohne Kandidatengrenze 0/42 zulässige Tripletts; für 31/42 belegen exakte Zählschranken die Unmöglichkeit. Eine größere Suchliste allein löst den Engpass nicht. Vollständiger Replay bestanden; **HOLD_PHASE3** bleibt bestehen. Der neue [Vergleich größerer äußerer Diamanten](research/lorentz_local_dalembert/outer_diamond/RESULTS.md) umfasst 48 frische Wolken und 144 gepaarte Varianten: bei höchster Dichte steigt die unbeschränkte Triplett-Verfügbarkeit auf 16/16, aber nur 8/16 Bezugssysteme entstehen und 0/16 bestehen den unveränderten Rauschschutz. Alle 42 verfügbaren inneren Supports haben mindestens ein zu kleines Zählintervall, das äußere Erweiterungen nicht verändern. **OUTER_DIAMOND_HOLD; HOLD_PHASE3**.

**Gemeinsame BK-Machbarkeit geprüft:** [48 frische Wolken](research/lorentz_local_dalembert/joint_feasibility/RESULTS.md) prüfen adaptive zeitliche und weitere Supports sowie einzelne Bezugssysteme mit Landmarken aus Vergangenheit und Zukunft. Bei Dichten 2048/8192/32768 bestehen **0/16, 1/16 und 16/16** Fälle die unveränderten Zähl-/Stabilitätsgrenzen samt verborgener zweiter Farbaufteilung. Vollständiger Replay bestanden. **JOINT_FEASIBILITY_SUPPORTED** im hochdichten 2+1-Referenzmodell; veränderte Auflösung, keine Operator- oder Krümmungsfreigabe. Als Nächstes: Momentgewichte und Rauschverstärkung prüfen. **HOLD_PHASE3**.

## Lorentz: vollständige n=7-Prüfung

Die [vollständige exakte Studie](research/lorentz_n7_complete/README.md) widerlegt
H7-bidirectional-moments: Spektren, Endpunktzahlen und beide Gabelzählungen ergeben
**2.043 Klassen für 2.045 Ordnungen**. Zwei nichtisomorphe Paare bleiben; alle
[Gegenbeispiele](research/lorentz_n7_complete/COUNTEREXAMPLES.md) sind erhalten.
Ein getrennter Prüfer durchläuft alle 2.097.152 oberen Binärmatrizen und rechnet
7.350 Polynome für n≤7 exakt nach. Das vollständige Gradpaar-Multiset trennt n≤7,
ersetzt aber nicht die widerlegte skalare Hypothese. Keine physische Validierung.
Die [n=6-Vorgängerstudie](research/lorentz_n6_residuals/README.md) und die gemeinsame
Zehn-Berichte-Referenzsuite bleiben erhalten; n=7 besitzt einen eigenen Prüfweg.

Die [Abhängigkeitsprüfung aller 39 registrierten Module](research/lorentz_h7_dependency_audit/README.md)
fand keinen konkreten laufenden Rechenweg, der H7-Eindeutigkeit voraussetzt.
Gleiche Signaturen dürfen keine Isomorphie oder eindeutige Rekonstruktion begründen.
Quellenlücken, insbesondere fehlende NQK-Archive, bleiben ausdrücklich offen.

**Strukturelle Erklärung der H7-Gegenbeispiele:** [Exakte Zertifikate und Beweise](research/lorentz_h7_structure/README.md) erklären beide n=7-Paare durch reguläre orthogonale Ähnlichkeit. Eine explizite Konstruktion liefert zusammenhängende H7-Kollisionen für jedes n≥8. Sie zeigt außerdem eine präzise Grenze weiterer Matrixpolynom-Spektren. Nachträgliche Analyse, keine Neuheits- oder Physikbehauptung.

**Vorab festgelegter Merkmalsvergleich:** [Nachbarschaftsprofile und Einpunkt-Erweiterungen](research/lorentz_observable_comparison/README.md) wurden exakt verglichen. N1 und Q1 trennen alle sechs bekannten Kontrollpaare; N1 benötigt keine zusätzlichen Spektralpolynome. Die neue kleine Stichprobe enthält bereits unter H7 keine Kollision und belegt daher keinen Zusatznutzen. Empfehlung nur als Vorfilter mit vollständiger Isomorphieprüfung.

**Belastungstest gleicher N1-Profile:** [207 verschiedene reguläre Zweischichtenordnungen](research/lorentz_n1_stress/README.md) wurden exakt geprüft. Q1 trennt 24 von 25 nichtisomorphen H7+N1-Kollisionspaaren; ein Paar mit 16 Elementen bleibt auch unter Q1 gleich. 23.193 Polynome wurden getrennt gegengeprüft. Lokale Vorabfestlegung mit dokumentierter blockierter öffentlicher Vorabveröffentlichung; keine allgemeine Rekonstruktionsgarantie.

**Diagnose des Restpaars:** [Gerichtete Paarverfeinerung und exaktes Trennzeugnis](research/lorentz_residual_diagnosis/README.md) unterscheiden das H7+N1+Q1-Restpaar in Runde 2. R2 trennt alle 6.849 größeninternen Paare des vorhandenen Korpus; Zweier- und Dreier-Schnittprofile scheitern am Restpaar. Zwei getrennte Implementierungen, vollständige Rundenspuren und ein direktes Relationszertifikat sichern den Befund. Nachträgliche Diagnose bekannter Daten, keine allgemeine Eindeutigkeits- oder Physikbehauptung.

**Transfer und Grenze von R2:** [Vorab veröffentlichter Familientest](research/lorentz_relational_transfer/README.md) mit 72 neuen Ziehungen und zwei getrennten Strukturkontrollen. Q1 und R2 trennen jeweils die 539 nichtisomorphen Stichprobenpaare. Zwei Ordnungen mit je 32 Elementen bleiben jedoch auch unter H7+N1+Q1+R2 gleich; ein vollständiges Vierer-Schnittzertifikat beweist ihre Nichtisomorphie. Sämtliche 541 Paarentscheidungen und 6.294 Polynome je Rechenweg wurden getrennt gegengeprüft. Keine allgemeine Rekonstruktionsgarantie.

**Welche relationale Information erhalten bleiben muss:** [Schnittprofile und begrenzte Rekonstruktion](research/lorentz_relational_boundary/README.md) prüfen 217 Ordnungen und 7.088 Paare. Dreifache Schnitte trennen das 32er-Restpaar; dennoch scheitern selbst Histogramme aller Schnittordnungen allgemein. Eine explizite Gegenbeispielfamilie und ein eingeschränkter Rekonstruktionssatz erklären den Unterschied zwischen bloßen Häufigkeiten und zugeordneten Teilmengenwerten. 434 vollständige Rekonstruktionen sind exakt gegengeprüft; die beschriftete Darstellung ist kein universeller kompakter Fingerabdruck.

**Knoten-Zuordnung und erster Geometriepilot:** Die [Folgestudie nach PR #39](research/lorentz_matching_geometry/README.md) ergänzt explizite Knotenbijektionen: 7.088 Paarentscheidungen und 651 umbenannte Kopien bestehen. Ein Sechsknoten-Gegenbeispiel zeigt die Grenze getrennter Dreischicht-Rekonstruktion; ein begrenzter Satz mit gemeinsam indizierten Nachbarschaften ist bewiesen. Auf 720 neuen synthetischen Ordnungen liefern die getesteten P123-Schnittprofile keinen nachgewiesenen Zusatznutzen gegenüber Linkgraden, Intervallhäufigkeiten und Hasse-Laplace-Spektren. Der vorab definierte Hauptvergleich fällt negativ aus; keine geometrische oder physikalische Validierung.

**Exakter Dichte-/Höhenabgleich:** Die [neue Kontrollstudie](research/lorentz_matched_controls/README.md) prüft 24.576 frische Kandidaten. Fünf Vergleiche liefern genügend Paare mit identischen Knotenzahlen, Relationszahlen und Höhen; vier bleiben wegen unzureichender Überlappung ohne Leistungsbewertung. Die reine Dichte-/Höhenkontrolle erreicht exakt 50 %. Im primären Vergleich gegen gestörte Gitter bei 64 Knoten beträgt der Zusatznutzen von P123 −3,91 Prozentpunkte, mit 95%-Paar-Bootstrap-Intervall [−9,77;+1,56]: kein nachgewiesener Zusatznutzen. Vollständiger Auswahlledger, verwendete Rohdaten und getrennte Gegenprüfungen sind archiviert.

**Erste geometrische Schätzaufgabe abgeschlossen:** [Normierte Eigenzeit zwischen markierten Ereignissen](research/lorentz_proper_time/RESULTS.md). 6.912 Ordnungen und 27.648 Vorhersagen sind intern gegengeprüft. Die Intervallpunktzahl erfüllt im bekannten flachen 1+1-Modell die vorab festgelegten Hauptkriterien: RMSE 0,031614 gegenüber 0,177785 für die Dichte-/Höhenregression. Bei der größten exakt abgeglichenen Zusatzkontrolle reichen 63 statt 128 Paare nicht für eine Leistungsbewertung. Das ist eine begrenzte Schätzerqualifikation; externe Replikation und allgemeinere geometrische Aussagen bleiben offen.

**Eigenzeit mit expliziter Unsicherheit und Abbruchregeln:** Der [gemeinsame Einstieg](research/lorentz_proper_time_publication/README.md) verbindet die ursprüngliche Referenz mit dem [d-dimensionalen Gültigkeitsbereich](research/lorentz_proper_time_domain/README.md), [zeituniformem Nachbeproben und einmaliger Kettendiagnostik](research/lorentz_proper_time_sequential/README.md). Veröffentlicht sind 49.152 Punktwolken, vollständige sequenzielle Zählläufe, Rohdaten und Reproduktion. Die Stichprobenplanung erklärt den Unterschied zwischen festen Budgets und adaptivem Stoppen. Ketten warnen vor Modellabweichungen; Krümmungserkennung und eine Anwendung außerhalb des bekannten flachen Stichprobenmodells bleiben unqualifiziert. Die neuen Quellen wurden lokal vor den Ziehungen fixiert, nicht öffentlich präregistriert.

**Eigenzeit selbst erkunden:** [Interaktives Eigenzeit-Labor](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/proper-time.html) und [ausführbares Jupyter-Notebook](research/lorentz_proper_time_lab/eigenzeit.ipynb) zeigen Punktwolken, Schätzung, 95%-Intervalle, Ketten und Wiederholungen. Feste Stichprobe im bekannten flachen Modell; [Bedienung und Software-Gegenprüfung](research/lorentz_proper_time_lab/README.md).

**V1b-Technikabschluss (20.10.2026):** [Regel, Regression und Browser-/Exportnachweis](research/lorentz_proper_time_lab/v1b_boundary/README.md). Der U=0-Randfall wird durch begrenzte Kandidatenverwerfung behandelt; die 196.608 bisherigen nativen Referenzpunkte bleiben unverändert. **V1b insgesamt: NOT_PASSED**, weil die geerbte radiale 4D-Diagnostik weiterhin die festgelegte Grenze verfehlt. Der technische Browsernachweis ist bestanden (192 Matrixfälle, 196 Replay-Paare); [Originalberichte und Rohdaten](research/lorentz_proper_time_lab/v1b_boundary/results/) sind vollständig eingefroren. [Historische Portkorrektur und Originaldaten](research/lorentz_proper_time_lab/v1b_port_correction/README.md) bleiben erhalten.

**Krümmungsbenchmark abgeschlossen:** [Ergebnisse und vollständiger Replay](research/lorentz_curvature/RESULTS.md). 8.702 Ordnungen nach öffentlich fixiertem Vertrag; beide Empfindlichkeitskriterien verfehlt. Im stärksten primären de-Sitter-Fall melden C2/C3/C4 118/512 Fälle, die längste Kette 5/512. 3.072 konforme Dichtezwillinge zeigen dieselbe Ordnung trotz verschiedener Krümmung. Ein universeller Krümmungssensor aus der Ordnung allein ist bei unbeschränkt unbekannter Beprobungsdichte nicht identifizierbar. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#curvature-test).

**RSS bei fester Punktzahl abgeschlossen:** [Herleitung, Ergebnisse und Replay](research/lorentz_rss_fixed_n/README.md). 24.576 unabhängige Wolken nach öffentlicher Quellenfixierung. Das gemeinsame ±5%-Präzisionsziel bleibt unerreicht; die unabhängige C2-Integration stützt die korrigierte Vorhersage. Die untersuchte Krümmungsinversion streut bei N=64/128 sehr stark. [Einfach erklärt (DE/EN)](wiki/de/causal-orders.html#rss-fixed-n).

**Eigenzeit v0.2 — Gültigkeitsbereich und Informationsbedarf:** Die [deterministische Gültigkeitskarte](research/lorentz_proper_time_validity/RESULTS.md) umfasst 1.176 Kombinationen. Alle 714 innerhalb ihrer deklarierten Modellklasse erreichen mindestens 95% Überdeckung; 192 erfüllen zusätzlich das Präzisionsziel. Selektive Beobachtungslücken können trotz vieler Daten falsche Präzision erzeugen. Extern begrenzte Dichtefehler lassen sich konservativ absichern, mit einer verbleibenden Genauigkeitsgrenze. Vollständige Daten, getrennte Integral-/CDF-Gegenprüfung und Replay sind veröffentlicht; keine allgemeine Krümmungsfreigabe.

**Freies Feld und Entropiereferenz:** Der [neue RAX-CQG-Baustein](research/free_field_entropy/RESULTS.md) definiert Zustand, Korrelationen, Rand und Nullmoden. 13 Gegenprüfungen einschließlich einer bekannten Oszillatorentropie bestehen; 64 neue Causal-Set-Ordnungen sind vollständig berechnet. Die Hauptsteigung 0,358 mit 95%-Intervall [0,260; 0,458] ist mit 1/3 vereinbar, erfüllt aber die vorab verlangte Präzision und Cutoff-Stabilität nicht: **REFERENCE_NOT_ESTABLISHED**. Geometrieantworten und zusätzlicher Nutzen gegenüber bisherigen Merkmalen bleiben offen.

## Frozen reference edition and validation hardening

The [QE reference edition](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/reference-2026.10.15-qe1)
extends the unchanged [first reference release](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/reference-2026.10.15).
It provides a [documented offline reproduction](docs/reference-qe-v0.1/EXTERNAL_REPRODUCTION.md),
ten finite reports, the [guarded declarative RAX runner](docs/validation-v1/README.md)
with 33 adversarial controls and [three preserved original agent artifacts](docs/agent-archive/2026-10-15/README.md).
Person-level external replication remains **NOT_PERFORMED**. The edition does not
qualify industrial performance, physical hardware or quantum memory.

## X6-QE: exact finite graph references

[X6-QE v0.1](research/x6_qe/README.md) checks a star, a primitive four-cycle and the
cospectral rook/Shrikhande pair. Equal full adjacency spectra and global Ihara zeta
functions coexist with different local K4 counts. These known references have
separate exact algebraic checks, twelve relabelings and 21 deliberate rejections.
The original spider geometry, billiards, transport and arithmetic-residue tests
remain [explicit future gates](research/x6_qe/ROADMAP.md). Lorentz remains the priority.

## Start here: actual module and evidence status

The [central module register](docs/MODULE_REGISTRY.md) lists **50 modules** with
their authoritative branch and commit, prerequisites, executable entry point,
expected result, available evidence and next acceptance gate. Its
[machine-readable source](MODULE_REGISTRY.json) is a dated snapshot, not a live
qualification badge. Concepts without an executable package are marked explicitly.

The integrated CLI, Signal Lab, Edge reference, Sagnac import, ACVM C1/0.2 and
published RAX/Wolfram packages, the original Industrial V1 assessor and a bounded
industrial data pilot are in **main**. The n=6 atlas generator, fingerprints,
Experiment Fabric, Neutral Discovery, NQK dossier and
Photonic Link still have separate research sources; use their pinned checkout
instructions in the register. A historical branch tip is not proof that its
features are absent from main.

## Industrial data contract and executed feasibility pilot

**Status: reproducible laboratory machine reference completed**
(Deutsch: **reproduzierbare Labor-Maschinenreferenz abgeschlossen**).
This label records the completed, bounded data-import, classical-analysis and
replay workflow for the 20 specified Paderborn laboratory bearings. It does not
establish new filter performance or industrial qualification.

The [Paderborn feasibility pilot](experiments/industrial-pilot/README.md) fixes
machine/sensor provenance, **CC BY-NC 4.0** data rights, labels, bearing-level splits,
three classical references and reproducible checks. Twenty real laboratory bearings
are included; the primary envelope reference detects 4/4 damaged evaluation bearings
and raises 1/2 healthy false alarms. These are small descriptive counts, not an
industrial performance qualification. No new filter was developed. The original
[V1 confirmation contract](experiments/industrial-v1/README.md) remains **NOT_READY**;
its gates are unchanged. The exact 368-unit zero-failure calculation and conditional
power planning are supplied separately from the pilot's limited claim.

## Run

**Experimental software.** Do not enter confidential data; this is not a production-hardened service. The browser's local qualification is not independent scientific certification.

Use the [unified local workflow](docs/INTEGRATION.md) from a checkout of **main**
(Python 3.12, Git and Node.js 22 or newer):

```sh
python3 x6.py setup --profile research
python3 x6.py doctor --profile research
python3 x6.py serve
```

Open the reported loopback URL for Astrolabium and Signal Validation Lab.
The same entry point runs `signal`, `spectral` and `rax`, verifies directories
or exported ZIPs, and imports native Signal Lab JSON without losing its format.
The [documented fresh-checkout procedure](docs/INTEGRATION.md#6-abnahme-aus-einem-frischen-checkout-wiederholen)
checks installation, execution, export and replay. Directly opening
`app/index.html` remains available for the existing browser-only application.

## Offline reference suite

From a fresh checkout with **Python 3.12 and Node.js 24** already available:

```sh
python3 -S -B x6.py reference qualify --output /tmp/x6-reference-evidence
```

The [common offline reference suite](docs/OFFLINE_REFERENCE.md) recomputes the
stored Wolfram packages, five rational graph cases and the n=6 causal-order atlas,
and checks the current Signal Lab core against the stored polarity reference.
No setup, package download or new Wolfram call is needed. Expected:
`PASS_OFFLINE_REFERENCE_REPLAY`, ten reports, 27 rejected bundle/domain controls plus 17 Lorentz-specific and 21 QE-specific controls.
Relevant changes run the fresh-checkout acceptance in CI with networking disabled.

## X6 Edge Reference — experimental development perspective

[Concept, roadmap and evidence status](docs/perspectives/edge-platform/README.md)
introduce X6 as one reference application for a proposed generic Edge Application
Platform. The [local Node.js adapter](experimental/edge_reference/README.md)
executes a bounded synthetic signal job, exports its evidence and verifies it by
computational replay. The existing Signal Lab kernel is reused unchanged.

The executable baseline is already in **main**. The historical
[`research/x6-edge-reference`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/research/x6-edge-reference)
branch is retained for provenance; use the register's main pin to reproduce it.
This is an experimental software baseline: hardware adapters, a generic scheduler,
cross-architecture qualification, measured savings and security profiles remain
open. Read the [executed checks](docs/perspectives/edge-platform/VALIDATION.md).

## Signal Validation Lab

[Executed Wolfram zero-failure/dependence countercheck](docs/signal-lab/wolfram-zero-failures-v0.1/README.md)
compares twenty independent trials with twenty copies of one trial. Twelve Wolfram
checks and seven Python comparisons verify exact confidence bounds and an explicit
coverage counterexample. This constructed model test does not audit project datasets.

[Executed Wolfram polarity-inversion countercheck](docs/signal-lab/wolfram-polarity-v0.1/README.md)
provides the unchanged reproduction package, four symbolic identities and twelve
numerical checks. X6 correctly rejects the inverted signal despite unchanged PSD
and unit magnitude-squared coherence. The documented scope is synthetic computation.

Open the [Signal Validation Lab](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/signal-lab.html)
or `app/signal-lab.html` locally. This isolated DE/EN/FR extension compares known
synthetic signals with identity, centered moving average, periodic FFT low-pass
and the original X6 phase-selection method. Noise, gain, phase, signed delay,
clipping and quantization are explicit, seeded and reproducible. The comparison
uses actual time-series errors, Welch spectra, cross-phase and coherence with
declared acceptance limits and explicit undefined/ambiguous results.

Eight adversarial cases expose false quality judgments, including polarity
inversion with unchanged PSD/coherence, periodic delay ambiguity and removal of
a clean signal by the X6 phase filter. JSON exports preserve all input/output
arrays, parameters, results, source hashes and optional counterexamples; import
checks the digest and actually recomputes the experiment. CSV exports contain
every sample from all four methods.

The app runs without external frontend dependencies or a backend. The existing
Astrolabium app, scheduled agents and their pinned research sources are unchanged.
The lab's own **X6 Signal Lab** CI checks numerical reference results and browser
behavior; it does not activate research agents or hardware.

Read [usage, exports and qualification](docs/SIGNAL_VALIDATION_LAB.md) and
[mathematical definitions and limitations](docs/SIGNAL_LAB_METHODS.md).
These are synthetic software experiments, not measured device performance or
physical/quantum qualification. A hash or a successful replay is not authenticity.

## Astrolabium Control and Validation Module — reference 0.2

[ACVM concept and evidence status](docs/acvm/README.md) describes a proposed
control and validation module for reproducible experiment sequences, FPGA
execution, independent acquisition and explicit acceptance criteria.
The German concept is available as readable Markdown and as the original Word
document. The original 0.1 concept is retained as a historical specification.
Current implementation and evidence are tracked in the following separate modules;
publication does not establish validated photonics or a quantum processor.

[ACVM 0.2 — optical/reference workflow](docs/acvm/optical-v0.2/README.md)
adds a complex-signal reference core, full-byte archives, ELL14 motor and legacy
PM100D adapters, calibrated QHQ phase mapping and bounded slow power feedback.
Run `python3 x6.py acvm qualify --output runs/acvm-v02`.
V01–V08 are exercised in software; V09/V10 and physical closed-loop/feed-forward
remain unperformed. Component choices and concrete laboratory acceptance steps
are documented; hardware adapters are not yet device-qualified.

[Crystal, Sagnac loop and oven specification 0.1](docs/acvm/sagnac-components-v0.1/README.md)
publishes the approved ten-page engineering document. It defines the type-II
ppKTP procurement profile, a shared triangular loop with 22.5° mirror incidence,
temperature requirements and twelve unperformed acceptance checks.
Supplier confirmation, fabrication approval and physical validation remain open.

[ACVM C1 — executable single-channel reference](docs/acvm/control-channel-v0.1/README.md)
adds a bounded host-to-device command protocol, sequence compiler, portable C++
sequencer, Pico/MCP4921 target source and independent software tests.
Run `python3 x6.py control qualify --output runs/c1-qualification`.
The native core and virtual serial path are tested. The
[RP2040 target build and E01 measurement preparation](docs/acvm/c1-e01-target-build/README.md)
now include a reproducible UF2 candidate. Flashing, electrical measurements and
optical actuation remain unperformed. This limited
implementation does not complete the full ACVM concept validation programme.

[ACVM Experiment Records — concept 0.1](docs/acvm/experiment-records/README.md)
specifies the proposed Run Archive data model, provenance and acceptance plan.
Its fourteen Records checks are NOT_RUN; implementation and adapter qualification
remain pending. The German Markdown and unchanged Word concept are included.

[ACVM Electrical & Thermal Test Fixture — concept 0.1](docs/acvm/electrical-thermal-fixture/README.md)
adds a proposed electrical/thermal bench fixture, its original Word concept,
two separate illustrative design images and the complete download package.
ETF-T01–ETF-T14 remain NOT_RUN. The separate Astrolabium QD-01 chip image is a
provisional research concept, not a fabricated device or demonstrated qubit.

## Experimental Sagnac integration preview 0.1

This experimental extension adds tab **07 · Sagnac**: validated SGNCv007 binary
capture import, an explicitly synthetic example, and a loopback-only Linux
UART receiver. Start `python3 device/sagnac_bridge.py` and open its URL.
All quantum/physical claims remain NOT_ASSESSED. This acquisition/import module
does not issue optical commands. Separate ACVM C1/0.2 command paths and adapter
tests are available above; their physical actuator qualification remains open.
Physical hardware
qualification remains open. No scheduled research agent is activated or modified.

The **X6 Validation** workflow checks the decoder, local bridge, Chromium UI,
mobile viewport and existing scientific modules. Consult the checks on the
specific commit; software success does not establish physical validity.

Read [Sagnac integration and test scope](docs/SAGNAC_INTEGRATION.md).

## Photonic two-qubit experiment — design preview

**[Mount drawings and CAD v0.1](experiments/photonic-two-qubit/mechanics/halter-v0.1/README.md)** provides nine dimensioned A3 sheets, six STEP parts and nine DXF drawings. Manufacturing remains HOLD: actual component interfaces are open and the centred O04/DM base arrangement collides. [PDF drawings](experiments/photonic-two-qubit/mechanics/halter-v0.1/X6_Halterzeichnungen_v0_1.pdf) · [CAD package](experiments/photonic-two-qubit/mechanics/halter-v0.1/X6_Halterzeichnungen_v0_1_CAD.zip)

**[Reference detector qualification and separate frontend characterization v0.1](experiments/photonic-two-qubit/hardware/detection-qualification-v0.1/README.md)** provides 15 reference-chain checks, 10 frontend checks and seven optical detector metrics, with a 15-page PDF, empty measurement templates and offline analysis. All 47 synthetic software tests pass; physical qualification remains NOT_RUN and BOM freeze HOLD. [Complete package](experiments/photonic-two-qubit/hardware/detection-qualification-v0.1/X6_Detektionsqualifikation_v0_1_Pruefpaket.zip)

**[Polarization transfer, filter budget and spectral test matrix v0.1](experiments/photonic-two-qubit/optics/polarisation-filter-spektral-v0.1/README.md)** documents 16 CW/CCW transfer steps, a count-rate-based rejection budget and 23 spectral tests, with PDF, editable Excel and a reproducible Python package. All 15 model checks pass; serial filter curves and laboratory spectra are still missing. Hardware NOT_RUN, BOM freeze HOLD.

**[ppKTP/PBS/HWP RFQs and component BOM v0.1](experiments/photonic-two-qubit/optics/rfq-bom-v0.1/README.md)** provides three supplier enquiries with 31 requirements and an 83-position working BOM linked to all 35 optical layout positions. Includes PDF, editable Excel and individual RFQ files. Procurement remains HOLD; physical checks remain NOT_RUN. No enquiries have been sent. [Complete package](experiments/photonic-two-qubit/optics/rfq-bom-v0.1/X6_Photonik_RFQ_BOM_v0_1_Pruefpaket.zip)

**[Photonics lab console v0.1](experiments/photonic-two-qubit/laborbetrieb-v0.1/README.md)** records four-channel time tags or FPGA snapshots through a local Linux service. The tablet interface shows run status, device replies and the raw-data archive. Physical commissioning is pending. [Download the complete package](experiments/photonic-two-qubit/downloads/X6_Photonik_Laborbetrieb_v0_1.zip)

**[Optikplan v0.2](experiments/photonic-two-qubit/optics/optikplan-v0.2/README.md)** connects the two Sagnac alternatives to a predicted polarization contrast, four fiber-coupling tolerances and calibrated detector timing. Includes seven software checks and replay tools for phase-sensitive spectral and time-tag calibration data. Physical tests remain NOT_RUN. [Design PDF](experiments/photonic-two-qubit/optics/optikplan-v0.2/Optikplan_v0_2.pdf) · [Reproducible package](experiments/photonic-two-qubit/optics/optikplan-v0.2/Optikplan_v0_2_Pruefpaket.zip)

**[Optikplan v0.1](experiments/photonic-two-qubit/optics/optikplan-v0.1/README.md)** ([PDF](experiments/photonic-two-qubit/optics/optikplan-v0.1/Optikplan_v0_1.pdf), [complete package](experiments/photonic-two-qubit/downloads/Optikplan_v0_1_Pruefpaket.zip)). Component specifications for a 405/810 nm Sagnac source, a four-channel electrical interface and a predefined conditional CHSH acceptance protocol. Includes editable documents, a fixed measurement schedule and 11 software tests. Optical/electrical hardware checks and the experimental CHSH test remain NOT_RUN.

**New: [cascode schematic v0.1](experiments/photonic-two-qubit/hardware/cascode-schematic-v0.1/README.md)** ([PDF](experiments/photonic-two-qubit/manuals/Kaskoden_Schaltplan_v0_1.pdf), [KiCad package](experiments/photonic-two-qubit/downloads/Kaskoden_Schaltplan_v0_1_KiCad.zip)). Four schematic sheets, bill of materials and reproducible checks: 183 pin connections verified and a synthetic SPICE topology test passed. Manufacturer-model validation, full ERC, impedance/timing qualification and the HV/quench power stage remain open; no fabrication approval.

**[four-layer cascode PCB proposal v0.1](experiments/photonic-two-qubit/hardware/pcb-cascode-v0.1/README.md)** ([PDF](experiments/photonic-two-qubit/manuals/PCB_Kaskoden_Frontend_Entwurf_v0_1.pdf)). Single-channel 3.3 V frontend, controlled 50-ohm CML paths and proposed acceptance criteria. Original design starting points; see the newer schematic draft above. Routing, manufacturer-model SPICE/EM and hardware validation remain open.

[Complete experimental design and supporting materials](experiments/photonic-two-qubit/README.md): Sagnac source concept, v0.7 RTL/host reference, fabrication CAD and corrected Jig manual, detector-development archives, source literature and staged laboratory protocol. The **Photonic Reference** workflow checks software and mechanical models. No physical measurements, demonstrated entanglement, quantum processor or hardware qualification are claimed.

## Reproduce existing scientific modules

```bash
python tests/python/independent_audit.py
julia tests/julia/reference.jl
python -m pip install -r requirements-test.txt
python -m playwright install chromium
python tests/browser/browser_test.py
```

Python tests exact rational bounds; Julia tests numerical eigenvalues (not a formal proof); browser automation tests the existing qualification gate (not all UI functionality). CI results must be interpreted within these scopes.

## Mathematical scope

[Executed Wolfram causal-order countercheck](docs/research/causal-order/wolfram-countercheck-v0.1/README.md)
provides an exact three-event example with equal spectra of S, A and their
commutator but no order-preserving isomorphism. Sixteen Wolfram assertions and an
independent integer-polynomial Python calculation verify this finite limitation
of the selected spectral fingerprint. No continuum or physical validation is claimed.

For a connected graph Laplacian L, n vertices, and J the all-ones matrix:

`M(b) = L + ((b+1)/n) J - b I` is positive definite exactly when `lambda_2(L) > b`.

This certifies the **rounded rational graph**, not unrounded signal values or a quantum-gravity theory. Disconnected graphs require special treatment. Read [scientific scope](docs/SCIENTIFIC_SCOPE.md).

## Automated public-data checks

**Current run window: 11–18 October 2026, including Sunday.** The exclusive
cutoff is **19 October 2026, 00:00:00 Europe/Zurich**
(`2026-10-18T22:00:00Z`). Four data jobs in two workflows and the bounded math
agent share this cutoff. Data/source workflows have no code-change triggers;
the math workflow also has guarded source-change qualification triggers.
Admission reserves the documented job budgets. A schedule is not evidence of
execution; the [register](docs/MODULE_REGISTRY.md#agentenfenster) links observed
runs and the authoritative configuration. Existing results keep the retention
periods below.

The [X6 Data Agent](docs/DATA_AGENT.md) downloads public NOAA GOES X-ray observations, drives the actual browser app, and separately checks its exported rational graph certificate in Python. The bounded daily workflow uploads inputs and evidence as Actions artifacts for 30 days. PASS means the named software checks passed; it does not establish denoising performance or physical validity.

Three additional [source agents](docs/SOURCE_AGENTS.md) check the complete NetworkX Graph Atlas and fixed experimental subsets from QuTech and NASA/IMS. They run daily as separate jobs, preserve original inputs and failure evidence for 14 days, and label archival measurements explicitly. They do not claim fresh quantum measurements, improved coherence or bearing-failure prediction.

## RAX — relational research programme v0.1

[Programme, work packages and evidence status](docs/research/rax/README.md)
introduce a staged investigation of predictive reductions, competing generators,
possible geometric representations and independent falsification tests.
The approved 14-page German research programme is available as a Word document.

**Executed synthetic control:** The [RAX-U1 countercheck v0.1](docs/research/rax/countercheck-v0.1/README.md)
publishes the approved four-page report and a complete reproducibility archive.
All 160 matrices and 3.2 million transitions were rechecked; the 40 decisions
remain 8 supported, 16 rejected and 16 inconclusive. The archive-loss incident
remains unresolved, and full acquisition qualification is not claimed.
This is internal, post-hoc checking, not external review or new physical evidence.
**Measurement-plan benchmark:** [RAX-B1 v0.1](docs/research/rax/benchmark-v0.1/README.md)
compares adaptive, optimized fixed and random plans at equal measurement budgets
with separate heldout data. All 67,584 test runs were independently replayed in
code. Adaptive plans have lower observed mean Brier scores; all eight prespecified
simultaneous superiority decisions remain inconclusive. The approved ten-page
report and complete raw-data/source archive are available. This is a finite
synthetic control, without external review or physical validation.

**Methods review:** [RAX-M1 v0.1](docs/research/rax/method-review-v0.1/README.md)
reproduces two validation defects: acceptance of a negative-index duplicate row
and an ineffective holdout-isolation unit test. It also documents callback-access
and freeze-attestation limits, with exact dependence and selection counterexamples.
The original data pass stricter coverage checks and full replay; all eight B1
primary conclusions remain inconclusive. The seven-page report, executable
examples and supplemental guards are published with the complete evidence package.
This is internal post-hoc review, without independent personnel or physical evidence.

**Exact Wolfram cross-check:** [RAX-W1 v0.1](docs/research/rax/wolfram-check-v0.1/README.md)
reconstructs 44 selected U1 matrices in Wolfram Language and matches their exact
hashes and properties against the published results and both historical Python
implementations. Ten valid reductions and 34 intended violations are identified;
symbolic conditions and explicit counterexamples are included. The approved
four-page report, all tool responses and complete offline verification package
are available. This is internal post-hoc checking with another computation
engine, without external personnel review or physical validation.

Open discovery (RAX-U2), geometry and singularity investigations remain planned.
Lorentzian and other structures remain competing candidates under the same rules.

## Open research agenda

**Current priority: Lorentzian spectral geometry.** The
[bounded research agent](docs/MATH_AGENT.md) reproduces exact small-causal-order
classification and compares independent 1+1-dimensional diamond samples with
the known causal-propagator spectrum. Signal/graph controls continue alongside.
See [definitions, literature and next research gates](docs/LORENTZ_RESEARCH.md).
Runs are attempted every six hours during the same pilot window, with a
90-second research budget and mandatory exclusive cutoff at **19 October 2026,
00:00:00 Europe/Zurich**. The separate n=6 atlas and later research modules are
located in the [module register](docs/MODULE_REGISTRY.md).
These are replication/calibration results; no new
theorem, general continuum limit or physical validation is claimed.

See the [X6 Working Paper v0.3](docs/X6_OPEN_RESEARCH_AGENDA_DRAFT.md) for falsifiable research questions and proposed industrial pilots in signal denoising, quantum readout analysis, and cryptographic graph verification. These are proposals, not validated product performance or physical claims.

## Help wanted

We invite independent Julia reproductions, exact certificate audits, browser/translation/accessibility tests, security reviews and counterexamples. Use the GitHub issue forms and [community guide](docs/COMMUNITY_VALIDATION.md). Report PASS, FAIL and NOT_EXECUTED distinctly.

## License status

**Apache License 2.0 — granted by the maintainer on 13 October 2026.**
Original project code, documentation, reports and original data are licensed
under [Apache-2.0](LICENSE), subject to the [licensing scope](LICENSE_SCOPE.md).
Copyright 2026 Thomas Gfeller. See [NOTICE](NOTICE).

Separately licensed components, including MIT Sagnac/photonic reference
packages, retain their own licenses. External datasets and third-party works
are not relicensed. In particular, included Paderborn measurement channels retain
[CC BY-NC 4.0](experiments/industrial-pilot/data/LICENSE.txt); commercial permission
is not asserted. This licensing decision is not scientific certification
or a completed independent rights audit. See the
[dated activation record](docs/LICENSE_ACTIVATION_2026-10-13.md).

See [provenance](docs/PROVENANCE.md), [release checklist](docs/RELEASE_CHECKLIST.md), and draft [citation metadata](CITATION.cff).



